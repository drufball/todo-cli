import sqlite3
from pathlib import Path
from typing import Optional


DB_PATH = Path.home() / "todo-cli" / "todos.db"


def init_db() -> None:
    """Initialize the database and create tables if they don't exist."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Add completed column to existing tables if it doesn't exist
    cursor.execute("PRAGMA table_info(todos)")
    columns = [column[1] for column in cursor.fetchall()]
    if "completed" not in columns:
        cursor.execute("ALTER TABLE todos ADD COLUMN completed INTEGER DEFAULT 0")

    conn.commit()
    conn.close()


def add_task(task: str) -> int:
    """Add a new task to the database.

    Args:
        task: The task description to add

    Returns:
        The ID of the newly created task
    """
    init_db()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("INSERT INTO todos (task, completed) VALUES (?, 0)", (task,))
    task_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return task_id if task_id else 0


def get_tasks(show_completed: bool = False) -> list[tuple[int, str, bool]]:
    """Get all tasks from the database.

    Args:
        show_completed: If False, only return incomplete tasks

    Returns:
        List of tuples (id, task, completed)
    """
    init_db()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    if show_completed:
        cursor.execute("SELECT id, task, completed FROM todos ORDER BY id")
    else:
        cursor.execute("SELECT id, task, completed FROM todos WHERE completed = 0 ORDER BY id")

    tasks = [(row[0], row[1], bool(row[2])) for row in cursor.fetchall()]

    conn.close()

    return tasks


def toggle_task(task_id: int) -> None:
    """Toggle the completion status of a task.

    Args:
        task_id: The ID of the task to toggle
    """
    init_db()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE todos SET completed = NOT completed WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()

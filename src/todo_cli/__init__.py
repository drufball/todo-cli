import typer
from typing import Optional
from todo_cli.database import add_task
from todo_cli.interactive import show_interactive_list

app = typer.Typer()


@app.command()
def add(task: str = typer.Argument(..., help="The task to add to your todo list")) -> None:
    """Add a task to your todo list.

    Args:
        task: The task description to add
    """
    task_id = add_task(task)
    typer.echo(f"Task added with ID: {task_id}")


@app.command()
def list() -> None:
    """List all tasks with interactive navigation.

    Use arrow keys to navigate, Enter to toggle completion status, ESC to exit.
    """
    show_interactive_list()


def main() -> None:
    """Entry point for the CLI application."""
    app()

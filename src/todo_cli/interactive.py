from typing import Optional
from prompt_toolkit import Application
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.layout import Layout, HSplit, Window
from prompt_toolkit.layout.controls import FormattedTextControl
from prompt_toolkit.formatted_text import FormattedText
from todo_cli.database import get_tasks, toggle_task


class InteractiveTodoList:
    """Interactive todo list with keyboard navigation."""

    def __init__(self) -> None:
        self.tasks: list[tuple[int, str, bool, Optional[str]]] = []
        self.selected_index: int = 0
        self.kb = KeyBindings()
        self._setup_key_bindings()

    def _setup_key_bindings(self) -> None:
        """Set up keyboard shortcuts."""

        @self.kb.add("up")
        def move_up(event) -> None:
            """Move selection up."""
            if self.selected_index > 0:
                self.selected_index -= 1

        @self.kb.add("down")
        def move_down(event) -> None:
            """Move selection down."""
            if self.selected_index < len(self.tasks) - 1:
                self.selected_index += 1

        @self.kb.add("enter")
        def toggle_selected(event) -> None:
            """Toggle the completion status of the selected task."""
            if self.tasks:
                task_id = self.tasks[self.selected_index][0]
                toggle_task(task_id)
                # Reload tasks (only open tasks)
                self.tasks = get_tasks(show_completed=False)
                # Keep selection valid
                if self.selected_index >= len(self.tasks):
                    self.selected_index = max(0, len(self.tasks) - 1)

        @self.kb.add("escape")
        @self.kb.add("q")
        def exit_app(event) -> None:
            """Exit the application."""
            event.app.exit()

    def _get_formatted_tasks(self) -> FormattedText:
        """Get formatted text for displaying tasks."""
        if not self.tasks:
            return FormattedText([("", "No tasks found.\n\nPress ESC or Q to exit.")])

        lines = [("", "Open Tasks (↑↓ to navigate, ENTER to toggle, ESC to exit)\n\n")]

        for i, (task_id, task, completed, due_date) in enumerate(self.tasks):
            prefix = "→ " if i == self.selected_index else "  "
            status = "✓" if completed else "○"
            style = "fg:green" if completed else ""

            # Add due date if present
            task_with_date = task
            if due_date:
                task_with_date = f"{task} (due: {due_date})"

            if i == self.selected_index:
                lines.append(("reverse", f"{prefix}[{status}] {task_with_date}\n"))
            else:
                lines.append((style, f"{prefix}[{status}] {task_with_date}\n"))

        return FormattedText(lines)

    def run(self) -> None:
        """Run the interactive todo list."""
        self.tasks = get_tasks(show_completed=False)

        if self.selected_index >= len(self.tasks):
            self.selected_index = max(0, len(self.tasks) - 1)

        def get_text() -> FormattedText:
            return self._get_formatted_tasks()

        layout = Layout(
            HSplit([
                Window(content=FormattedTextControl(get_text))
            ])
        )

        app: Application = Application(
            layout=layout,
            key_bindings=self.kb,
            full_screen=True,
            mouse_support=False,
        )

        app.run()


def show_interactive_list() -> None:
    """Display the interactive todo list."""
    interactive_list = InteractiveTodoList()
    interactive_list.run()

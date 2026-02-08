"""
Module to handle the 'complete' command in the Todo Python Console App.
Provides functionality to mark tasks as complete and manages recurrence appropriately.
"""

from typing import Optional, List
from todo import TodoManager, Task


def complete_task_with_recurrence(app: TodoManager, args: List[str]) -> None:
    """
    Complete a task in your Todo app. Recurring tasks are handled specially.

Args:
    app: The TodoManager app instance
    args: Arguments from the command line
    """
    if len(args) != 1:
        print("Usage: complete <id>")
        return

    try:
        task_id = int(args[0])
    except ValueError:
        print("Please enter a valid number for the task ID.")
        return

    # Check if the task exists
    task = app.get_task(task_id)
    if not task:
        print(f"Invalid task ID:{task_id} not found")
        return

    # If the task is already completed, mark it as incomplete
    if task.completed:
        task.completed = False
        print(f"Task {task_id} set as incomplete.")
        return

    # Mark the task as completed
    task.completed = True

    # Check if it's a recurring task
    if task.recurrence_frequency:
        # Create a new task with the same properties but incremented due date
        from utils.date_utils import get_next_occurrence
        
        next_due_date = None
        if task.due_date:
            next_due_date = get_next_occurrence(task.due_date, task.recurrence_frequency)
        
        # Create new task with the same properties
        app.add_task(
            title=task.title,
            description=task.description,
            priority=task.priority,
            tags=task.tags.copy(),  # Copy the tags
            due_date=next_due_date,
            recurrence_frequency=task.recurrence_frequency
        )
        
        print(f"Task {task_id} Completed ✅ Next occurrence ID generated.")
    else:
        print(f"Task {task_id} set as complete.")
from datetime import datetime

# Import validation functions
from .validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    title = validate_task_title(title)
    description = validate_task_description(description)
    due_date = validate_due_date(due_date)

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if not tasks:
        raise ValueError("No tasks available.")

    if index < 1 or index > len(tasks):
        raise ValueError("Invalid task number.")

    tasks[index - 1]["completed"] = True
    print("Task marked as complete!")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [
        task for task in tasks
        if not task["completed"]
    ]

    if not pending:
        print("No pending tasks.")
        return

    print("\nPending Tasks:")
    for index, task in enumerate(tasks, start=1):
        if not task["completed"]:
            print(f"{index}. {task['title']}")
            print(f"   Description: {task['description']}")
            print(f"   Due Date: {task['due_date']}")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    total = len(tasks)

    completed = sum(
        1 for task in tasks if task["completed"]
    )

    if total == 0:
        progress = 0
    else:
        progress = (completed / total) * 100

    print(f"Total Tasks: {total}")
    print(f"Completed Tasks: {completed}")
    print(f"Progress: {progress:.2f}%")

    return progress

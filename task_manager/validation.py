from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title cannot be empty.")
    return title.strip()


def validate_task_description(description):
    if not isinstance(description, str) or not description.strip():
        raise ValueError("Task description cannot be empty.")
    return description.strip()


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return due_date
    except (ValueError, TypeError):
        raise ValueError("Invalid date! Use YYYY-MM-DD format.")

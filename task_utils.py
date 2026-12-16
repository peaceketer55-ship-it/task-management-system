
from datetime import datetime

# Import validation functions
from .validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Define tasks list
tasks = []


# Add a task
def add_task(title, description, due_date):
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


# Mark a task as complete
def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task index.")


# View pending tasks
def view_pending_tasks(tasks=tasks):
    for index, task in enumerate(tasks):
        if not task["completed"]:
            print(
                f"{index}. {task['title']} - "
                f"{task['description']} - Due: {task['due_date']}"
            )


# Calculate progress
def calculate_progress(tasks=tasks):
    if not tasks:
        progress = 0
    else:
        completed_tasks = sum(
            1 for task in tasks if task["completed"]
        )
        progress = (completed_tasks / len(tasks)) * 100

    return progress

tasks = []

def add_task(task):
    tasks.append(task)
    print(f"Added: {task}")

def remove_task(task):
    if task in tasks:
        tasks.remove(task)
        print(f"Removed: {task}")
    else:
        print(f"Task '{task}' not found.")

def show_tasks():
    print("\nCurrent tasks:")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")
    print()

# Test: add 5 tasks
add_task("Buy groceries")
add_task("Study Python")
add_task("Go to gym")
add_task("Pay bills")
add_task("Call mom")

# Remove 2 tasks
remove_task("Go to gym")
remove_task("Pay bills")

# Print remaining
show_tasks()
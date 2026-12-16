"""MiniTask: a small command-line task manager."""


def add_task(tasks, title):
    """Store the trimmed title. Blank titles raise ValueError."""
    if not title.strip():
        raise ValueError("Task title cannot be empty")
    tasks.append(title.strip())
    return tasks


def count_tasks(tasks):
    return len(tasks)


def remove_task(tasks, title):
    """Remove the first matching title. Return False if it is missing."""
    if title not in tasks:
        return False
    tasks.remove(title)
    return True


if __name__ == "__main__":
    tasks = []
    add_task(tasks, "Read chapter 1")
    print(tasks)
    print("Tasks in list:", count_tasks(tasks))

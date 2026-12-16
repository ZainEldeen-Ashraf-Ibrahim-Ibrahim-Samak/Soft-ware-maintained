"""MiniTask: a small command-line task manager."""


def add_task(tasks, title):
    tasks.append(title)
    return tasks


def count_tasks(tasks):
    return len(tasks)


if __name__ == "__main__":
    tasks = []
    add_task(tasks, "Read chapter 1")
    print(tasks)
    print("Task count:", count_tasks(tasks))

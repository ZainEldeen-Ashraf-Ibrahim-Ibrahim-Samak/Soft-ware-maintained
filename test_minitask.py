import pytest

from minitask import add_task, count_tasks, remove_task


# Requirement: a normal title is stored.
def test_add_task_stores_title():
    tasks = []
    add_task(tasks, "Read chapter 1")
    assert tasks == ["Read chapter 1"]


# Requirement: count_tasks returns the number of tasks.
def test_count_tasks_returns_number_of_tasks():
    tasks = ["Read", "Practice"]
    assert count_tasks(tasks) == 2


# Requirement: removing an existing task removes it and returns True.
def test_remove_existing_task_returns_true():
    tasks = ["Read", "Practice"]
    result = remove_task(tasks, "Read")
    assert result is True
    assert tasks == ["Practice"]

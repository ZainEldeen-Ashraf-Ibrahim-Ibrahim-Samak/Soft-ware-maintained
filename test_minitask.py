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


@pytest.fixture
def sample_tasks():
    """A fresh list for every test, so tests stay independent."""
    return ["Read", "Practice", "Review"]


# Requirement: outer spaces are trimmed; other text is kept.
@pytest.mark.parametrize("title, expected", [
    ("Read", "Read"),
    ("  Practice  ", "Practice"),
    ("Submit project", "Submit project"),
    ("\tReview\n", "Review"),
])
def test_add_task_normalizes_title(title, expected):
    tasks = []
    add_task(tasks, title)
    assert tasks == [expected]


# Requirement: blank titles are rejected and not stored.
@pytest.mark.parametrize("title", ["", "   ", "\t\n"])
def test_add_task_rejects_blank_title(title):
    tasks = []
    with pytest.raises(ValueError, match="cannot be empty"):
        add_task(tasks, title)
    assert tasks == []


# Requirement: counting works for empty, one-item and three-item lists.
def test_count_tasks_empty_list():
    assert count_tasks([]) == 0


def test_count_tasks_one_task():
    assert count_tasks(["Read"]) == 1


def test_count_tasks_three_tasks(sample_tasks):
    assert count_tasks(sample_tasks) == 3


# Requirement: removing a missing task returns False and changes nothing.
def test_remove_missing_task_returns_false(sample_tasks):
    before = list(sample_tasks)
    assert remove_task(sample_tasks, "Sleep") is False
    assert sample_tasks == before


def test_remove_from_empty_list_returns_false():
    assert remove_task([], "Read") is False

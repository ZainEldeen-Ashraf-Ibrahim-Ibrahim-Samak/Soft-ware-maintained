# Week 4: Branches, merging and conflict resolution

## Branch diagram
```
main                  A ---------- B ------ M
                       \          /        /
feature/task-count      ---------B        /      (fast-forward: main moved to B)
feature/task-message    \---------- C ---/       (merge commit M, conflict resolved)
```

## Commands used
```bash
git switch -c feature/task-count      # edit the count label, then: git commit -am "..."
git switch main
git switch -c feature/task-message    # edit the same line differently, then commit
git switch main
git merge feature/task-count          # fast-forward
git merge feature/task-message        # CONFLICT in minitask.py
git status
# edit minitask.py, remove the markers
python -m pytest
git add minitask.py
git commit -m "Resolve task count label merge conflict"
```

## The conflict
```
<<<<<<< HEAD
    print("Total tasks:", count_tasks(tasks))
=======
    print("Tasks in list:", count_tasks(tasks))
>>>>>>> feature/task-message
```

## Decision
Kept `Total tasks:` because it is shorter and matches what `count_tasks` returns.

## Why test after resolving a conflict?
Removing the markers only makes the file readable to Python again. The combined code can still lose a change
from one side or behave wrongly, so the suite must run before the merge is committed. The tests do not check
the printed label, so `python minitask.py` was also run to check it.

## Note on the lab
`count_tasks` was already part of the Week 1 starter, so `feature/task-count` changes how the count is shown.

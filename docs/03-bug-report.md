# Week 7: Bug report

**Title:** Removing a missing task reports success

**Environment**
- Python version: 3.13.18
- Commit: e411a92 (defect injected into a throwaway copy, never committed)
- Operating system: Linux

**Steps to reproduce**
1. Create a task list containing "Read".
2. Try to remove "Practice".

**Expected:** returns `False`, list unchanged.

**Actual:** returns `True` although nothing was removed.

**Evidence:** [before the fix](evidence/before-fix.txt) (2 failing tests), [after the fix](evidence/after-fix.txt) (all pass).

**Impact:** a caller may tell the user a task was removed when it was not.

**Fix**
```python
if title not in tasks:
    return False   # was: return True
```

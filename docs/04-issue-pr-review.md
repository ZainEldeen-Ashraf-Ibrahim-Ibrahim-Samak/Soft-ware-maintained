# Week 8: Issue, pull request and review

## Issue: Reject blank task titles
**Problem:** the starter app accepts an empty or spaces-only title.

**Expected:** a blank title raises `ValueError` and is not added.

**Acceptance criteria**
- Empty strings are rejected.
- Spaces-only strings are rejected.
- Normal titles are stored.
- Automated tests cover these cases.

## Pull request description
**Purpose:** stop blank tasks from being stored.

**Changes:** `add_task` validates and trims titles; tests added.

**Tests:** `python -m pytest -v`

**Risk:** behaviour change. Blank titles now raise, and outer spaces are removed.

## Review comments
1. **Correctness:** Should a non-string title be supported? Today it fails with `AttributeError`.
2. **Testing:** Could we add a case with tabs and newlines only? The requirement says at least one non-space character.
3. **Optional, maintainability:** Validation could move into its own function if another operation needs it.

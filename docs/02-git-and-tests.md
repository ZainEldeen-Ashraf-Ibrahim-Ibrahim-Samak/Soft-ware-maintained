# Weeks 2-6: Git and testing notes

## Staging vs committing
`git add` puts selected changes in the staging area, the proposal for the next commit. It saves nothing to history.
`git commit` records what is staged as a named snapshot.

## Daily loop
```bash
git status
git diff            # unstaged changes
git add <file>
git diff --staged   # what the next commit will contain
git commit -m "Describe the behaviour change"
git log --oneline --graph
```

## Undo safely
| Goal | Command |
|---|---|
| Discard unstaged edits to a file (they are lost) | `git restore <file>` |
| Unstage but keep edits | `git restore --staged <file>` |
| Reverse an earlier commit with a new one | `git revert <commit-id>` |

## Why these test cases
| Cases | Reason |
|---|---|
| `Read`, `"  Practice  "`, `Submit project`, tabs/newlines | ordinary, outer spaces, inner space kept, other whitespace |
| `""`, `"   "`, `"\t\n"` | boundary of the "non-blank" rule |
| 0, 1, 3 tasks | empty, smallest and typical lists |
| missing title, empty list | `remove_task` must not report success |

The `sample_tasks` fixture returns a new list each time, so no test depends on another.

## Not tested (needs a product decision)
- Are duplicate titles allowed? The code currently allows them and removes the first match.
- Are non-string titles supported?

# Week 2: git status and git log transcript

```
$ git status
On branch main
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	docs/evidence/git-transcript.md

nothing added to commit but untracked files present (use "git add" to track)

$ git log --oneline
ee79a49 Document branching and conflict resolution
aacef15 Resolve task count label merge conflict
e7ca5dd Label the count as total tasks
acd4f5e Describe the count as tasks in list
68f6a77 Document weekly exercises and add GitHub templates
e411a92 Merge branch 'test/edge-cases'
d8833f0 Merge branch 'feature/remove-task-and-tests'
68a4fcf Add edge case, parametrized and fixture tests
7e00bc0 Merge branch 'fix/reject-blank-titles'
3bdae62 Add first PyTest tests
0de806d Update greeting
469f6d3 Reject blank task titles
ae3c0b6 Add remove_task
e77b42b Add hello.py for Git practice
4a0a627 Create initial MiniTask program
```

**Staging vs committing:** `git add` selects changes for the next commit without saving them to history.
`git commit` saves the staged changes as a snapshot with an author, time and message.

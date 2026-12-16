# MiniTask: Software Maintenance and Evolution

مشروع بسيط بيطبّق سيشنات المادة على برنامج واحد لإدارة المهام.

## التشغيل
```bash
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python minitask.py
python -m pytest -v
```

## كل سيشن اتطبقت فين
| السيشن | الموضوع | مكانها |
|---|---|---|
| 1 | أنواع الـ maintenance | [docs/01](docs/01-maintenance-categories.md), `minitask.py` |
| 2 | أساسيات Git | `hello.py`, [docs/02](docs/02-git-and-tests.md), commit history |
| 3 | Git اليومي والـ history | commits صغيرة وبرانشات (`git log --oneline --graph`) |
| 4 | Branches, merge, conflicts | [docs/05](docs/05-branches-and-conflicts.md), commit history |
| 5 | PyTest | `test_minitask.py` |
| 6 | Edge cases, parametrize, fixtures | `test_minitask.py`, [docs/02](docs/02-git-and-tests.md) |
| 7 | Bug reproduction و regression | [docs/03](docs/03-bug-report.md), [docs/evidence](docs/evidence) |
| 8 | Issues, PRs, code review | [docs/04](docs/04-issue-pr-review.md), `.github/` |




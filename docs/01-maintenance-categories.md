# Week 1: Maintenance categories (MiniTask)

| Type | Requested change | Risk | How to verify |
|---|---|---|---|
| Corrective | Reject titles that contain only spaces | Code that relied on blank titles now gets `ValueError` | Parametrized blank-title test |
| Adaptive | Run on a newer Python version | Changed library or language behaviour | Run the full suite on the new version |
| Perfective | Add task search | New feature could change existing list behaviour | New search tests plus the existing tests |
| Preventive | Move title validation into one function | Refactor could alter trimming or errors | Existing tests stay green before and after |

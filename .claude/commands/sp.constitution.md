# Constitution – Phase I (In-Memory Python Todo App)

## Purpose
This constitution defines the architecture and rules for building the Phase 1 In-Memory Todo Console App using Spec-Driven Development.

Claude Code must strictly follow this constitution and the specs inside the `specs/` folder.

---

## Architecture
- The app is a **Python console application**.
- All tasks are stored **in memory** (a Python list).
- No database.
- No files.
- No external libraries except standard Python.

---

## Project Structure
```
/src
    main.py
    todo.py
/specs
    (spec files live here)
constitution.md
CLAUDE.md
README.md
```

---

## Task Model
Each task must follow this structure:

```
id: int
title: str
description: str
completed: bool
```

IDs are integers that auto-increment starting from 1.

---

## Allowed Operations (Phase 1)
- Add task
- Delete task
- Update task
- View all tasks
- Mark task as complete/incomplete

No extra features.

---

## Console Interface Rules
- User interacts through simple text menu.
- Example:
  ```
  1. Add Task
  2. View Tasks
  3. Update Task
  4. Delete Task
  5. Toggle Complete
  6. Exit
  ```
- Claude must implement input/output safely.

---

## Coding Rules
- Keep functions small and clean.
- No magic behavior.
- Only implement what the spec says.
- If a spec is ambiguous, Claude must ask for clarification.

---

## File Output Rules
- All Python code must go in `/src/`.
- No other folders should contain Python code.

---

## Regeneration Rules
If specs change, Claude regenerates only affected files.

---

## End of Constitution

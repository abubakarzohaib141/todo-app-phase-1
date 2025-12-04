# Feature: Update Task

## Goal
Modify the title or description of an existing task.

## Requirements
- Implement function:  
  `update_task(task_id: int, title: str, description: str) -> dict`
- If task doesn't exist, handle gracefully.
- Replace title and description with new values.
- Do NOT change the ID.
- Do NOT change completed status.

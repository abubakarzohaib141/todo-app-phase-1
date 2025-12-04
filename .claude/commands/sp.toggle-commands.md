# Feature: Toggle Task Completion

## Goal
Change a task's completion status between complete/incomplete.

## Requirements
- Implement function:  
  `toggle_complete(task_id: int) -> dict`
- Flip the `completed` boolean.
- Return updated task.
- If task not found → handle gracefully.

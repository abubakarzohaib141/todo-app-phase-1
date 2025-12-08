from sqlmodel import Session, select, or_
from app.models.todo import Todo, TodoCreate, TodoUpdate, PriorityLevel
from typing import Optional, List


class TodoService:
    @staticmethod
    def create_todo(session: Session, user_id: int, todo_data: TodoCreate) -> Todo:
        todo = Todo(**todo_data.dict(), user_id=user_id)
        session.add(todo)
        session.commit()
        session.refresh(todo)
        return todo

    @staticmethod
    def get_user_todos(
        session: Session,
        user_id: int,
        skip: int = 0,
        limit: int = 100,
        search: Optional[str] = None,
        priority: Optional[str] = None,
        completed: Optional[bool] = None,
        tag: Optional[str] = None,
        sort_by: str = "created_at",
        sort_order: str = "desc"
    ) -> list[Todo]:
        statement = select(Todo).where(Todo.user_id == user_id)

        # Search filter (by title or description)
        if search:
            statement = statement.where(
                or_(
                    Todo.title.ilike(f"%{search}%"),
                    Todo.description.ilike(f"%{search}%")
                )
            )

        # Priority filter
        if priority:
            statement = statement.where(Todo.priority == priority)

        # Completed filter
        if completed is not None:
            statement = statement.where(Todo.completed == completed)

        # Tag filter
        if tag:
            # Simple tag filtering (checks if tag is in the list)
            todos = session.exec(statement).all()
            todos = [t for t in todos if tag.lower() in [t.lower() for t in t.tags]]
            return todos

        # Sorting
        if sort_by == "priority":
            # Custom priority ordering: HIGH > MEDIUM > LOW
            priority_order = {"high": 0, "medium": 1, "low": 2}
            todos = session.exec(statement).all()
            todos.sort(
                key=lambda x: priority_order.get(x.priority.value, 3),
                reverse=(sort_order == "desc")
            )
            return todos[skip : skip + limit]
        elif sort_by == "due_date":
            statement = statement.order_by(
                Todo.due_date.asc() if sort_order == "asc" else Todo.due_date.desc()
            )
        elif sort_by == "title":
            statement = statement.order_by(
                Todo.title.asc() if sort_order == "asc" else Todo.title.desc()
            )
        else:  # created_at (default)
            statement = statement.order_by(
                Todo.created_at.asc() if sort_order == "asc" else Todo.created_at.desc()
            )

        return session.exec(statement).offset(skip).limit(limit).all()

    @staticmethod
    def get_todo_by_id(session: Session, todo_id: int, user_id: int) -> Todo:
        statement = select(Todo).where((Todo.id == todo_id) & (Todo.user_id == user_id))
        return session.exec(statement).first()

    @staticmethod
    def update_todo(session: Session, todo_id: int, user_id: int, todo_update: TodoUpdate) -> Todo:
        todo = TodoService.get_todo_by_id(session, todo_id, user_id)
        if not todo:
            return None

        update_data = todo_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(todo, key, value)

        session.add(todo)
        session.commit()
        session.refresh(todo)
        return todo

    @staticmethod
    def delete_todo(session: Session, todo_id: int, user_id: int) -> bool:
        todo = TodoService.get_todo_by_id(session, todo_id, user_id)
        if not todo:
            return False

        session.delete(todo)
        session.commit()
        return True

    @staticmethod
    def mark_done(session: Session, todo_id: int, user_id: int) -> Todo:
        return TodoService.update_todo(session, todo_id, user_id, TodoUpdate(completed=True))

    @staticmethod
    def mark_undone(session: Session, todo_id: int, user_id: int) -> Todo:
        return TodoService.update_todo(session, todo_id, user_id, TodoUpdate(completed=False))

from sqlmodel import Session, select
from app.models.todo import Todo, TodoCreate, TodoUpdate


class TodoService:
    @staticmethod
    def create_todo(session: Session, user_id: int, todo_data: TodoCreate) -> Todo:
        todo = Todo(**todo_data.dict(), user_id=user_id)
        session.add(todo)
        session.commit()
        session.refresh(todo)
        return todo

    @staticmethod
    def get_user_todos(session: Session, user_id: int) -> list[Todo]:
        statement = select(Todo).where(Todo.user_id == user_id).order_by(Todo.created_at.desc())
        return session.exec(statement).all()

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

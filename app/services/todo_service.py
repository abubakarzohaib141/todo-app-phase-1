from datetime import datetime
from app.database import get_connection
from app.models.todo import Todo
from app.logger import logger


class TodoService:
    @staticmethod
    def create(title: str, description: str = "") -> Todo:
        """Create a new todo"""
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO todos (title, description, created_at, updated_at)
            VALUES (?, ?, ?, ?)
        ''', (title, description, datetime.now(), datetime.now()))

        conn.commit()
        todo_id = cursor.lastrowid
        conn.close()

        logger.info(f"Created todo: {title} (ID: {todo_id})")
        return Todo(id=todo_id, title=title, description=description)

    @staticmethod
    def get_all() -> list:
        """Get all todos"""
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM todos ORDER BY created_at DESC')
        rows = cursor.fetchall()
        conn.close()

        todos = []
        for row in rows:
            todo = Todo(
                id=row['id'],
                title=row['title'],
                description=row['description'],
                completed=bool(row['completed']),
                created_at=row['created_at'],
                updated_at=row['updated_at']
            )
            todos.append(todo)

        return todos

    @staticmethod
    def get_by_id(todo_id: int) -> Todo:
        """Get todo by ID"""
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM todos WHERE id = ?', (todo_id,))
        row = cursor.fetchone()
        conn.close()

        if not row:
            return None

        return Todo(
            id=row['id'],
            title=row['title'],
            description=row['description'],
            completed=bool(row['completed']),
            created_at=row['created_at'],
            updated_at=row['updated_at']
        )

    @staticmethod
    def mark_done(todo_id: int) -> bool:
        """Mark todo as done"""
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE todos
            SET completed = 1, updated_at = ?
            WHERE id = ?
        ''', (datetime.now(), todo_id))

        conn.commit()
        success = cursor.rowcount > 0
        conn.close()

        if success:
            logger.info(f"Marked todo {todo_id} as done")
        return success

    @staticmethod
    def mark_undone(todo_id: int) -> bool:
        """Mark todo as undone"""
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE todos
            SET completed = 0, updated_at = ?
            WHERE id = ?
        ''', (datetime.now(), todo_id))

        conn.commit()
        success = cursor.rowcount > 0
        conn.close()

        if success:
            logger.info(f"Marked todo {todo_id} as undone")
        return success

    @staticmethod
    def delete(todo_id: int) -> bool:
        """Delete a todo"""
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute('DELETE FROM todos WHERE id = ?', (todo_id,))
        conn.commit()
        success = cursor.rowcount > 0
        conn.close()

        if success:
            logger.info(f"Deleted todo {todo_id}")
        return success

    @staticmethod
    def update(todo_id: int, title: str = None, description: str = None) -> bool:
        """Update a todo"""
        conn = get_connection()
        cursor = conn.cursor()

        if title:
            cursor.execute('''
                UPDATE todos
                SET title = ?, updated_at = ?
                WHERE id = ?
            ''', (title, datetime.now(), todo_id))

        if description is not None:
            cursor.execute('''
                UPDATE todos
                SET description = ?, updated_at = ?
                WHERE id = ?
            ''', (description, datetime.now(), todo_id))

        conn.commit()
        success = cursor.rowcount > 0
        conn.close()

        if success:
            logger.info(f"Updated todo {todo_id}")
        return success

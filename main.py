import sys
import os
from app.config import settings
from app.logger import logger
from app.error_handler import handle_error
from app.database import init_db
from app.services.todo_service import TodoService


def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_todos(todos):
    """Print todos in table format"""
    if not todos:
        print("\n📝 No todos yet!\n")
        return

    print("\n" + "=" * 70)
    print(f"{'ID':<5} {'Status':<10} {'Title':<40} {'Created':<15}")
    print("=" * 70)

    for todo in todos:
        status = "✓ Done" if todo.completed else "○ Todo"
        created = todo.created_at[:10] if todo.created_at else "N/A"
        title = todo.title[:37] + "..." if len(todo.title) > 40 else todo.title
        print(f"{todo.id:<5} {status:<10} {title:<40} {created:<15}")

    print("=" * 70 + "\n")


def show_menu():
    """Display main menu"""
    print("\n" + "=" * 70)
    print(f"{'Welcome to ' + settings.app_name:^70}")
    print("=" * 70)
    print("\n1. Add Todo")
    print("2. List Todos")
    print("3. View Todo")
    print("4. Mark as Done")
    print("5. Mark as Undone")
    print("6. Delete Todo")
    print("7. Exit")
    print("\n" + "=" * 70)


def add_todo():
    """Add a new todo"""
    print("\n--- Add New Todo ---")
    title = input("Enter todo title: ").strip()

    if not title:
        print("✗ Title cannot be empty")
        return

    description = input("Enter description (optional): ").strip()
    todo = TodoService.create(title, description)
    print(f"\n✓ Added: {todo.title} (ID: {todo.id})")


def list_todos():
    """List all todos"""
    print("\n--- All Todos ---")
    todos = TodoService.get_all()
    print_todos(todos)


def view_todo():
    """View a specific todo"""
    print("\n--- View Todo ---")
    try:
        todo_id = int(input("Enter todo ID: "))
        todo = TodoService.get_by_id(todo_id)

        if not todo:
            print(f"✗ Todo {todo_id} not found")
            return

        print("\n" + "=" * 70)
        print(f"ID: {todo.id}")
        print(f"Title: {todo.title}")
        print(f"Description: {todo.description}")
        print(f"Status: {'✓ Done' if todo.completed else '○ Todo'}")
        print(f"Created: {todo.created_at}")
        print(f"Updated: {todo.updated_at}")
        print("=" * 70 + "\n")

    except ValueError:
        print("✗ Invalid ID format")


def mark_done():
    """Mark todo as done"""
    print("\n--- Mark as Done ---")
    try:
        todo_id = int(input("Enter todo ID: "))
        success = TodoService.mark_done(todo_id)

        if success:
            todo = TodoService.get_by_id(todo_id)
            print(f"✓ Marked as done: {todo.title}")
        else:
            print(f"✗ Todo {todo_id} not found")

    except ValueError:
        print("✗ Invalid ID format")


def mark_undone():
    """Mark todo as undone"""
    print("\n--- Mark as Undone ---")
    try:
        todo_id = int(input("Enter todo ID: "))
        success = TodoService.mark_undone(todo_id)

        if success:
            todo = TodoService.get_by_id(todo_id)
            print(f"✓ Marked as undone: {todo.title}")
        else:
            print(f"✗ Todo {todo_id} not found")

    except ValueError:
        print("✗ Invalid ID format")


def delete_todo():
    """Delete a todo"""
    print("\n--- Delete Todo ---")
    try:
        todo_id = int(input("Enter todo ID: "))
        success = TodoService.delete(todo_id)

        if success:
            print(f"✓ Deleted todo {todo_id}")
        else:
            print(f"✗ Todo {todo_id} not found")

    except ValueError:
        print("✗ Invalid ID format")


def main():
    try:
        # Initialize database
        init_db()
        logger.info(f"Starting {settings.app_name}")

        while True:
            show_menu()
            choice = input("Select an option (1-7): ").strip()

            if choice == "1":
                add_todo()
            elif choice == "2":
                list_todos()
            elif choice == "3":
                view_todo()
            elif choice == "4":
                mark_done()
            elif choice == "5":
                mark_undone()
            elif choice == "6":
                delete_todo()
            elif choice == "7":
                print("\n✓ Goodbye!\n")
                break
            else:
                print("✗ Invalid option, please try again")

            input("\nPress Enter to continue...")

    except KeyboardInterrupt:
        print("\n\n✓ Goodbye!\n")
        sys.exit(0)
    except Exception as e:
        handle_error(e)
        sys.exit(1)


if __name__ == "__main__":
    main()

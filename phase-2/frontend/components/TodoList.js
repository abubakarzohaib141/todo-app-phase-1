import { useState, useEffect } from 'react';
import { todoAPI } from '../utils/api';

export default function TodoList() {
  const [todos, setTodos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [newTodo, setNewTodo] = useState('');
  const [description, setDescription] = useState('');

  useEffect(() => {
    fetchTodos();
  }, []);

  const fetchTodos = async () => {
    try {
      setLoading(true);
      const response = await todoAPI.getAll();
      setTodos(response.data);
      setError('');
    } catch (err) {
      setError('Failed to load todos');
    } finally {
      setLoading(false);
    }
  };

  const handleAddTodo = async (e) => {
    e.preventDefault();
    if (!newTodo.trim()) return;

    try {
      const response = await todoAPI.create(newTodo, description);
      setTodos([response.data, ...todos]);
      setNewTodo('');
      setDescription('');
    } catch (err) {
      setError('Failed to add todo');
    }
  };

  const handleMarkDone = async (id, completed) => {
    try {
      const response = completed
        ? await todoAPI.markUndone(id)
        : await todoAPI.markDone(id);
      setTodos(todos.map((todo) => (todo.id === id ? response.data : todo)));
    } catch (err) {
      setError('Failed to update todo');
    }
  };

  const handleDelete = async (id) => {
    try {
      await todoAPI.delete(id);
      setTodos(todos.filter((todo) => todo.id !== id));
    } catch (err) {
      setError('Failed to delete todo');
    }
  };

  return (
    <div className="space-y-6">
      {/* Add Todo Form */}
      <form onSubmit={handleAddTodo} className="space-y-4">
        <div>
          <label htmlFor="title" className="block text-sm font-medium text-gray-700">
            Add a new todo
          </label>
          <input
            id="title"
            type="text"
            value={newTodo}
            onChange={(e) => setNewTodo(e.target.value)}
            placeholder="What needs to be done?"
            className="mt-1 block w-full rounded-md border-gray-300 border shadow-sm px-3 py-2 focus:border-blue-500 focus:ring-blue-500"
          />
        </div>
        <div>
          <label htmlFor="description" className="block text-sm font-medium text-gray-700">
            Description (optional)
          </label>
          <textarea
            id="description"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            placeholder="Add description..."
            rows="3"
            className="mt-1 block w-full rounded-md border-gray-300 border shadow-sm px-3 py-2 focus:border-blue-500 focus:ring-blue-500"
          />
        </div>
        <button
          type="submit"
          className="w-full bg-blue-600 text-white py-2 px-4 rounded-md hover:bg-blue-700 font-medium"
        >
          Add Todo
        </button>
      </form>

      {/* Error Message */}
      {error && (
        <div className="rounded-md bg-red-50 p-4">
          <p className="text-sm text-red-700">{error}</p>
        </div>
      )}

      {/* Todo List */}
      {loading ? (
        <div className="text-center py-8">
          <p className="text-gray-500">Loading todos...</p>
        </div>
      ) : todos.length === 0 ? (
        <div className="text-center py-8">
          <p className="text-gray-500">📝 No todos yet! Add one to get started.</p>
        </div>
      ) : (
        <div className="space-y-2">
          {todos.map((todo) => (
            <div
              key={todo.id}
              className="flex items-center gap-3 p-4 border border-gray-200 rounded-lg hover:bg-gray-50"
            >
              <input
                type="checkbox"
                checked={todo.completed}
                onChange={() => handleMarkDone(todo.id, todo.completed)}
                className="w-5 h-5 text-blue-600 cursor-pointer"
              />
              <div className="flex-grow">
                <p
                  className={`font-medium ${
                    todo.completed ? 'line-through text-gray-400' : 'text-gray-900'
                  }`}
                >
                  {todo.title}
                </p>
                {todo.description && (
                  <p className="text-sm text-gray-600 mt-1">{todo.description}</p>
                )}
              </div>
              <button
                onClick={() => handleDelete(todo.id)}
                className="text-red-600 hover:text-red-700 font-medium text-sm"
              >
                Delete
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

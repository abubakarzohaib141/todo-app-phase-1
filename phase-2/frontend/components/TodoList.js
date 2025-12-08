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
    <div className="space-y-8">
      {/* Add Todo Form */}
      <form onSubmit={handleAddTodo} className="bg-white/50 backdrop-blur-sm p-6 rounded-2xl border border-white/60 shadow-sm transition-all hover:shadow-md">
        <div className="flex flex-col gap-4">
          <div className="relative">
            <input
              id="title"
              type="text"
              value={newTodo}
              onChange={(e) => setNewTodo(e.target.value)}
              placeholder="What needs to be done?"
              className="block w-full rounded-xl border-none bg-blue-50/50 px-5 py-4 text-gray-900 shadow-inner focus:ring-2 focus:ring-blue-500 focus:bg-white transition-all placeholder-blue-300/70 font-medium text-lg"
            />
          </div>
          <div className="flex gap-4 items-start">
            <textarea
              id="description"
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              placeholder="Add details (optional)..."
              rows="1"
              className="block w-full rounded-xl border-none bg-blue-50/50 px-5 py-3 text-gray-900 shadow-inner focus:ring-2 focus:ring-blue-500 focus:bg-white transition-all placeholder-blue-300/70 resize-none"
            />
            <button
              type="submit"
              className="bg-gradient-to-r from-blue-600 to-blue-500 text-white px-8 py-3 rounded-xl shadow-lg hover:shadow-blue-500/30 hover:from-blue-700 hover:to-blue-600 transition-all font-semibold whitespace-nowrap transform hover:-translate-y-0.5 active:translate-y-0"
            >
              Add Task
            </button>
          </div>
        </div>
      </form>

      {/* Error Message */}
      {error && (
        <div className="rounded-xl bg-red-50 p-4 border border-red-100 flex items-center gap-3 text-red-700 animate-pulse">
          <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
            <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7 4a1 1 0 11-2 0 1 1 0 012 0zm-1-9a1 1 0 00-1 1v4a1 1 0 102 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
          </svg>
          <p className="text-sm font-medium">{error}</p>
        </div>
      )}

      {/* Todo List */}
      {loading ? (
        <div className="text-center py-12">
          <div className="w-12 h-12 border-4 border-blue-200 border-t-blue-600 rounded-full animate-spin mx-auto mb-4"></div>
          <p className="text-gray-500 font-medium">Loading your tasks...</p>
        </div>
      ) : todos.length === 0 ? (
        <div className="text-center py-16 bg-white/30 rounded-3xl border border-dashed border-gray-300">
          <p className="text-6xl mb-4 opacity-80">📝</p>
          <p className="text-gray-500 text-lg font-medium">No tasks yet. Add one to get started!</p>
        </div>
      ) : (
        <div className="space-y-3">
          {todos.map((todo) => (
            <div
              key={todo.id}
              className={`group flex items-start gap-4 p-5 rounded-2xl border transition-all duration-200 hover:-translate-y-0.5 ${todo.completed
                  ? 'bg-gray-50/80 border-gray-100'
                  : 'bg-white border-white/60 shadow-sm hover:shadow-md hover:border-blue-100'
                }`}
            >
              <div className="pt-1">
                <input
                  type="checkbox"
                  checked={todo.completed}
                  onChange={() => handleMarkDone(todo.id, todo.completed)}
                  className="w-6 h-6 rounded-full border-2 border-gray-300 text-blue-600 focus:ring-blue-500 focus:ring-offset-0 cursor-pointer transition-all checked:border-blue-600"
                />
              </div>

              <div className="flex-grow min-w-0">
                <p
                  className={`font-medium text-lg transition-colors ${todo.completed ? 'line-through text-gray-400' : 'text-gray-900'
                    }`}
                >
                  {todo.title}
                </p>
                {todo.description && (
                  <p className={`text-sm mt-1 truncate ${todo.completed ? 'text-gray-300' : 'text-gray-500'}`}>
                    {todo.description}
                  </p>
                )}
              </div>

              <button
                onClick={() => handleDelete(todo.id)}
                className="opacity-0 group-hover:opacity-100 text-gray-400 hover:text-red-500 p-2 rounded-lg hover:bg-red-50 transition-all focus:opacity-100"
                title="Delete task"
              >
                <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
                  <path fillRule="evenodd" d="M9 2a1 1 0 00-.894.553L7.382 4H4a1 1 0 000 2v10a2 2 0 002 2h8a2 2 0 002-2V6a1 1 0 100-2h-3.382l-.724-1.447A1 1 0 0011 2H9zM7 8a1 1 0 012 0v6a1 1 0 11-2 0V8zm5-1a1 1 0 00-1 1v6a1 1 0 102 0V8a1 1 0 00-1-1z" clipRule="evenodd" />
                </svg>
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

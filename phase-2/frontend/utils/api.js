import axios from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export const apiClient = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Auth API calls
export const authAPI = {
  register: (email, password, fullName) =>
    apiClient.post('/api/auth/register', {
      email,
      password,
      full_name: fullName,
    }),
  login: (email, password) =>
    apiClient.post('/api/auth/login', null, {
      params: { email, password },
    }),
  logout: () => apiClient.post('/api/auth/logout'),
};

// Todo API calls
export const todoAPI = {
  getAll: () => apiClient.get('/api/todos'),
  getById: (id) => apiClient.get(`/api/todos/${id}`),
  create: (title, description = '') =>
    apiClient.post('/api/todos', {
      title,
      description,
      completed: false,
    }),
  update: (id, data) => apiClient.put(`/api/todos/${id}`, data),
  markDone: (id) => apiClient.put(`/api/todos/${id}/done`),
  markUndone: (id) => apiClient.put(`/api/todos/${id}/undone`),
  delete: (id) => apiClient.delete(`/api/todos/${id}`),
};

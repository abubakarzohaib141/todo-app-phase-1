# Phase 2 - Full Stack Todo App

A full-stack todo application with user authentication, built with FastAPI (backend) and Next.js (frontend).

## Tech Stack

- **Backend**: FastAPI + SQLModel + PostgreSQL (Neon DB)
- **Frontend**: Next.js + React + Tailwind CSS
- **Authentication**: JWT + BetterAuth
- **Database**: PostgreSQL (Neon DB)

## Project Structure

```
phase-2/
├── backend/
│   ├── app/
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   └── todo.py
│   │   ├── routes/
│   │   │   ├── auth.py
│   │   │   └── todo.py
│   │   ├── services/
│   │   │   ├── user_service.py
│   │   │   └── todo_service.py
│   │   ├── auth.py
│   │   ├── config.py
│   │   └── database.py
│   ├── main.py
│   ├── requirements.txt
│   └── .env.example
│
└── frontend/
    ├── pages/
    │   ├── _app.js
    │   ├── index.js
    │   ├── login.js
    │   ├── register.js
    │   └── todos.js
    ├── components/
    │   └── TodoList.js
    ├── contexts/
    │   └── AuthContext.js
    ├── utils/
    │   └── api.js
    ├── styles/
    │   └── globals.css
    ├── package.json
    ├── next.config.js
    ├── tailwind.config.js
    ├── postcss.config.js
    └── .env.example
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend folder:
```bash
cd phase-2/backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file from `.env.example`:
```bash
cp .env.example .env
```

5. Update `.env` with your Neon DB connection string:
```
DATABASE_URL=postgresql://user:password@host:5432/tododb
SECRET_KEY=your-super-secret-key
```

6. Run the server:
```bash
python main.py
# or
uvicorn main:app --reload
```

The backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend folder:
```bash
cd phase-2/frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create `.env.local` file from `.env.example`:
```bash
cp .env.example .env.local
```

4. Update `.env.local` if needed:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

5. Run the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## Features

### Authentication
- Register new account
- Login with email/password
- JWT token-based authentication
- Persistent user sessions

### Todo Management
- Create new todos with title and description
- View all your todos in a list
- Mark todos as done/undone
- Delete todos
- Real-time UI updates

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user

### Todos
- `GET /api/todos` - Get all user todos
- `GET /api/todos/{id}` - Get specific todo
- `POST /api/todos` - Create new todo
- `PUT /api/todos/{id}` - Update todo
- `PUT /api/todos/{id}/done` - Mark todo as done
- `PUT /api/todos/{id}/undone` - Mark todo as undone
- `DELETE /api/todos/{id}` - Delete todo

## Database Models

### User
```python
- id: Integer (Primary Key)
- email: String (Unique)
- full_name: String (Optional)
- hashed_password: String
- is_active: Boolean
- created_at: DateTime
- updated_at: DateTime
```

### Todo
```python
- id: Integer (Primary Key)
- title: String
- description: String (Optional)
- completed: Boolean
- user_id: Integer (Foreign Key → User)
- created_at: DateTime
- updated_at: DateTime
```

## Running Both Services

In two separate terminal windows:

**Terminal 1 (Backend):**
```bash
cd phase-2/backend
source venv/bin/activate
python main.py
```

**Terminal 2 (Frontend):**
```bash
cd phase-2/frontend
npm run dev
```

Then visit `http://localhost:3000` in your browser.

## Testing

### Backend
```bash
# Make a request to health check
curl http://localhost:8000/health
```

### Frontend
Visit `http://localhost:3000` and:
1. Register a new account
2. Login
3. Create, view, update, and delete todos

## Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://user:password@host:5432/tododb
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DEBUG=False
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME=Todo App
```

## Next Steps

- Deploy backend to a hosting service (Railway, Render, etc.)
- Deploy frontend to Vercel
- Add more features (sharing, categories, notifications, etc.)
- Implement better error handling
- Add unit and integration tests

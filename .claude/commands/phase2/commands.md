# Phase 2: Full-Stack Todo Web App — Claude Code Spec

## Overview
Turn Phase 1 CLI Todo app into a **multi-user web app** with:

- Backend: Python FastAPI + SQLModel + PostgreSQL
- Frontend: Next.js 16+ (App Router)
- Authentication: Better Auth (email/password only)
- JWT token verification
- Database: Neon PostgreSQL
- Spec-Driven Development using Claude Code + Spec-Kit Plus
- REST API with full CRUD
- Deployment-ready setup

Do **not invent extra features**. Use only what is specified.

---

## Environment Variables (.env)
```
# Backend
JWT_SECRET=7982f59a037a0ea2a73e088ecc0de03376da580ac15aa8eb2a5583a592fe7db6
DATABASE_URL=postgresql://postgres.exggjptdnbgxxxhdeqym:[YOUR-PASSWORD]@aws-1-ap-south-1.pooler.supabase.com:6543/postgres
# Frontend
NODE_ENV=production
NEXT_PUBLIC_APP_URL=http://localhost:3000
```

---

## Backend: FastAPI + SQLModel

1. Models:

```python
# User model
class User(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    email: str
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

# Task model
class Task(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    title: str
    description: str = ""
    completed: bool = False
    priority: str = "medium"
    tags: List[str] = []
    due_date: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

2. CRUD API Endpoints:

```
GET /api/{user_id}/tasks         → list tasks
POST /api/{user_id}/tasks        → create task
GET /api/{user_id}/tasks/{id}    → get task
PUT /api/{user_id}/tasks/{id}    → update task
DELETE /api/{user_id}/tasks/{id} → delete task
PATCH /api/{user_id}/tasks/{id}/complete → toggle completion
```

3. JWT verification:

```python
from fastapi.security import HTTPBearer
import jwt

security = HTTPBearer()
JWT_SECRET = os.environ["JWT_SECRET"]

def verify_token(token: str):
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        return payload["user_id"]
    except:
        raise HTTPException(status_code=401, detail="Invalid token")
```

---

## Frontend: Next.js + Better Auth

1. `auth.ts`

```ts
import { betterAuth } from "better-auth";

export const auth = betterAuth({
  emailAndPassword: { enabled: true },
});
```

2. `auth-client.ts`

```ts
import { createAuthClient } from "better-auth/react";

export const authClient = createAuthClient({ baseURL: process.env.NEXT_PUBLIC_APP_URL });

export const { signIn, signOut, signUp, useSession } = authClient;
```

3. Pages:

- `signin.tsx` → login form with **email/password only**
- `signup.tsx` → signup form with **email/password + optional profile image**
- `tasks.tsx` → display user tasks, allow add/update/delete/toggle
- `tasks/add.tsx` → add new task
- `tasks/edit/[id].tsx` → edit existing task

4. Forms must validate required fields (title, email, password).  
5. Frontend communicates with backend **via REST API** and sends JWT in `Authorization` header.

---

## Database: Neon PostgreSQL

- Use SQLModel + Alembic migrations
- Tables: `users`, `tasks`
- UTC timestamps for all datetime fields
- Connection string from `.env` → `DATABASE_URL`

---

## Deployment Instructions

- Backend: any cloud or local server (FastAPI + Uvicorn)
- Frontend: Vercel
- `.env` variables must be set in both backend and frontend
- Node environment: production
- HTTPS in production

---

## Spec-Driven Instructions for Claude

- Read this spec.md fully
- Generate **full backend folder** with:
  - `/src` folder
  - Models, CRUD routes, JWT middleware
  - Alembic migrations
  - README.md with setup instructions
- Generate **frontend folder** with:
  - Pages + components as specified
  - Better Auth fully wired (email/password only)
  - Forms validation
- Generate **.env.example** with placeholders for secrets
- Ensure **Phase 1 functionality is preserved**
- Follow **clean code principles**

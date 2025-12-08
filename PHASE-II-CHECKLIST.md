# Phase II - Completion Checklist

**Due Date:** December 14, 2025
**Status:** Ready for Deployment

## ✅ What's Complete

### Backend
- [x] FastAPI application with CORS middleware
- [x] SQLModel database models (User, Todo)
- [x] User authentication (register, login, JWT)
- [x] Password hashing with Argon2
- [x] Todo CRUD endpoints with JWT protection
- [x] Error handling and validation
- [x] Environment configuration from .env
- [x] Requirements.txt with all dependencies

### Frontend
- [x] Next.js application with React
- [x] Auth context for user management
- [x] Login page with email/password
- [x] Register page with full_name, email, password
- [x] Todo management page (todos.js)
- [x] TodoList component with full CRUD
- [x] Add todo with title + description
- [x] Mark todos as done/undone
- [x] Delete todos
- [x] Responsive UI with Tailwind CSS
- [x] API integration with axios
- [x] JWT token management

### Documentation
- [x] README.md with setup instructions
- [x] DEPLOYMENT.md with production guide
- [x] .env.example files for both backend and frontend
- [x] .gitignore for clean repo
- [x] Code committed and pushed to GitHub

## 🚀 Next Steps (Must Complete Before Submission)

### 1. Deploy Backend
**Recommended:** Render.com (Free tier available)

Instructions:
1. Go to render.com
2. Create new Web Service
3. Connect to your GitHub repo
4. Set build command: `pip install -r requirements.txt`
5. Set start command: `uvicorn main:app --host 0.0.0.0 --port 8000`
6. Add environment variables (see DEPLOYMENT.md)
7. Deploy

**After deployment, test:**
```bash
curl https://your-backend-url.render.com/health
# Should return: {"status":"ok"}
```

### 2. Deploy Frontend
**Recommended:** Vercel.com (Best for Next.js)

Instructions:
1. Go to vercel.com
2. Import your GitHub repo
3. Set root directory: `phase-2/frontend`
4. Add environment variable: `NEXT_PUBLIC_API_URL=https://your-backend-url`
5. Deploy

**After deployment, test:**
- Visit your Vercel URL
- Sign up with a new account
- Create a todo
- Mark it as done
- Delete it

### 3. Test End-to-End Flow

On production URLs:
- [ ] Register new account
- [ ] Login with credentials
- [ ] Add a todo with title and description
- [ ] Mark todo as done (checkbox should work)
- [ ] Mark todo as undone
- [ ] Delete todo
- [ ] Logout
- [ ] Login again to verify persistence
- [ ] Check responsive design on mobile

### 4. Record Demo Video (< 90 seconds)

Key things to show:
- Start at register page
- Register a new account
- Show login page
- Login with credentials
- Show main todo page
- Add 2-3 sample todos
- Mark one as done
- Delete one
- Show the beautiful UI
- Logout

**Tips:**
- Use NotebookLM for audio narration
- Or record with OBS Studio
- Keep it under 90 seconds
- Upload to YouTube or Google Drive
- Get the shareable link

### 5. Submit to Hackathon

Form: https://forms.gle/KMKEKaFUD6ZX4UtY8

**Required:**
- [ ] Public GitHub Repo Link: `https://github.com/abubakarzohaib141/todo-app-phase-1`
- [ ] Published App Link (Vercel URL)
- [ ] Demo Video Link (YouTube or Drive)
- [ ] WhatsApp Number (for live presentation invitation)

---

## 📋 Architecture Summary

### API Endpoints

**Auth:**
- `POST /api/auth/register` - Create account
- `POST /api/auth/login` - Get JWT token
- `POST /api/auth/logout` - Logout

**Todos:**
- `GET /api/todos` - List all user todos
- `POST /api/todos` - Create todo
- `GET /api/todos/{id}` - Get specific todo
- `PUT /api/todos/{id}` - Update todo
- `PUT /api/todos/{id}/done` - Mark as done
- `PUT /api/todos/{id}/undone` - Mark as undone
- `DELETE /api/todos/{id}` - Delete todo

### Database Schema

**Users Table:**
- id (PK)
- email (unique)
- full_name
- hashed_password
- is_active
- created_at
- updated_at

**Todos Table:**
- id (PK)
- user_id (FK)
- title
- description
- completed
- created_at
- updated_at

---

## 🛠️ Quick Commands

**Test backend locally:**
```bash
cd phase-2/backend
python main.py
# Backend runs on http://localhost:8000
```

**Test frontend locally:**
```bash
cd phase-2/frontend
npm run dev
# Frontend runs on http://localhost:3000
```

**Deploy (push to GitHub):**
```bash
cd /d/todo-app/todo-app
git add .
git commit -m "Your commit message"
git push origin main
```

---

## 📊 Scoring

- Phase II Completion: **150 points**
- Submission deadline: **December 14, 2025**
- Live presentation: **Sunday Dec 15** (optional, by invitation)

Good luck! 🚀

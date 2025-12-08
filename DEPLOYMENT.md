# Phase II - Deployment Guide

This guide covers deploying the Phase II todo app to production.

## Backend Deployment (Render)

### 1. Create a Render Account
- Go to [render.com](https://render.com)
- Sign up with GitHub

### 2. Create a New Web Service
- Click "New +"
- Select "Web Service"
- Connect your GitHub repository
- Select the repo: `todo-app-phase-1`

### 3. Configure the Web Service
**Settings:**
- Name: `todo-app-backend` (or similar)
- Environment: `Python 3`
- Region: Choose closest to you
- Branch: `main`
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn main:app --host 0.0.0.0 --port 8000`

### 4. Add Environment Variables
In Render dashboard, add these:
- `DATABASE_URL`: Your PostgreSQL connection string (e.g., from Neon)
- `SECRET_KEY`: Generate a strong key (at least 32 chars)
- `DEBUG`: `False`
- `ALGORITHM`: `HS256`
- `ACCESS_TOKEN_EXPIRE_MINUTES`: `30`

**To generate a SECRET_KEY:**
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 5. Deploy
- Render will auto-deploy when you push to GitHub
- Your backend URL will be: `https://todo-app-backend.render.com`

### 6. Verify Backend
```bash
curl https://todo-app-backend.render.com/health
```

---

## Frontend Deployment (Vercel)

### 1. Create a Vercel Account
- Go to [vercel.com](https://vercel.com)
- Sign up with GitHub

### 2. Import Project
- Click "Add New ..."
- Select "Project"
- Select your GitHub repo: `todo-app-phase-1`
- Click "Import"

### 3. Configure Project
**Root Directory:** `phase-2/frontend`

### 4. Add Environment Variables
Add in Vercel dashboard:
- `NEXT_PUBLIC_API_URL`: `https://todo-app-backend.render.com` (or your backend URL)

### 5. Deploy
- Click "Deploy"
- Vercel will build and deploy automatically
- Your frontend URL will be something like: `https://todo-app-xyz.vercel.app`

### 6. Verify Frontend
- Visit your frontend URL
- Try signing up and creating a todo

---

## Database Setup (Neon PostgreSQL - Optional)

If using PostgreSQL instead of SQLite:

### 1. Create Neon Account
- Go to [neon.tech](https://neon.tech)
- Sign up

### 2. Create Project
- Create new project
- Copy connection string

### 3. Update Backend
In Render environment variables:
```
DATABASE_URL=postgresql://user:password@host:5432/tododb
```

---

## Post-Deployment Checklist

- [ ] Backend health check works (`/health`)
- [ ] Can register new account on frontend
- [ ] Can login with registered account
- [ ] Can create todos
- [ ] Can mark todos as done/undone
- [ ] Can delete todos
- [ ] Frontend communicates with backend correctly

---

## Troubleshooting

### Backend not connecting
- Check `NEXT_PUBLIC_API_URL` in frontend matches backend URL
- Ensure CORS is enabled on backend
- Check backend logs in Render dashboard

### Database errors
- Verify `DATABASE_URL` is correct in Render
- For SQLite: ensure `./todos.db` path is valid
- For PostgreSQL: ensure connection string is valid

### Authentication fails
- Check `SECRET_KEY` is set in backend
- Verify JWT token generation works
- Check browser console for API errors

---

## Useful Commands

**Check backend logs (Render):**
```bash
# In Render dashboard, go to Logs tab
```

**Check frontend logs (Vercel):**
```bash
# In Vercel dashboard, go to Deployments → Logs
```

**Redeploy:**
- Push to GitHub (auto-redeploy both services)
- Or manually trigger in Render/Vercel dashboards

---

## Next Steps

1. After deployment, test the full flow end-to-end
2. Record a demo video (under 90 seconds)
3. Submit to the hackathon form with:
   - GitHub repo link
   - Deployed app link
   - Demo video link
   - WhatsApp number

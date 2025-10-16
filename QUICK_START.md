# 🚀 Quick Start Guide

## Setup in 3 Steps

### Step 1: Run Setup Script
```bash
cd todolist
setup.bat
```

This will:
- Create database migrations
- Apply migrations
- Create media directories

### Step 2: Create Admin User
```bash
py manage.py createsuperuser
```

### Step 3: Start Server
```bash
py manage.py runserver
```

## First Time Use

1. **Visit**: http://127.0.0.1:8000/register/
2. **Create Account**: Fill in registration form
3. **Start Using**: You'll be auto-logged in!

## Main Features

### 🔐 Authentication
- Register new account
- Login/Logout
- User profiles

### ✅ Task Management
- Create, edit, delete tasks
- Set priorities and due dates
- Add subtasks and comments
- Upload attachments

### 👥 Collaboration
- Share tasks with other users
- Collaborative editing
- View shared tasks

### 📊 Organization
- Personal categories
- Task filtering
- Search functionality
- Calendar view
- Analytics dashboard

## Quick Tips

- **Share a task**: Open task → Enter username → Click "Share Task"
- **Upload avatar**: Profile → Choose file → Update Profile
- **Add attachment**: Create/Edit task → Choose file → Save
- **Filter tasks**: Use dropdown filters on Tasks page
- **View analytics**: Click "Analytics" in navigation

## Default Pages

- **Dashboard**: http://127.0.0.1:8000/
- **Tasks**: http://127.0.0.1:8000/todos/
- **Categories**: http://127.0.0.1:8000/categories/
- **Calendar**: http://127.0.0.1:8000/calendar/
- **Analytics**: http://127.0.0.1:8000/analytics/
- **Profile**: http://127.0.0.1:8000/profile/

## Need Help?

- See **SETUP_INSTRUCTIONS.md** for detailed setup
- See **NEW_FEATURES.md** for complete feature list
- See **README.md** for full documentation

Enjoy! 🎉

# Quick Start Guide

## Run the Application

```bash
cd todolist
py manage.py runserver
```

## Access the Application

Open your browser and go to:
- **Dashboard**: http://127.0.0.1:8000/
- **Tasks**: http://127.0.0.1:8000/todos/
- **Categories**: http://127.0.0.1:8000/categories/
- **Calendar**: http://127.0.0.1:8000/calendar/
- **Analytics**: http://127.0.0.1:8000/analytics/
- **API**: http://127.0.0.1:8000/api/todos/
- **Admin**: http://127.0.0.1:8000/admin/

## First Steps

1. **Start the server** (command above)
2. **Open Dashboard** at http://127.0.0.1:8000/
3. **Click "Tasks"** in the navigation menu
4. **Add your first task** using the form
5. **Explore other pages** from the navigation

## Features to Try

### Tasks Page
- Add a new task with title, priority, category, and due date
- Use filters: All, Active, Completed, Favorites, Overdue
- Search tasks by keywords
- Click on a task to view details

### Task Details
- Add subtasks
- Add comments
- Edit task information
- Mark as complete/favorite

### Categories
- Create custom categories with icons and colors
- Organize your tasks

### Analytics
- View completion statistics
- See priority distribution
- Check status breakdown

### Calendar
- View tasks by due date
- See upcoming deadlines

## API Usage

### List all tasks
```bash
curl http://127.0.0.1:8000/api/todos/
```

### Create a task
```bash
curl -X POST http://127.0.0.1:8000/api/todos/ \
  -H "Content-Type: application/json" \
  -d '{"title":"My Task","priority":"high"}'
```

### Toggle completion
```bash
curl -X POST http://127.0.0.1:8000/api/todos/1/toggle/
```

## Troubleshooting

If you see any errors:

1. Make sure you're in the `todolist` directory
2. Run: `py manage.py migrate`
3. Restart the server: `py manage.py runserver`

## Create Admin User (Optional)

```bash
py manage.py createsuperuser
```

Then access admin at: http://127.0.0.1:8000/admin/

---

**Created by Hiren Patel**

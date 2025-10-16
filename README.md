# Modern Todo List Application

A full-featured todo list application built with Django, featuring a modern UI, multiple pages, and REST API for mobile platforms.

**Created by Hiren Patel**

## 🎯 30+ Advanced Features

### 📱 Multi-Page Application
- **Dashboard** - Overview with statistics and quick access
- **Tasks** - Complete task management with filters
- **Task Details** - Comprehensive task view with subtasks & comments
- **Categories** - Organize tasks by custom categories
- **Calendar** - View tasks by due date
- **Analytics** - Visual charts and statistics

### ✨ Task Management
- Create, Read, Update, Delete tasks
- Task titles, descriptions, and notes
- 4 Priority levels (Low, Medium, High, Urgent)
- 4 Status types (To Do, In Progress, Completed, Archived)
- Progress tracking (0-100%)
- Due date management with overdue detection
- Favorites system
- Tags support
- Time estimation (estimated & actual)
- File attachments support

### 🎨 Advanced Features
- **Subtasks** - Break down tasks into smaller steps
- **Comments** - Add comments and discussions
- **Categories** - Custom categories with icons and colors
- **Search** - Search by title, description, tags
- **Filters** - Multiple filter options (status, priority, category)
- **Analytics** - Completion rate, priority & status charts
- **Calendar View** - Tasks organized by due date

### 🔌 REST API
- Full CRUD operations
- Category management API
- Search & filter API
- Toggle completion endpoint
- Subtasks & comments API
- CORS enabled for mobile apps
- Pagination support

## Installation

1. Navigate to project directory:
```bash
cd todolist
```

2. Run migrations (already done):
```bash
py manage.py migrate
```

3. Create superuser (optional):
```bash
py manage.py createsuperuser
```

4. Start server:
```bash
py manage.py runserver
```

## Access Points

- **Web App**: http://127.0.0.1:8000/
- **API Root**: http://127.0.0.1:8000/api/
- **API Todos**: http://127.0.0.1:8000/api/todos/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## API Usage

See [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for detailed API documentation.

### Quick Example
```bash
# List all todos
curl http://127.0.0.1:8000/api/todos/

# Create a todo
curl -X POST http://127.0.0.1:8000/api/todos/ \
  -H "Content-Type: application/json" \
  -d '{"title":"My Task","priority":"high"}'

# Toggle completion
curl -X POST http://127.0.0.1:8000/api/todos/1/toggle/
```

## Mobile Integration

The API is ready for integration with:
- React Native
- Flutter
- iOS (Swift)
- Android (Kotlin/Java)
- Ionic
- Any HTTP client

CORS is enabled for cross-origin requests.

## Technology Stack

- Django 4.2.7
- Django REST Framework 3.16.1
- Django CORS Headers 4.9.0
- SQLite Database

## Project Structure

```
todolist/
├── todo/                   # Main app
│   ├── models.py          # Todo model
│   ├── views.py           # Web & API views
│   ├── serializers.py     # API serializers
│   ├── urls.py            # URL routing
│   └── templates/         # HTML templates
├── todolist/              # Project settings
└── db.sqlite3            # Database
```

## Features Breakdown

### Todo Model Fields
- `title` - Task title (required)
- `description` - Detailed description (optional)
- `completed` - Completion status
- `priority` - Low/Medium/High
- `due_date` - Optional deadline
- `created_at` - Auto timestamp
- `updated_at` - Auto update timestamp

### API Endpoints
- `GET /api/todos/` - List all todos
- `POST /api/todos/` - Create todo
- `GET /api/todos/{id}/` - Get single todo
- `PUT /api/todos/{id}/` - Update todo
- `PATCH /api/todos/{id}/` - Partial update
- `DELETE /api/todos/{id}/` - Delete todo
- `POST /api/todos/{id}/toggle/` - Toggle completion

### Search & Filter
- Search: `?search=keyword`
- Order: `?ordering=-created_at`
- Pagination: Automatic (10 per page)

## Development

To run in development mode:
```bash
py manage.py runserver
```

For mobile testing, use your local IP:
```bash
py manage.py runserver 0.0.0.0:8000
```

Then access from mobile: `http://YOUR_IP:8000/api/todos/`

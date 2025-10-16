# Todo List REST API Documentation

## Base URL
```
http://127.0.0.1:8000/api/
```

## Endpoints

### 1. List All Todos
**GET** `/api/todos/`

**Response:**
```json
{
  "count": 10,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Sample Todo",
      "description": "Description here",
      "completed": false,
      "priority": "medium",
      "due_date": "2024-12-31",
      "created_at": "2024-01-01T10:00:00Z",
      "updated_at": "2024-01-01T10:00:00Z"
    }
  ]
}
```

### 2. Create Todo
**POST** `/api/todos/`

**Request Body:**
```json
{
  "title": "New Task",
  "description": "Task description",
  "priority": "high",
  "due_date": "2024-12-31"
}
```

### 3. Get Single Todo
**GET** `/api/todos/{id}/`

### 4. Update Todo
**PUT** `/api/todos/{id}/`

**Request Body:**
```json
{
  "title": "Updated Task",
  "description": "Updated description",
  "completed": true,
  "priority": "low",
  "due_date": "2024-12-31"
}
```

### 5. Partial Update
**PATCH** `/api/todos/{id}/`

**Request Body:**
```json
{
  "completed": true
}
```

### 6. Delete Todo
**DELETE** `/api/todos/{id}/`

### 7. Toggle Todo Status
**POST** `/api/todos/{id}/toggle/`

**Response:**
```json
{
  "id": 1,
  "title": "Sample Todo",
  "completed": true,
  ...
}
```

## Search & Filter

### Search by title or description
```
GET /api/todos/?search=keyword
```

### Order by fields
```
GET /api/todos/?ordering=-created_at
GET /api/todos/?ordering=priority
GET /api/todos/?ordering=due_date
```

## Priority Values
- `low`
- `medium`
- `high`

## Mobile Integration Example

### React Native / Flutter
```javascript
// Fetch todos
fetch('http://YOUR_IP:8000/api/todos/')
  .then(response => response.json())
  .then(data => console.log(data));

// Create todo
fetch('http://YOUR_IP:8000/api/todos/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    title: 'New Task',
    priority: 'high'
  })
});

// Toggle todo
fetch('http://YOUR_IP:8000/api/todos/1/toggle/', {
  method: 'POST'
});
```

## CORS
CORS is enabled for all origins in development. Configure properly for production.

# Setup Instructions - Updated Todo List with Authentication

## New Features Added ✨

### 1. **User Authentication System**
- User registration with email
- Login/Logout functionality
- Password validation
- User profiles with avatar support

### 2. **User-Specific Data**
- Each user has their own todos
- Personal categories
- Private task management

### 3. **Task Sharing & Collaboration**
- Share tasks with other users
- View shared tasks
- Collaborative task management

### 4. **User Profile Management**
- Upload profile avatar
- Add bio and phone number
- Edit profile information

### 5. **Enhanced Security**
- Login required for all pages
- User-specific data filtering
- Protected routes

### 6. **File Upload Support**
- Task attachments
- Profile avatars
- Media file management

## Installation Steps

### 1. Create Migrations
```bash
cd todolist
py manage.py makemigrations
py manage.py migrate
```

### 2. Create Superuser (Admin)
```bash
py manage.py createsuperuser
```
Follow the prompts to create an admin account.

### 3. Create Media Directory
```bash
mkdir media
mkdir media\avatars
mkdir media\attachments
```

### 4. Run Server
```bash
py manage.py runserver
```

## Access the Application

1. **Register**: http://127.0.0.1:8000/register/
   - Create a new account
   - Fill in username, email, name, and password

2. **Login**: http://127.0.0.1:8000/login/
   - Use your credentials to login

3. **Dashboard**: http://127.0.0.1:8000/
   - View your personal dashboard

4. **Profile**: http://127.0.0.1:8000/profile/
   - Update your profile information

## New Features Usage

### Task Sharing
1. Open any task detail page
2. Enter username of person to share with
3. Click "Share Task"
4. They can now view and edit the task

### Profile Management
1. Click "Profile" in navigation
2. Upload avatar image
3. Add bio and phone number
4. Click "Update Profile"

### File Attachments
1. Create or edit a task
2. Use the attachment field to upload files
3. Files are stored in media/attachments/

## Important Notes

- All users must register/login to use the app
- Each user sees only their own tasks and shared tasks
- Categories are user-specific
- Old data without user assignment needs migration

## Troubleshooting

### If you get "NOT NULL constraint failed: todo_todo.user_id"
This means you have existing data. You need to either:

**Option 1: Delete old database (recommended for development)**
```bash
del db.sqlite3
py manage.py migrate
py manage.py createsuperuser
```

**Option 2: Keep old data**
You'll need to manually assign users to existing todos in Django admin.

### If media files don't show
Make sure:
1. MEDIA_ROOT and MEDIA_URL are in settings.py
2. Media URLs are configured in main urls.py
3. Media directories exist

## API Changes

The API now requires authentication. Update your API calls to include authentication headers.

## Summary of Changes

**Models Updated:**
- Added UserProfile model
- Added user field to Todo and Category
- Added shared_with field to Todo (many-to-many)
- Added user field to Comment

**Views Updated:**
- All views now require login (@login_required)
- User-specific filtering on all queries
- Added register, login, logout views
- Added profile view
- Added task sharing functionality

**Templates Added:**
- login.html
- register.html
- profile.html

**Forms Added:**
- RegisterForm
- TodoForm
- CategoryForm
- ProfileForm

**Settings Updated:**
- LOGIN_URL, LOGIN_REDIRECT_URL, LOGOUT_REDIRECT_URL
- MEDIA_URL and MEDIA_ROOT

Enjoy your enhanced Todo List application! 🎉

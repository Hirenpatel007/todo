from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from django.utils import timezone
from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Todo, Category, Comment, Subtask, UserProfile
from .serializers import TodoSerializer, CategorySerializer, CommentSerializer, SubtaskSerializer
from .forms import RegisterForm, TodoForm, CategoryForm, ProfileForm

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class TodoViewSet(viewsets.ModelViewSet):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description', 'tags']
    ordering_fields = ['created_at', 'priority', 'due_date', 'progress']

    @action(detail=True, methods=['post'])
    def toggle(self, request, pk=None):
        todo = self.get_object()
        todo.completed = not todo.completed
        if todo.completed:
            todo.completed_at = timezone.now()
        else:
            todo.completed_at = None
        todo.save()
        return Response(TodoSerializer(todo).data)

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'todo/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Invalid credentials')
    return render(request, 'todo/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    user_todos = Todo.objects.filter(Q(user=request.user) | Q(shared_with=request.user)).distinct()
    total = user_todos.count()
    completed = user_todos.filter(completed=True).count()
    active = user_todos.filter(completed=False).count()
    overdue = user_todos.filter(due_date__lt=timezone.now().date(), completed=False).count()
    categories = Category.objects.filter(user=request.user).annotate(todo_count=Count('todos'))
    recent = user_todos[:5]
    favorites = user_todos.filter(is_favorite=True)[:5]
    
    context = {
        'total': total,
        'completed': completed,
        'active': active,
        'overdue': overdue,
        'categories': categories,
        'recent': recent,
        'favorites': favorites,
    }
    return render(request, 'todo/dashboard.html', context)

@login_required
def todo_list(request):
    if request.method == 'POST':
        form = TodoForm(request.POST, request.FILES)
        if form.is_valid():
            todo = form.save(commit=False)
            todo.user = request.user
            todo.save()
            messages.success(request, 'Task created successfully!')
        return redirect('todo_list')
    
    filter_status = request.GET.get('status', 'all')
    filter_priority = request.GET.get('priority')
    filter_category = request.GET.get('category')
    search = request.GET.get('search')
    
    todos = Todo.objects.filter(Q(user=request.user) | Q(shared_with=request.user)).distinct()
    
    if filter_status == 'active':
        todos = todos.filter(completed=False)
    elif filter_status == 'completed':
        todos = todos.filter(completed=True)
    elif filter_status == 'favorites':
        todos = todos.filter(is_favorite=True)
    elif filter_status == 'overdue':
        todos = todos.filter(due_date__lt=timezone.now().date(), completed=False)
    
    if filter_priority:
        todos = todos.filter(priority=filter_priority)
    
    if filter_category:
        todos = todos.filter(category_id=filter_category)
    
    if search:
        todos = todos.filter(Q(title__icontains=search) | Q(description__icontains=search) | Q(tags__icontains=search))
    
    categories = Category.objects.filter(user=request.user)
    form = TodoForm()
    return render(request, 'todo/list.html', {
        'todos': todos, 
        'filter_status': filter_status,
        'categories': categories,
        'filter_priority': filter_priority,
        'filter_category': filter_category,
        'form': form,
    })

@login_required
def todo_detail(request, pk):
    todo = get_object_or_404(Todo, Q(user=request.user) | Q(shared_with=request.user), pk=pk)
    if request.method == 'POST':
        if 'add_comment' in request.POST:
            text = request.POST.get('comment_text')
            if text:
                Comment.objects.create(todo=todo, user=request.user, text=text)
        elif 'add_subtask' in request.POST:
            title = request.POST.get('subtask_title')
            if title:
                Subtask.objects.create(todo=todo, title=title)
        elif 'share_task' in request.POST:
            username = request.POST.get('share_username')
            try:
                from django.contrib.auth.models import User
                share_user = User.objects.get(username=username)
                todo.shared_with.add(share_user)
                messages.success(request, f'Task shared with {username}')
            except User.DoesNotExist:
                messages.error(request, 'User not found')
        return redirect('todo_detail', pk=pk)
    
    return render(request, 'todo/detail.html', {'todo': todo})

@login_required
def toggle_todo(request, pk):
    todo = get_object_or_404(Todo, Q(user=request.user) | Q(shared_with=request.user), pk=pk)
    todo.completed = not todo.completed
    if todo.completed:
        todo.completed_at = timezone.now()
    else:
        todo.completed_at = None
    todo.save()
    return redirect(request.META.get('HTTP_REFERER', 'todo_list'))

@login_required
def toggle_favorite(request, pk):
    todo = get_object_or_404(Todo, Q(user=request.user) | Q(shared_with=request.user), pk=pk)
    todo.is_favorite = not todo.is_favorite
    todo.save()
    return redirect(request.META.get('HTTP_REFERER', 'todo_list'))

@login_required
def delete_todo(request, pk):
    todo = get_object_or_404(Todo, user=request.user, pk=pk)
    todo.delete()
    messages.success(request, 'Task deleted successfully!')
    return redirect('todo_list')

@login_required
def edit_todo(request, pk):
    todo = get_object_or_404(Todo, user=request.user, pk=pk)
    if request.method == 'POST':
        form = TodoForm(request.POST, request.FILES, instance=todo)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('todo_detail', pk=pk)
    else:
        form = TodoForm(instance=todo)
    
    return render(request, 'todo/edit.html', {'form': form, 'todo': todo})

@login_required
def categories_view(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            category.user = request.user
            category.save()
            messages.success(request, 'Category created successfully!')
        return redirect('categories')
    
    categories = Category.objects.filter(user=request.user).annotate(todo_count=Count('todos'))
    form = CategoryForm()
    return render(request, 'todo/categories.html', {'categories': categories, 'form': form})

@login_required
def analytics(request):
    user_todos = Todo.objects.filter(Q(user=request.user) | Q(shared_with=request.user)).distinct()
    total = user_todos.count()
    completed = user_todos.filter(completed=True).count()
    completion_rate = (completed / total * 100) if total > 0 else 0
    
    low_count = user_todos.filter(priority='low').count()
    medium_count = user_todos.filter(priority='medium').count()
    high_count = user_todos.filter(priority='high').count()
    urgent_count = user_todos.filter(priority='urgent').count()
    
    priority_stats = {
        'low': low_count,
        'medium': medium_count,
        'high': high_count,
        'urgent': urgent_count,
        'low_percent': (low_count / total * 100) if total > 0 else 0,
        'medium_percent': (medium_count / total * 100) if total > 0 else 0,
        'high_percent': (high_count / total * 100) if total > 0 else 0,
        'urgent_percent': (urgent_count / total * 100) if total > 0 else 0,
    }
    
    todo_count = user_todos.filter(status='todo').count()
    in_progress_count = user_todos.filter(status='in_progress').count()
    completed_status_count = user_todos.filter(status='completed').count()
    archived_count = user_todos.filter(status='archived').count()
    
    status_stats = {
        'todo': todo_count,
        'in_progress': in_progress_count,
        'completed': completed_status_count,
        'archived': archived_count,
        'todo_percent': (todo_count / total * 100) if total > 0 else 0,
        'in_progress_percent': (in_progress_count / total * 100) if total > 0 else 0,
        'completed_percent': (completed_status_count / total * 100) if total > 0 else 0,
        'archived_percent': (archived_count / total * 100) if total > 0 else 0,
    }
    
    context = {
        'total': total,
        'completed': completed,
        'completion_rate': round(completion_rate, 1),
        'priority_stats': priority_stats,
        'status_stats': status_stats,
    }
    return render(request, 'todo/analytics.html', context)

@login_required
def calendar_view(request):
    todos = Todo.objects.filter(Q(user=request.user) | Q(shared_with=request.user), due_date__isnull=False).distinct()
    return render(request, 'todo/calendar.html', {'todos': todos})

@login_required
def toggle_subtask(request, pk):
    subtask = get_object_or_404(Subtask, pk=pk)
    subtask.completed = not subtask.completed
    subtask.save()
    return redirect('todo_detail', pk=subtask.todo.pk)

@login_required
def profile_view(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'todo/profile.html', {'form': form, 'profile': profile})

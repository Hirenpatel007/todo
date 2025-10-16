from django.contrib import admin
from .models import Todo, Category, Comment, Subtask, UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone']

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon', 'color', 'user']
    list_filter = ['user']

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'priority', 'status', 'category', 'due_date', 'completed', 'created_at']
    list_filter = ['priority', 'status', 'completed', 'category', 'user']
    search_fields = ['title', 'description', 'tags']

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['todo', 'user', 'text', 'created_at']

@admin.register(Subtask)
class SubtaskAdmin(admin.ModelAdmin):
    list_display = ['todo', 'title', 'completed', 'order']

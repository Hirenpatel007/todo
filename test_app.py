import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todolist.settings')
django.setup()

from todo.models import Todo, Category

print("Testing models...")
print(f"Total todos: {Todo.objects.count()}")
print(f"Total categories: {Category.objects.count()}")
print("Models working correctly!")

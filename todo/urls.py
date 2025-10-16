from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'todos', views.TodoViewSet)
router.register(r'categories', views.CategoryViewSet)

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.dashboard, name='dashboard'),
    path('todos/', views.todo_list, name='todo_list'),
    path('todos/<int:pk>/', views.todo_detail, name='todo_detail'),
    path('todos/<int:pk>/edit/', views.edit_todo, name='edit_todo'),
    path('todos/<int:pk>/toggle/', views.toggle_todo, name='toggle_todo'),
    path('todos/<int:pk>/favorite/', views.toggle_favorite, name='toggle_favorite'),
    path('todos/<int:pk>/delete/', views.delete_todo, name='delete_todo'),
    path('subtasks/<int:pk>/toggle/', views.toggle_subtask, name='toggle_subtask'),
    path('categories/', views.categories_view, name='categories'),
    path('analytics/', views.analytics, name='analytics'),
    path('calendar/', views.calendar_view, name='calendar'),
    path('profile/', views.profile_view, name='profile'),
    path('api/', include(router.urls)),
]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('users/', views.user_management, name='user_management'),
    path('items/', views.item_management, name='item_management'),
    path('categories/', views.category_management, name='category_management'),
    path('categories/<int:pk>/delete/', views.delete_category, name='delete_category'),
    path('users/<int:pk>/toggle/', views.toggle_user_status, name='toggle_user_status'),
    path('items/<int:pk>/delete/', views.delete_item_admin, name='delete_item_admin'),
]

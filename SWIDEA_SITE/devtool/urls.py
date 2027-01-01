
from django.urls import path
from . import views

urlpatterns = [
    path('devtool/', views.devtool_list, name='devtool-list'),
    path('devtool/create/', views.devtool_create, name='devtool-create'),
    path('devtool/<int:pk>/', views.devtool_detail, name='devtool-detail'),
    path('devtool/<int:pk>/update/', views.devtool_update, name='devtool-update'),
    path('devtool/<int:pk>/delete/', views.devtool_delete, name='devtool-delete'),
]


from django.urls import path
from . import views

urlpatterns = [
    path('', views.idea_list, name='idea-list'),
    path('idea/create/', views.idea_create, name='idea-create'),
    path('idea/<int:pk>/', views.idea_detail, name='idea-detail'),
    path('idea/<int:pk>/update/', views.idea_update, name='idea-update'),
    path('idea/<int:pk>/delete/', views.idea_delete, name='idea-delete'),
    path('idea/<int:pk>/star/',views.idea_star, name ='idea-star'),
    path('idea/<int:pk>/interest/',views.idea_interest , name= 'idea-interest'),
]
from django.urls import path
from . import views


urlpatterns = [
    path('', views.review_list, name='review_list'),
    path('review/<int:pk>/', views.review_detail, name='review_detail'),
    path('director/<int:pk>/', views.director_detail, name='director_detail'),
]
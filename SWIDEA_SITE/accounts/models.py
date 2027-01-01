# accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):  # Django 기본 User의 필드와 기능을 그대로 상속
    nickname = models.CharField(max_length=20, blank=True)  # 우리가 추가하는 필드
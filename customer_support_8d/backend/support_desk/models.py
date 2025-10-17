from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

class Team(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class User(AbstractUser):
    ROLE_CHOICES = (
        ('agent', '担当者'),
        ('leader', 'チームリーダー'),
        ('admin', '管理者'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='agent')
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True, blank=True)

class Incident(models.Model):
    STATUS_CHOICES = (
        ('open', 'オープン'),
        ('in_progress', '対応中'),
        ('closed', 'クローズ'),
    )
    D_STEP_CHOICES = [
        (f'D{i}', f'D{i}') for i in range(9)
    ]

    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    current_step = models.CharField(max_length=2, choices=D_STEP_CHOICES, default='D0')
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True, blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='created_incidents', on_delete=models.CASCADE)
    assignee = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='assigned_incidents', on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Comment(models.Model):
    incident = models.ForeignKey(Incident, related_name='comments', on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Comment by {self.user.username} on {self.incident.title}'

class Attachment(models.Model):
    incident = models.ForeignKey(Incident, related_name='attachments', on_delete=models.CASCADE)
    file = models.FileField(upload_to='attachments/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name
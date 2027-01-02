#posts/models.py

from django.db import models

class Idea(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    interest = models.IntegerField()
    devtool = models.ForeignKey('devtool.Devtool',on_delete=models.SET_NULL, null=True)
    image = models.ImageField(upload_to='images/')

    def __str__(self):
        return self.title


class IdeaStar(models.Model):
    user = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
    idea = models.ForeignKey('idea.Idea', on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'idea')
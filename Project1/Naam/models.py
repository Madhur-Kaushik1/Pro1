from django.db import models
from django.contrib.auth.models import User

class model_class(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=25)
    title = models.CharField(max_length=50)
    desc = models.TextField(max_length=500)
    created = models.TimeField(auto_now_add=True)
    updated = models.TimeField(auto_now=True)

    def __str__(self):
        return self.title
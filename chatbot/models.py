from django.db import models

class FAQ(models.Model):
    question = models.CharField(max_length=400, unique=True)
    answer = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question

class Memory(models.Model):
    user_question = models.CharField(max_length=500)
    timestamp = models.DateTimeField(auto_now_add=True)
    reviewed = models.BooleanField(default=False)
    note = models.TextField(blank=True, null=True)

    def __str__(self):
        return f'Memory: {self.user_question[:80]}'

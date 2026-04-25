from django.db import models

class ChatRule(models.Model):
    keyword = models.CharField(max_length=255)
    response = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.keyword

    class Meta:
        ordering = ['-created_at']


class FallbackResponse(models.Model):
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message[:50]

    class Meta:
        ordering = ['-created_at']


class ChatLog(models.Model):
    user_message = models.TextField()
    bot_response = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user_message[:50]}..."

    class Meta:
        ordering = ['-created_at']

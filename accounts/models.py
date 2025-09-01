from django.db import models
# Add import for User
from django.contrib.auth.models import User

# Create your models here.

# Note model
class Note(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	content = models.TextField()
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"Note by {self.user.username} at {self.created_at}"[:50]

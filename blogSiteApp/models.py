from django.db import models
from datetime import datetime

# Create your models here.

class Article (models.Model):
  title = models.CharField(max_length=250)
  content = models.TextField()
  slug = models.SlugField(max_length=250, unique=True, blank=True, null=True)
  date_published = models.DateTimeField(default=datetime.now)

  def getTitle(self):
    return self.title
  

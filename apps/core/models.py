from django.db import models
class Testimonial(models.Model):
 name=models.CharField(max_length=120); business=models.CharField(max_length=160,blank=True); message=models.TextField(); approved=models.BooleanField(default=False); created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return self.name

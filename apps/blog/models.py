from django.db import models
from django.urls import reverse
class Post(models.Model):
 title=models.CharField(max_length=220); slug=models.SlugField(unique=True); category=models.CharField(max_length=80,default='Business Tips')
 excerpt=models.TextField(); content=models.TextField(); featured_image=models.ImageField(upload_to='blog/',blank=True,null=True)
 author=models.CharField(max_length=120,default='Alabi Alfred'); published=models.BooleanField(default=False); featured=models.BooleanField(default=False)
 published_at=models.DateTimeField(auto_now_add=True); seo_title=models.CharField(max_length=220,blank=True); seo_description=models.TextField(blank=True)
 class Meta: ordering=['-published_at']
 def __str__(self): return self.title
 def get_absolute_url(self): return reverse('post_detail',args=[self.slug])

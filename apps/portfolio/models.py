from django.db import models
from django.urls import reverse
class Project(models.Model):
 CATEGORY=[('website','Website'),('ecommerce','E-commerce'),('system','Business System'),('branding','Branding')]
 title=models.CharField(max_length=180); slug=models.SlugField(unique=True); category=models.CharField(max_length=30,choices=CATEGORY); client=models.CharField(max_length=180,blank=True)
 short_description=models.TextField(); challenge=models.TextField(blank=True); solution=models.TextField(blank=True); features=models.TextField(blank=True,help_text='One feature per line')
 cover_image=models.ImageField(upload_to='portfolio/',blank=True,null=True); website_url=models.URLField(blank=True); status=models.CharField(max_length=60,default='In progress')
 featured=models.BooleanField(default=False); order=models.PositiveIntegerField(default=0); created_at=models.DateTimeField(auto_now_add=True)
 class Meta: ordering=['order','-created_at']
 def __str__(self): return self.title
 def get_absolute_url(self): return reverse('project_detail',args=[self.slug])
 def feature_list(self): return [x.strip() for x in self.features.splitlines() if x.strip()]

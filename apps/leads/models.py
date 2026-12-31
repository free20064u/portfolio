from django.db import models
class QuoteRequest(models.Model):
 STATUS=[('new','New'),('contacted','Contacted'),('quoted','Quoted'),('won','Won'),('lost','Lost')]
 name=models.CharField(max_length=140); email=models.EmailField(blank=True); phone=models.CharField(max_length=40); business_name=models.CharField(max_length=180,blank=True); business_type=models.CharField(max_length=140,blank=True)
 service_needed=models.CharField(max_length=140); budget_range=models.CharField(max_length=100,blank=True); message=models.TextField(); preferred_contact=models.CharField(max_length=30,default='WhatsApp')
 status=models.CharField(max_length=20,choices=STATUS,default='new'); created_at=models.DateTimeField(auto_now_add=True)
 class Meta: ordering=['-created_at']
 def __str__(self): return f'{self.name} - {self.service_needed}'
class NewsletterSubscriber(models.Model):
 email=models.EmailField(unique=True); active=models.BooleanField(default=True); created_at=models.DateTimeField(auto_now_add=True)

from django.contrib import admin
from .models import QuoteRequest,NewsletterSubscriber
@admin.register(QuoteRequest)
class QuoteAdmin(admin.ModelAdmin): list_display=['name','phone','service_needed','status','created_at']; list_filter=['status','service_needed']
admin.site.register(NewsletterSubscriber)

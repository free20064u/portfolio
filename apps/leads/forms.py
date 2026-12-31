from django import forms
from .models import QuoteRequest
SERVICES=[('Business Website','Business Website'),('E-commerce','E-commerce'),('Web App / System','Web App / System'),('UI/UX Design','UI/UX Design'),('Branding','Branding'),('Maintenance','Maintenance'),('Other','Other')]
class QuoteRequestForm(forms.ModelForm):
 service_needed=forms.ChoiceField(choices=SERVICES)
 class Meta:
  model=QuoteRequest; fields=['name','email','phone','business_name','business_type','service_needed','budget_range','message','preferred_contact']
  widgets={'message':forms.Textarea(attrs={'rows':5})}

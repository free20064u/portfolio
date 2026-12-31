from django.shortcuts import render,redirect
from django.contrib import messages
from apps.portfolio.models import Project
from apps.blog.models import Post
from apps.leads.forms import QuoteRequestForm
def home(request): return render(request,'core/home.html',{'projects':Project.objects.filter(featured=True)[:3],'posts':Post.objects.filter(published=True)[:3]})
def about(request): return render(request,'core/about.html')
def services(request): return render(request,'core/services.html')
def packages(request): return render(request,'core/packages.html')
def contact(request):
 form=QuoteRequestForm(request.POST or None)
 if request.method=='POST' and form.is_valid():
  form.save(); messages.success(request,'Thank you. Your request has been received. We will contact you within 1 business day.'); return redirect('contact')
 return render(request,'core/contact.html',{'form':form})

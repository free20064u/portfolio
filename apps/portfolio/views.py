from django.shortcuts import render,get_object_or_404
from .models import Project
def project_list(request):
 cat=request.GET.get('category'); qs=Project.objects.all()
 if cat: qs=qs.filter(category=cat)
 return render(request,'portfolio/list.html',{'projects':qs,'category':cat})
def project_detail(request,slug): return render(request,'portfolio/detail.html',{'project':get_object_or_404(Project,slug=slug)})

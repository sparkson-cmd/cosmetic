from django.shortcuts import render
from .models import Why_Choose_Us,FAQ,Learn
from django.views import generic
from django.db.models import Q
# Create your views here.
def aboutus(request):
    faqs=FAQ.objects.all()[:4]
    why_us=Why_Choose_Us.objects.all()
    return render(request,'siteinformation/aboutus.html',context={'why_us':why_us,'faqs':faqs})

def faq(request):
    faqs=FAQ.objects.all()
    return render(request,'siteinformation/faq.html',context={'faqs':faqs})

class Learn_list(generic.ListView):
    queryset=Learn.objects.filter(publish=True)
    paginate_by=6
    template_name='siteinformation/blog.html'
    context_object_name='blogs'

class LearnDetailView(generic.DetailView):
    model = Learn
    template_name = "siteinformation/blog_detail.html"
    context_object_name='blog'

class search_blog(generic.ListView):
    template_name='siteinformation/blog.html'
    model=Learn
    context_object_name='blogs'
    # paginate_by=9
    def get_queryset(self):
        query=self.request.GET.get("q")
        blogs = Learn.objects.filter(Q(title__icontains=query)) 
        return blogs
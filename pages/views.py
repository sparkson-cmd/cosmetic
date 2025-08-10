from django.shortcuts import render,get_object_or_404
from .models import Product,Category
from django.core.paginator import Paginator
from siteinformation.models import Why_Choose_Us,FAQ,Learn
from django.db.models import Q
from django.views import generic
# Create your views here.
def home(request):
    faqs=FAQ.objects.all()[:4]
    categories=Category.objects.filter(show_home=True)[0:4]
    products_first=Product.objects.order_by('-date_time_create').filter(status='e')[:4]
    products_second=Product.objects.order_by('-date_time_create').filter(status='e')[4:8]
    trend_products_first=Product.objects.order_by('-date_time_create').filter(trend=True)[:4]
    trend_products_second=Product.objects.order_by('-date_time_create').filter(trend=True)[4:8]
    why_us=Why_Choose_Us.objects.order_by('-created')[:4]
    learns=Learn.objects.filter(publish=True).order_by('-created')[:3]
    return render(request,'pages/home.html',context={'why_us':why_us,'products_first':products_first,'products_second':products_second,'categories':categories,'trend_products_first':trend_products_first,'trend_products_second':trend_products_second,'faqs':faqs,'learns':learns})

class Product_list(generic.ListView):
    queryset=Product.objects.all()
    paginate_by=6
    template_name='pages/product_list.html'
    context_object_name='allproducts'

class ProductDetailView(generic.DetailView):
    model = Product
    template_name = "pages/product_detail.html"
    context_object_name='product'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] =Category.objects.all() 
        return context

class ProductOfCategoryListView(generic.ListView):
    template_name='pages/products_category.html'
    model=Category
    def get_context_data(self, **kwargs):
        pk=self.kwargs['pk']
        categorie=get_object_or_404(Category,pk=pk)
        product_category=categorie.product.all()
        paginated = Paginator(product_category, 6)
        page_number = self.request.GET.get('page') #Get the requested page number from the URL
        page = paginated.get_page(page_number)
        context = super().get_context_data(**kwargs)
        context["page_obj"] = page
        context["categories"] =Category.objects.all()
        context["current"] =categorie
        context['product_category']=page
        return context

class search_product(generic.ListView):
    template_name='pages/product_list.html'
    model=Product
    context_object_name='allproducts'
    # paginate_by=9
    def get_queryset(self):
        query=self.request.GET.get("q")
        allproducts = Product.objects.filter(Q(persian_title__icontains=query) | Q(english_title__icontains=query)) 
        return allproducts
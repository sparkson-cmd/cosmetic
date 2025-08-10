from django.urls import path
from pages import views
urlpatterns = [
    path('',views.home,name='home'),
    path('list',views.Product_list.as_view(),name='productlist'),
    path('product_detail/<int:pk>',views.ProductDetailView.as_view(),name='product_detail'),
    path('product_category/<int:pk>',views.ProductOfCategoryListView.as_view(),name='product_category'),
    path('searching/',views.search_product.as_view(),name='searching'),
]
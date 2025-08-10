from django.urls import path
from siteinformation import views
urlpatterns = [
    path('aboutus/',views.aboutus,name='aboutus'),
    path('faq/',views.faq,name='faq'),
    path('blogs/',views.Learn_list.as_view(),name='blogs'),
    path('blog_detail/<int:pk>',views.LearnDetailView.as_view(),name='blog_detail'),
    path('blog_search/',views.search_blog.as_view(),name='search'),

]
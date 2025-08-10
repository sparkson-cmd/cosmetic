from django.contrib import admin
from .models import Category,Colors,Product
# Register your models here.

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display=['title','show_home']
    search_fields=['title']
    ordering=['-created']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display=['english_title','orginal_price','discount_price','count','status','trend']
    list_filter=['category']
    ordering=['-date_time_create']
    search_fields=['english_title','persian_title']

@admin.register(Colors)
class ColorsAdmin(admin.ModelAdmin):
    list_display=['color']
    search_fields=['color']

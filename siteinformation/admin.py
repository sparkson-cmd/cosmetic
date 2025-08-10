from django.contrib import admin
from .models import Aboutus,Why_Choose_Us,FAQ,Learn
# Register your models here.

@admin.register(Aboutus)
class AboutUsAdmin(admin.ModelAdmin):
    list_display=['phone_number','number_of_client','number_of_sale']
    ordering=['-created']

# @admin.register(ContactUs)
# class ContactUsAdmin(admin.ModelAdmin):
#     list_display=['fullname','email','show_as_client_think','created']
#     ordering=['-created']
#     search_fields=['fullname']
   
@admin.register(Why_Choose_Us)
class Why_Choose_UsAdmin(admin.ModelAdmin):
    list_display=['title']
    ordering=['-created']
    search_fields=['title']

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display=['question']
    ordering=['-created']
    search_fields=['question']

@admin.register(Learn)
class LearnAdmin(admin.ModelAdmin):
    list_display=['title']
    ordering=['-created']
    search_fields=['title']

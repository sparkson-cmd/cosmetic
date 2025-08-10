from .models import Aboutus

def about_us(request):
    about=Aboutus.objects.last()
    return {'about':about}
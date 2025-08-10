from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
from django.utils.html import format_html



class Customeuser(AbstractUser):
    email=models.EmailField(_('email'),max_length=254)
    phone=models.CharField(_('phone'),max_length=11,default='09122222222')

    
    def __str__(self):
        return self.username
    
    class Meta:
        verbose_name=_('CustomeUser') 
        verbose_name_plural=_('CustomeUsers')

# class Profile(models.Model):
#     user=models.OneToOneField(Customeuser, verbose_name=_("user"), on_delete=models.CASCADE,related_name='profile')
#     phone=models.PositiveIntegerField(_("phone"))
#     location=models.CharField(_("location"), max_length=50)
#     created=models.DateTimeField(_("created"), auto_now_add=True)
#     updated=models.DateTimeField(_("updated"), auto_now=True)
    

#     class Meta:
#         verbose_name = _("Profile")
#         verbose_name_plural = _("Profiles")

#     def avatar_tag(self):
#         return format_html('<img width=100px height=100px src="{}" />'. format(self.avatar.url))

#     def __str__(self):
#         return self.user.username
from django.db import models
from django.utils.translation import gettext_lazy as _
# Create your models here.
class Aboutus(models.Model):
    shop_name=models.CharField(_("shop_name"), max_length=50,null=True)
    work_description=models.TextField(verbose_name=_('work_description'))
    logo=models.ImageField(_("logo"), upload_to='logo/')
    number_of_client=models.IntegerField(_("number_of_client"))
    number_of_sale=models.IntegerField(_("number_of_sale"))
    phone_number=models.CharField(_("phone_number"), max_length=11)
    instagram_id=models.CharField(_("instagram_id"), max_length=40,null=True,blank=True)
    whatsapp_number=models.CharField(_("whatsapp_number"), max_length=10,null=True,blank=True)
    telegram_id=models.CharField(_("telegram_id"), max_length=40,null=True,blank=True)
    created=models.DateTimeField(_("created"), auto_now_add=True)
    updated=models.DateTimeField(_("updated"), auto_now=True)
    def __str__(self):
        return self.phone_number
    class Meta:
        verbose_name = _("AboutUs")
        verbose_name_plural = _("AboutUs")

class Why_Choose_Us(models.Model):
    title=models.CharField(_("title"), max_length=100)
    created=models.DateTimeField(_("created"), auto_now_add=True)
    updated=models.DateTimeField(_("updated"), auto_now=True)
    

    class Meta:
        verbose_name = _("Why_Choose_Us")
        verbose_name_plural = _("Why_Choose_Us")

    def __str__(self):
        return self.title

class FAQ(models.Model):
    question=models.CharField(_("question"), max_length=100)
    answer=models.TextField(_("answer"))
    created=models.DateTimeField(_("created"), auto_now_add=True)
    updated=models.DateTimeField(_("updated"), auto_now=True)
    

    class Meta:
        verbose_name = _("FAQ")
        verbose_name_plural = _("FAQs")

    def __str__(self):
        return self.question

class Learn(models.Model):
    title=models.CharField(_("title"), max_length=100)
    cover=models.ImageField(_("cover"), upload_to='learn/')
    text1=models.TextField(_("text1"))
    image2=models.ImageField(_("image2"), upload_to='learn/')
    text2=models.TextField(_("text2"))
    publish=models.BooleanField(_("publish"))
    created=models.DateTimeField(_("created"),auto_now_add=True)
    updated=models.DateTimeField(_("updated"), auto_now=True)

    class Meta:
        verbose_name = _("Learn")
        verbose_name_plural = _("Learns")

    def __str__(self):
        return self.title
from django.db import models
from django.utils.translation import gettext_lazy as _
# Create your models here.

class Category(models.Model):
    title=models.CharField(_("title"), max_length=50)
    cover=models.ImageField(_("cover"), upload_to='category/')
    show_home=models.BooleanField(_("show_home"),default=False)
    cover_text=models.TextField(_("cover_text"),null=True,blank=True)
    created=models.DateTimeField(_("created"), auto_now_add=True)
    updated=models.DateTimeField(_("updated"), auto_now=True)
    

    class Meta:
        verbose_name = _("Category")
        verbose_name_plural = _("Categories")

    def __str__(self):
        return self.title

class Colors(models.Model):
    color=models.CharField(_("color"), max_length=30)

    class Meta:
        verbose_name = _("Color")
        verbose_name_plural = _("Colors")

    def __str__(self):
        return self.color


class Product(models.Model):
    pro_status=(
        ('e',_('exist')),
        ('f',_('finished')),
    )
    persian_title=models.CharField(max_length=50,verbose_name=_('persian_title'))
    english_title=models.CharField(max_length=50,verbose_name=_('english_title'))
    description=models.TextField(_("description"))
    category=models.ManyToManyField(Category, verbose_name=_("category"),related_name='product')
    color=models.ManyToManyField(Colors, verbose_name=_("رنگ"),blank=True,null=True)
    product_option=models.TextField(_("options"))
    orginal_price=models.BigIntegerField(_(" orginal_price rial"))
    discount_price=models.BigIntegerField(_(" discount_price rial"),null=True,blank=True)
    image1=models.ImageField(upload_to='image',verbose_name=_('image1'))
    image2=models.ImageField(upload_to='image',verbose_name=_('image2'),null=True,blank=True)
    image3=models.ImageField(upload_to='image',verbose_name=_('image3'),null=True,blank=True)
    image4=models.ImageField(upload_to='image',verbose_name=_('image4'),null=True,blank=True)
    image5=models.ImageField(upload_to='image',verbose_name=_('image5'),null=True,blank=True)
    image6=models.ImageField(upload_to='image',verbose_name=_('image6'),null=True,blank=True)
    status=models.CharField(max_length=1,choices=pro_status,default='e',verbose_name=_('status'))
    count=models.PositiveIntegerField(_("count"),default=0)
    trend=models.BooleanField(_("trend"),default=False)
    date_time_create=models.DateTimeField(auto_now_add=True,verbose_name=_('date_created'))
    date_time_edit=models.DateTimeField(auto_now=True,verbose_name=_('date_edited'))
    class Meta:
        verbose_name=_('product')
        verbose_name_plural = _("products")
    def __str__(self):
        return self.english_title


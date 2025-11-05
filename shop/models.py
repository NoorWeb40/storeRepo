from django.db import models
from django.conf import settings

class ShopSettings(models.Model):
    """تنظیمات فروشگاه - فقط یک رکورد"""
    shop_name = models.CharField(max_length=200, default="فروشگاه من")
    shop_address = models.TextField(default="آدرس فروشگاه")
    whatsapp_number = models.CharField(max_length=20, default="")
    phone_number = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    instagram = models.CharField(max_length=100, blank=True)
    telegram = models.CharField(max_length=100, blank=True)
    
    class Meta:
        verbose_name_plural = "تنظیمات فروشگاه"
    
    def save(self, *args, **kwargs):
        if not self.pk and ShopSettings.objects.exists():
            raise ValueError("تنها یک رکورد برای تنظیمات فروشگاه مجاز است")
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.shop_name

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=50, blank=True, help_text="مثلا: الکترونیک، پوشاک")

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    image = models.ImageField(upload_to='products/')
    price = models.DecimalField(max_digits=10, decimal_places=0)  # بدون اعشار برای افغانی
    short_description = models.CharField(max_length=150, blank=True)
    full_description = models.TextField()
    in_slider = models.BooleanField(default=False, help_text="نمایش در اسلایدر اصلی")
    order_in_slider = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name
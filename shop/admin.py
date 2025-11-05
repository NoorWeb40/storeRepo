from django.contrib import admin
from .models import Category, Product, ShopSettings

@admin.register(ShopSettings)
class ShopSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('اطلاعات فروشگاه', {
            'fields': ('shop_name', 'shop_address', 'whatsapp_number', 'phone_number', 'email')
        }),
        ('شبکه‌های اجتماعی', {
            'fields': ('instagram', 'telegram')
        }),
    )
    
    def has_add_permission(self, request):
        # جلوگیری از ایجاد رکورد دوم
        if ShopSettings.objects.exists():
            return False
        return True

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ('name', 'icon')
    search_fields = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'in_slider', 'order_in_slider', 'created_at')
    list_filter = ('category', 'in_slider')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('price', 'in_slider', 'order_in_slider')  # حالا order_in_slider در list_display وجود دارد
    list_per_page = 20
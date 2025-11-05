from django.views.generic import TemplateView
from django.db.models import Q
from .models import Product, Category, ShopSettings

class HomePageView(TemplateView):
    template_name = 'shop/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # تنظیمات فروشگاه
        shop_settings = ShopSettings.objects.first()
        if not shop_settings:
            # ایجاد خودکار اگر وجود نداشت
            shop_settings = ShopSettings.objects.create(
                shop_name="فروشگاه آنلاین من",
                shop_address="کابل، افغانستان",
                whatsapp_number=""
            )
        context['shop_settings'] = shop_settings
        
        # دسته‌بندی‌ها
        context['categories'] = Category.objects.all()
        
        # محصولات اسلایدر (با in_slider=True)
        context['slider_products'] = Product.objects.filter(in_slider=True).order_by('order_in_slider')
        
        # فیلتر و جستجو
        queryset = Product.objects.all()
        category_slug = self.request.GET.get('category')
        search_q = self.request.GET.get('search')
        
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        if search_q:
            queryset = queryset.filter(
                Q(name__icontains=search_q) | 
                Q(short_description__icontains=search_q) |
                Q(full_description__icontains=search_q)
            )
        
        context['products'] = queryset
        context['current_category'] = category_slug
        context['search_query'] = search_q
        
        return context
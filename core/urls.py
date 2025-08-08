from django.urls import path 
from .views import *

# تعریف مسیرهای URL برای اپلیکیشن core
urlpatterns = [
    path('', HomeView.as_view(), name='home'),  # صفحه اصلی
    path('products/', ProductListView.as_view(), name='product_list'),  # لیست محصولات
    path('product/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),  # جزئیات محصول
    path('add-product/', AddProductView.as_view(), name='add_product'),  # اضافه کردن محصول
    path('category/<int:category_id>/', CategoryProductsView.as_view(), name='category_products'),  # محصولات یک دسته‌بندی
    path('blog/', BlogPostListView.as_view(), name='blog_list'),  # لیست پست‌های وبلاگ
    path('currency-converter/', CurrencyConverterView.as_view(), name='currency_converter'),  # تبدیل ارز
]
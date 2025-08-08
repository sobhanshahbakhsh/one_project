from django.db import models
from django.contrib.auth import get_user_model
import jdatetime  # کتابخانه تاریخ شمسی

# گرفتن مدل کاربر سفارشی که در settings تعریف شده
User = get_user_model()

class Category(models.Model):
    """
    مدل دسته‌بندی محصولات
    این مدل برای دسته‌بندی کردن محصولات استفاده می‌شه
    """
    # نام دسته‌بندی - حداکثر 100 کاراکتر
    name = models.CharField(max_length=100)
    # توضیحات دسته‌بندی - اختیاری و می‌تونه خالی باشه
    description = models.TextField(blank=True)
    # تاریخ ایجاد - به صورت خودکار تاریخ فعلی رو ذخیره می‌کنه
    created_at = models.DateTimeField(auto_now_add=True)
    
    def get_jalali_created_at(self):
        """دریافت تاریخ ایجاد دسته‌بندی به شمسی"""
        if self.created_at:
            return jdatetime.datetime.fromgregorian(datetime=self.created_at).strftime('%Y/%m/%d')
        return None
    
    def __str__(self):
        """نمایش نام دسته‌بندی در پنل ادمین"""
        return self.name

class Product(models.Model):
    """
    مدل محصول
    این مدل برای ذخیره اطلاعات محصولات استفاده می‌شه
    """
    # نام محصول - حداکثر 200 کاراکتر
    name = models.CharField(max_length=200)
    # توضیحات محصول
    description = models.TextField()
    # قیمت محصول - عدد صحیح
    price = models.IntegerField()
    # موجودی محصول - پیش‌فرض صفر
    stock = models.IntegerField(default=0)
    # رابطه با دسته‌بندی - هر محصول یک دسته‌بندی داره
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    # تصویر محصول - اختیاری و در پوشه products ذخیره می‌شه
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    # تاریخ ایجاد محصول
    created_at = models.DateTimeField(auto_now_add=True)
    #تاریخ شمسی
    def get_jalali_created_at(self):
        """دریافت تاریخ ایجاد محصول به شمسی"""
        if self.created_at:
            return jdatetime.datetime.fromgregorian(datetime=self.created_at).strftime('%Y/%m/%d')
        return None
    
    def __str__(self):
        """نمایش نام محصول در پنل ادمین"""
        return self.name

class BlogPost(models.Model):
    """
    مدل پست وبلاگ
    این مدل برای ذخیره پست‌های وبلاگ استفاده می‌شه
    """
    # عنوان پست
    title = models.CharField(max_length=200)
    # محتوای پست
    content = models.TextField()
    # تاریخ ایجاد پست
    created_at = models.DateTimeField(auto_now_add=True)
    
    #تاریخ شمسی
    def get_jalali_created_at(self):
        """دریافت تاریخ ایجاد پست به شمسی"""
        if self.created_at:
            return jdatetime.datetime.fromgregorian(datetime=self.created_at).strftime('%Y/%m/%d %H:%M')
        return None
    
    def __str__(self):
        """نمایش عنوان پست در پنل ادمین"""
        return self.title

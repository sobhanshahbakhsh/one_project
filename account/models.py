from django.db import models
from django.contrib.auth.models import AbstractUser
import jdatetime  # کتابخانه تاریخ شمسی

class CustomUser(AbstractUser):
    """
    مدل کاربر سفارشی
    این مدل از مدل کاربر پیش‌فرض جنگو ارث‌بری می‌کنه و فیلدهای اضافی داره
    """
    # شماره تلفن کاربر - اختیاری
    phone = models.CharField(max_length=11, blank=True, null=True)
    # ایمیل کاربر - اختیاری
    email = models.EmailField(blank=True, null=True)
    
    #دریافت تاریخ شمسی
    def get_jalali_date_joined(self):
        """دریافت تاریخ عضویت به شمسی"""
        if self.date_joined:
            return jdatetime.datetime.fromgregorian(datetime=self.date_joined).strftime('%Y/%m/%d')
        return None
    
    def __str__(self):
        """نمایش نام کاربری در پنل ادمین"""
        return self.username

class OTPCode(models.Model):
    """
    مدل کد یکبار مصرف
    این مدل برای ذخیره کدهای تایید تلفن استفاده می‌شه
    """
    # شماره تلفن که کد برایش ارسال شده
    phone = models.CharField(max_length=11)
    # کد 6 رقمی تایید
    code = models.CharField(max_length=6)
    # تاریخ ایجاد کد
    created_at = models.DateTimeField(auto_now_add=True)
    # آیا کد استفاده شده یا نه
    is_used = models.BooleanField(default=False)
    
    #تاریخ شمسی
    def get_jalali_created_at(self):
        """دریافت تاریخ ایجاد کد به شمسی"""
        if self.created_at:
            return jdatetime.datetime.fromgregorian(datetime=self.created_at).strftime('%Y/%m/%d %H:%M')
        return None
    
    def __str__(self):
        """نمایش شماره تلفن و کد در پنل ادمین"""
        return f"{self.phone} - {self.code}"
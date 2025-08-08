from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import *

# ثبت مدل کاربر سفارشی در پنل ادمین
# UserAdmin کلاس پیش‌فرض جنگو برای مدیریت کاربران است
admin.site.register(CustomUser, UserAdmin)

# ثبت مدل کد OTP در پنل ادمین
admin.site.register(OTPCode)









from django.urls import path 
from .views import *

# تعریف مسیرهای URL برای اپلیکیشن account (احراز هویت)
urlpatterns = [
    path('register/', Register.as_view(), name='register'),  # ثبت نام
    path('login/', Login.as_view(), name='login'),  # ورود
    path('phone-login/', PhoneLogin.as_view(), name='phone_login'),  # ورود با تلفن
    path('verify-otp/<str:phone>/', VerifyOTP.as_view(), name='verify_otp'),  # تایید کد OTP
    path('logout/', Logout.as_view(), name='logout'),  # خروج
    path('profile/', Profile.as_view(), name='profile'),  # پروفایل
]
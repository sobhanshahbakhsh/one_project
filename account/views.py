from django.shortcuts import render, redirect
from django.views.generic import View
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import CustomUser, OTPCode
import random

class Register(View):
    """
    ویو ثبت نام
    این ویو فرم ثبت نام رو نمایش می‌ده و اطلاعات کاربر جدید رو ذخیره می‌کنه
    """
    template_name = 'account/register.html'
    
    def get(self, request):
        """نمایش فرم ثبت نام"""
        return render(request, self.template_name)
    
    def post(self, request):
        """پردازش فرم ثبت نام"""
        # گرفتن اطلاعات از فرم
        first_name = request.POST.get('first_name')  # نام
        last_name = request.POST.get('last_name')  # نام خانوادگی
        email = request.POST.get('email')  # ایمیل
        username = request.POST.get('username')  # نام کاربری
        password1 = request.POST.get('password1')  # رمز عبور
        password2 = request.POST.get('password2')  # تکرار رمز عبور
        phone = request.POST.get('phone', '0')  # شماره تلفن
        
        # بررسی فیلدهای اجباری
        if not first_name or not last_name or not email or not username or not password1 or not password2:
            messages.error(request, 'لطفاً تمام فیلدها را پر کنید')
            return render(request, self.template_name)
        
        # بررسی تطابق رمزهای عبور
        if password1 != password2:
            messages.error(request, 'رمزهای عبور مطابقت ندارند')
            return render(request, self.template_name)
        
        # بررسی طول رمز عبور
        if len(password1) < 8:
            messages.error(request, 'رمز عبور باید حداقل 8 کاراکتر باشد')
            return render(request, self.template_name)
        
        # بررسی تکراری نبودن ایمیل
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, 'این ایمیل قبلاً ثبت شده است')
            return render(request, self.template_name)
        
        # بررسی تکراری نبودن نام کاربری
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, 'این نام کاربری قبلاً استفاده شده است')
            return render(request, self.template_name)
        
        # ایجاد کاربر جدید
        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            password=password1,
            first_name=first_name,
            last_name=last_name,
            phone=phone
        )
        
        # ورود خودکار کاربر
        login(request, user)
        messages.success(request, 'ثبت نام با موفقیت انجام شد')
        return redirect('home')


class Login(View):
    """
    ویو ورود
    این ویو فرم ورود رو نمایش می‌ده و کاربر رو احراز هویت می‌کنه
    """
    template_name = 'account/login.html'
    
    def get(self, request):
        """نمایش فرم ورود"""
        return render(request, self.template_name)
    
    def post(self, request):
        """پردازش فرم ورود"""
        # گرفتن اطلاعات از فرم
        username = request.POST.get('username')  # نام کاربری
        password = request.POST.get('password')  # رمز عبور
        remember = request.POST.get('remember')  # مرا به خاطر بسپار
        
        # بررسی فیلدهای اجباری
        if not username or not password:
            messages.error(request, 'لطفاً نام کاربری و رمز عبور را وارد کنید')
            return render(request, self.template_name)
        
        # احراز هویت کاربر
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # ورود کاربر
            login(request, user)
            
            # تنظیم مدت زمان نشست
            if not remember:
                request.session.set_expiry(0)  # نشست تا بستن مرورگر
            
            messages.success(request, f'خوش آمدید {user.get_full_name()}')
            return redirect('home')
        else:
            messages.error(request, 'نام کاربری یا رمز عبور اشتباه است')
            return render(request, self.template_name)


class PhoneLogin(View):
    """
    ویو ورود با تلفن
    این ویو فرم ورود با شماره تلفن رو نمایش می‌ده و کد OTP ارسال می‌کنه
    """
    template_name = 'account/phone_login.html'
    
    def get(self, request):
        """نمایش فرم ورود با تلفن"""
        return render(request, self.template_name)
    
    def post(self, request):
        """پردازش فرم و ارسال کد OTP"""
        phone = request.POST.get('phone')  # شماره تلفن
        
        # بررسی شماره تلفن
        if not phone or len(phone) != 11:
            messages.error(request, 'لطفاً شماره تلفن معتبر وارد کنید')
            return render(request, self.template_name)
        
        # غیرفعال کردن کدهای قبلی این شماره
        OTPCode.objects.filter(phone=phone).update(is_used=True)
        
        # تولید کد 6 رقمی تصادفی
        code = ''.join(random.choices('0123456789', k=6))
        
        # ذخیره کد در دیتابیس
        otp = OTPCode.objects.create(phone=phone, code=code)
        
        messages.success(request, f'کد تایید {otp.code} برای شماره {phone} ارسال شد')
        return redirect('verify_otp', phone=phone)


class VerifyOTP(View):
    """
    ویو تایید کد OTP
    این ویو کد ارسال شده رو بررسی می‌کنه و کاربر رو وارد می‌کنه
    """
    template_name = 'account/verify_otp.html'
    
    def get(self, request, phone):
        """نمایش فرم تایید کد"""
        return render(request, self.template_name, {'phone': phone})
    
    def post(self, request, phone):
        """پردازش تایید کد"""
        code = request.POST.get('code')  # کد وارد شده
        
        # بررسی کد
        if not code or len(code) != 6:
            messages.error(request, 'لطفاً کد 6 رقمی را وارد کنید')
            return render(request, self.template_name, {'phone': phone})
        
        # پیدا کردن کد در دیتابیس
        otp = OTPCode.objects.filter(phone=phone, code=code, is_used=False).first()
        
        if not otp:
            messages.error(request, 'کد تایید اشتباه است')
            return render(request, self.template_name, {'phone': phone})
        
        # علامت‌گذاری کد به عنوان استفاده شده
        otp.is_used = True
        otp.save()
        
        # پیدا کردن یا ایجاد کاربر
        user = CustomUser.objects.filter(phone=phone).first()
        
        if not user:
            # ایجاد کاربر جدید اگر وجود نداشته باشه
            user = CustomUser.objects.create(
                username=phone,
                email=f'{phone}@example.com',
                phone=phone
            )
            user.set_password('123456')  # رمز پیش‌فرض
            user.save()
        
        # ورود کاربر
        login(request, user)
        messages.success(request, f'خوش آمدید {user.get_full_name() or user.username}')
        return redirect('home')


class Logout(View):
    """
    ویو خروج
    این ویو کاربر رو از سیستم خارج می‌کنه
    """
    def get(self, request):
        """خروج کاربر"""
        logout(request)
        messages.success(request, 'با موفقیت خارج شدید')
        return redirect('home')


class Profile(View):
    """
    ویو پروفایل
    این ویو اطلاعات پروفایل کاربر رو نمایش می‌ده
    """
    template_name = 'account/profile.html'
    
    def get(self, request):
        """نمایش پروفایل"""
        # بررسی لاگین بودن کاربر
        if not request.user.is_authenticated:
            return redirect('login')
        return render(request, self.template_name)





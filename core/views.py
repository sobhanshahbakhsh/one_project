from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import View, ListView, DetailView
from django.contrib import messages
from .models import Product, Category, BlogPost

class HomeView(View):
    """
    ویو صفحه اصلی
    این ویو صفحه اصلی سایت رو نمایش می‌ده و فرم اضافه کردن محصول رو پردازش می‌کنه
    """
    template_name = 'core/home.html'
    
    def get(self, request):
        """
        متد GET - نمایش صفحه اصلی
        این متد وقتی کاربر صفحه اصلی رو باز می‌کنه اجرا می‌شه
        """
        # گرفتن 8 محصول اول از دیتابیس
        products = Product.objects.all()[:8]
        # گرفتن 6 دسته‌بندی اول
        categories = Category.objects.all()[:6]
        
        # ارسال اطلاعات به تمپلیت
        context = {
            'user': request.user,  # کاربر فعلی
            'products': products,  # محصولات
            'categories': categories,  # دسته‌بندی‌ها
        }
        return render(request, self.template_name, context)
    
    def post(self, request):
        """
        متد POST - پردازش فرم اضافه کردن محصول
        این متد وقتی کاربر فرم رو ارسال می‌کنه اجرا می‌شه
        """
        # بررسی اینکه کاربر لاگین کرده باشه
        if not request.user.is_authenticated:
            return redirect('login')
        
        # گرفتن اطلاعات از فرم
        name = request.POST.get('name')  # نام محصول
        description = request.POST.get('description')  # توضیحات
        price = request.POST.get('price')  # قیمت
        category_id = request.POST.get('category')  # آیدی دسته‌بندی
        new_category_name = request.POST.get('new_category')  # نام دسته‌بندی جدید
        
        # بررسی فیلدهای اجباری
        if not name or not description or not price:
            messages.error(request, 'لطفاً فیلدهای اجباری را پر کنید')
            return self.get(request)
        
        # پردازش دسته‌بندی
        if new_category_name:
            # اگر دسته‌بندی جدید وارد شده، آن را ایجاد کن
            category, created = Category.objects.get_or_create(name=new_category_name)
            if created:
                messages.success(request, f'دسته‌بندی "{new_category_name}" ایجاد شد')
        elif category_id:
            # اگر دسته‌بندی موجود انتخاب شده
            category = get_object_or_404(Category, id=category_id)
        else:
            # اگر هیچ دسته‌بندی انتخاب نشده
            messages.error(request, 'لطفاً یک دسته‌بندی انتخاب کنید یا دسته‌بندی جدید ایجاد کنید')
            return self.get(request)
        
        # ایجاد محصول جدید
        product = Product.objects.create(
            name=name,
            description=description,
            price=price,
            stock=0,
            category=category
        )
        
        # پردازش تصویر اگر آپلود شده باشه
        if 'image' in request.FILES:
            product.image = request.FILES['image']
            product.save()
        
        messages.success(request, 'محصول با موفقیت اضافه شد')
        return redirect('home')


class ProductListView(ListView):
    """
    ویو لیست محصولات
    این ویو همه محصولات رو نمایش می‌ده و امکان جستجو و فیلتر داره
    """
    model = Product  # مدل مورد استفاده
    template_name = 'core/product_list.html'  # نام تمپلیت
    context_object_name = 'products'  # نام متغیر در تمپلیت
    paginate_by = 12  # تعداد محصولات در هر صفحه
    
    def get_queryset(self):
        """
        متد برای فیلتر کردن محصولات
        این متد محصولات رو بر اساس جستجو و دسته‌بندی فیلتر می‌کنه
        """
        queryset = Product.objects.all()
        
        # فیلتر بر اساس دسته‌بندی
        category_id = self.request.GET.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)
        
        # فیلتر بر اساس جستجو
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(name__icontains=search)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        """
        متد برای اضافه کردن اطلاعات اضافی به تمپلیت
        """
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()  # همه دسته‌بندی‌ها
        return context
    
    def post(self, request):
        """
        متد POST - پردازش فرم اضافه کردن محصول در صفحه لیست
        """
        if not request.user.is_authenticated:
            return redirect('login')
        
        # گرفتن اطلاعات از فرم
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        category_id = request.POST.get('category')
        new_category_name = request.POST.get('new_category')
        
        # بررسی فیلدهای اجباری
        if not name or not description or not price:
            messages.error(request, 'لطفاً فیلدهای اجباری را پر کنید')
            return self.get(request)
        
        # پردازش دسته‌بندی
        if new_category_name:
            category, created = Category.objects.get_or_create(name=new_category_name)
            if created:
                messages.success(request, f'دسته‌بندی "{new_category_name}" ایجاد شد')
        elif category_id:
            category = get_object_or_404(Category, id=category_id)
        else:
            messages.error(request, 'لطفاً یک دسته‌بندی انتخاب کنید یا دسته‌بندی جدید ایجاد کنید')
            return self.get(request)
        
        # ایجاد محصول
        product = Product.objects.create(
            name=name,
            description=description,
            price=price,
            stock=0,
            category=category
        )
        
        # پردازش تصویر
        if 'image' in request.FILES:
            product.image = request.FILES['image']
            product.save()
        
        messages.success(request, 'محصول با موفقیت اضافه شد')
        return redirect('product_list')


class ProductDetailView(DetailView):
    """
    ویو جزئیات محصول
    این ویو اطلاعات کامل یک محصول رو نمایش می‌ده
    """
    model = Product  # مدل محصول
    template_name = 'core/product_detail.html'  # نام تمپلیت
    context_object_name = 'product'  # نام متغیر در تمپلیت


class AddProductView(View):
    """
    ویو اضافه کردن محصول (صفحه جداگانه)
    این ویو یک صفحه جداگانه برای اضافه کردن محصول ارائه می‌ده
    """
    template_name = 'core/add_product.html'
    
    def get(self, request):
        """نمایش فرم اضافه کردن محصول"""
        if not request.user.is_authenticated:
            return redirect('login')
        
        categories = Category.objects.all()
        return render(request, self.template_name, {'categories': categories})
    
    def post(self, request):
        """پردازش فرم اضافه کردن محصول"""
        if not request.user.is_authenticated:
            return redirect('login')
        
        # گرفتن اطلاعات از فرم
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        stock = request.POST.get('stock')
        category_id = request.POST.get('category')
        
        # بررسی فیلدهای اجباری
        if not name or not description or not price or not category_id:
            messages.error(request, 'لطفاً فیلدهای اجباری را پر کنید')
            return render(request, self.template_name, {'categories': Category.objects.all()})
        
        # پیدا کردن دسته‌بندی
        category = get_object_or_404(Category, id=category_id)
        
        # ایجاد محصول
        product = Product.objects.create(
            name=name,
            description=description,
            price=price,
            stock=stock or 0,
            category=category
        )
        
        # پردازش تصویر
        if 'image' in request.FILES:
            product.image = request.FILES['image']
            product.save()
        
        messages.success(request, 'محصول با موفقیت اضافه شد')
        return redirect('home')


class CategoryProductsView(View):
    """
    ویو محصولات یک دسته‌بندی خاص
    این ویو محصولات یک دسته‌بندی خاص رو نمایش می‌ده
    """
    template_name = 'core/category_products.html'
    
    def get(self, request, category_id):
        """نمایش محصولات یک دسته‌بندی"""
        # پیدا کردن دسته‌بندی
        category = get_object_or_404(Category, id=category_id)
        # فیلتر کردن محصولات بر اساس دسته‌بندی
        products = Product.objects.filter(category=category)
        
        context = {
            'category': category,
            'products': products,
        }
        return render(request, self.template_name, context)


class BlogPostListView(View):
    """
    ویو لیست پست‌های وبلاگ
    این ویو همه پست‌های وبلاگ رو نمایش می‌ده
    """
    template_name = 'core/blog_list.html'
    
    def get(self, request):
        """نمایش لیست پست‌ها"""
        # گرفتن همه پست‌ها و مرتب کردن بر اساس تاریخ (جدیدترین اول)
        posts = BlogPost.objects.all().order_by('-created_at')
        return render(request, self.template_name, {'posts': posts})


class CurrencyConverterView(View):
    """
    ویو تبدیل ارز
    این ویو قیمت درهم رو به تومان تبدیل می‌کنه
    """
    template_name = 'core/currency_converter.html'
    
    def get(self, request):
        """نمایش فرم تبدیل ارز"""
        return render(request, self.template_name)
    
    def post(self, request):
        """پردازش تبدیل ارز"""
        # گرفتن قیمت درهم از فرم
        price_dh = request.POST.get('price_dh')
        
        if price_dh:
            # تبدیل درهم به تومان (نرخ ثابت 15000)
            price_dh = int(price_dh)
            price_toman = price_dh * 15000
            return render(request, self.template_name, {
                'price_dh': price_dh,
                'price_toman': price_toman
            })
        
        return render(request, self.template_name)
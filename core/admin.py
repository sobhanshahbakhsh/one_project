from django.contrib import admin
from .models import *

# ثبت مدل‌ها در پنل ادمین جنگو
# این کار باعث می‌شه که بتونیم مدل‌ها رو از طریق پنل ادمین مدیریت کنیم
admin.site.register(Category)  # ثبت مدل دسته‌بندی
admin.site.register(Product)   # ثبت مدل محصول
admin.site.register(BlogPost)  # ثبت مدل پست وبلاگ

from django.contrib import admin
from .models import Category, Book, Thread, Comment


admin.site.register(Category)
admin.site.register(Book)
admin.site.register(Thread)
admin.site.register(Comment)

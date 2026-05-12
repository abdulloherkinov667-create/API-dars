from django.contrib import admin
from .models import Category, Book

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'porent')
    search_fields = ('name',)
    list_filter = ('porent',)
    
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'category', 'price', 'published_date')
    search_fields = ('title', 'author')
    list_filter = ('category', 'published_date')
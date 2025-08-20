from django.contrib import admin
from .models import Category, Ad
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ('name',)
@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ('title','price','category','created_at')
    list_filter = ('category',)
    search_fields = ('title','description')

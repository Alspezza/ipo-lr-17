from django.contrib import admin
from .models import Category, Maker, Product

admin.site.register(Category)
admin.site.register(Maker)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'maker', 'price', 'amount')
    list_filter = ('category', 'maker')
    search_fields = ('name',)


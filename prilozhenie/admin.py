from django.contrib import admin
from .models import Category, Maker, Product, Bucket, BucketElem

admin.site.register(Category)
admin.site.register(Maker)
admin.site.register(Product)
admin.site.register(Bucket)
admin.site.register(BucketElem)


#@admin.register(Product)
#class ProductAdmin(admin.ModelAdmin):
    #list_display = ('name', 'category', 'maker', 'price', 'amount')
    #list_filter = ('category', 'maker')
    #search_fields = ('name',)


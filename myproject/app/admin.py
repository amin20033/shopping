from django.contrib import admin
from app.models import Customer,Product,OrderPlaced,Cart
# Register your models here.
class CustomerAdmin(admin.ModelAdmin):
    list_display=["id","user","name","location","city","zipcode","state"]
admin.site.register(Customer,CustomerAdmin)
class ProductAdmin(admin.ModelAdmin):
    list_display=["id","title","selling_price","discounted_price","description","brand","category","product_image"]
admin.site.register(Product,ProductAdmin)
class orderAdmin(admin.ModelAdmin):
    list_display=["id","user","customer","product","quantity","ordered_date","status"]
admin.site.register(OrderPlaced,orderAdmin)
class CartAdmin(admin.ModelAdmin):
    list_display=["id","user","product_title","quantity"]
    def product_title(self, obj):
        return obj.product.title

    
admin.site.register(Cart,CartAdmin)
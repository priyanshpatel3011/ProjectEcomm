from django.contrib import admin

from food.models import Category

from food.models import Product

from food.models import Cart

from food.models import Checkout

from food.models import Order

from food.models import Contact





# Register your models here.

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Cart)
admin.site.register(Checkout)
admin.site.register(Order)
admin.site.register(Contact)



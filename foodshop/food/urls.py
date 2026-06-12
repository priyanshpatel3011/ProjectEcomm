from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('signout/', views.signout, name='signout'),

    path('shop/', views.shop, name='shop'),
    path('read/', views.read, name='read'),
    path('show/<int:id>/', views.show, name='show'),
    path('buy/<int:id>/', views.buy, name='buy'),

    path('cart/<int:id>/', views.cart, name='cart'),
    path('show_cart/', views.show_cart, name='show_cart'),
    path('remove/<int:id>/', views.remove, name='remove'),
    path('quantity/<int:id>/', views.quantity, name='quantity'),

    path('checkout/', views.checkout, name='checkout'),
    path('order/', views.order, name='order'),
    path('search/', views.search, name='search'),
    path('fruit/', views.fruit, name='fruit'),
    path('service/', views.service, name='service'),

    path('contact/', views.contact, name='contact'),
]

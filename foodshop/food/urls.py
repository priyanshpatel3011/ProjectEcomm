from django.urls import path

from . import views

urlpatterns = [
    path('',views.home),
    path('signup/',views.signup),
    path('login/',views.login),
    path('signout/',views.signout),

    path('shop/',views.shop),
    path('read/',views.read),
    path('show/<int:id>/',views.show),
    path('buy/<int:id>/',views.buy),


    path('cart/<int:id>/', views.cart),
    path('show_cart/', views.show_cart),
    path('remove/<int:id>/', views.remove),
    path('quantity/<int:id>/', views.quantity),

    path('tst/', views.tst),



    path('checkout/', views.checkout),
    path('order/', views.order),
    path('search/',views.search),
    path('fruit/',views.fruit),
    path('service/',views.service),

    path('contact/',views.contact),
]


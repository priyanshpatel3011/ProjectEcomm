from django.urls import path

from . import views


urlpatterns = [
    path('a_login/',views.a_login),
    path('a_signout/',views.a_signout),
    path('index_s/',views.index_s),

    path('chart/',views.chart),
    path('sparkline/',views.sparkline),

    path('categories/',views.categories),
    path('Add_c/',views.Add_c),
    path('cat_delete/<int:id>/',views.cat_delete),
    path('cat_update/<int:id>/',views.cat_update),

    path('product/',views.product),
    path('Add_p/',views.Add_p),
    path('p_update/<int:id>/',views.p_update),
    path('p_delete/<int:id>/',views.p_delete),

    path('cart_s/',views.cart_s),

    path('tables/',views.tables),
    path('datatables/',views.datatables),
    path('profile/',views.profile),

]
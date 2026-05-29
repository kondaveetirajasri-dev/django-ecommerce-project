from django.urls import path

from .views import *

urlpatterns = [

    path('', add_product),

    path('view_products/', view_products),

    path('add_to_cart/<int:id>/',
         add_to_cart,
         name='add_to_cart'),

    path('view_cart/',
         view_cart,
         name='view_cart'),

    path('update_cart/<int:id>/',
         update_cart,
         name='update_cart'),

    path('delete_cart/<int:id>/',
         delete_cart,
         name='delete_cart'),

    path('update_product/<int:id>/',
         update_product,
         name='update_product'),

    path('delete_product/<int:id>/',
         delete_product,
         name='delete_product'),

]
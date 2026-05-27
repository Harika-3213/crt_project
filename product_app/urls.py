from django.urls import path
from .views import *

urlpatterns = [
    path('', add_product, name='add_product'),
    path('view/', view_all_products, name='view_all_products'),
    path('delete/<int:id>/', delete_product, name='delete_product'),
    path('update/<int:id>/', update_product, name='update_product'),
    path('cart/<int:id>/', add_to_cart, name='add_to_cart'),
    path('cart/', view_cart, name='view_cart'),
]
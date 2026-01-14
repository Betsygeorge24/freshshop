from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.view_products, name='view_products'),
    path('add/<int:product_id>/', views.add_to_cart, name='add'),
    path('cart/', views.view_cart, name='view_cart'),
    path('register/', views.register, name='register'),
    path('checkout/', views.checkout, name='checkout'),


]

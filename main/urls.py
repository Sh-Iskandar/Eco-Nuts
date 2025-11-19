from django.urls import path
from .import views

urlpatterns = [
    path('', views.index, name='home'),
    path('registration', views.registration, name='registration'),
    path('SignIn', views.SignIn, name='SignIn'),
    path('basket', views.basket, name='basket'),
    path('product/<slug:product_slug>/', views.product, name='product'),
    path('<int:page>/', views.index, name='home_paginated'),  # Добавлен путь для пагинации
]

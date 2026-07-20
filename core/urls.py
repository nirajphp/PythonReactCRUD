from django.urls import path
from . import views

urlpatterns = [
    path('', views.api_root, name='api_root'), 
    path('api/products/', views.get_products, name='get_products'),
]

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CustomerViewSet, ProductViewSet, QuotationViewSet, QuotationDetailViewSet

router = DefaultRouter()
router.register(r'customers', CustomerViewSet, basename='customer')
router.register(r'products', ProductViewSet, basename='product')
router.register(r'quotations', QuotationViewSet, basename='quotation')
router.register(r'quotation-details', QuotationDetailViewSet, basename='quotation-detail')

urlpatterns = [
    path('', include(router.urls)),
]

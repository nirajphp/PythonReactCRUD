from rest_framework import viewsets
from .models import CustomerTable, ProductTable, QuotationTable, QuotationDetailTable
from .serializers import CustomerSerializer, ProductSerializer, QuotationSerializer, QuotationDetailSerializer

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = CustomerTable.objects.all().order_by('-id')
    serializer_class = CustomerSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = ProductTable.objects.all().order_by('-id')
    serializer_class = ProductSerializer

class QuotationViewSet(viewsets.ModelViewSet):
    queryset = QuotationTable.objects.all().order_by('-id')
    serializer_class = QuotationSerializer

class QuotationDetailViewSet(viewsets.ModelViewSet):
    queryset = QuotationDetailTable.objects.all().order_by('-id')
    serializer_class = QuotationDetailSerializer

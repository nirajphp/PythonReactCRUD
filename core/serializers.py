from rest_framework import serializers
from .models import ProductTable, CustomerTable, QuotationTable, QuotationDetailTable

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerTable
        fields = '__all__'
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductTable
        fields = '__all__'        

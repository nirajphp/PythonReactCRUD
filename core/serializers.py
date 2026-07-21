from rest_framework import serializers
from .models import CustomerTable, ProductTable, QuotationTable, QuotationDetailTable

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerTable
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductTable
        fields = '__all__'

class QuotationDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuotationDetailTable
        fields = '__all__'

class QuotationSerializer(serializers.ModelSerializer):
    # This nesting allows you to see individual items inside a quotation JSON payload
    details = QuotationDetailSerializer(many=True, read_only=True, source='quotationdetailtable_set')

    class Meta:
        model = QuotationTable
        fields = '__all__'

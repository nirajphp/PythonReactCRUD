from django.db import models  # <-- KEEP THIS IMPORT AT THE TOP

# Paste your custom quotation tables right below it:

class CustomerTable(models.Model):
    customer_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'customers_table'


class ProductTable(models.Model):
    product_name = models.CharField(max_length=255)
    sku = models.CharField(max_length=50, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'products_table'


class QuotationTable(models.Model):
    customer = models.ForeignKey(CustomerTable, on_delete=models.CASCADE, db_column='customer_id')
    quotation_number = models.CharField(max_length=100, unique=True)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'quotations_table'


class QuotationDetailTable(models.Model):
    quotation = models.ForeignKey(QuotationTable, on_delete=models.CASCADE, db_column='quotation_id')
    product = models.ForeignKey(ProductTable, on_delete=models.CASCADE, db_column='product_id')
    quantity = models.IntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        db_table = 'quotation_details_table'

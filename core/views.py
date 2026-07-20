from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import ProductTable
from .serializers import ProductSerializer

@api_view(['GET'])
def get_products(request):
    # Equivalent to CodeIgniter's: $this->db->get('products_table')->result();
    products = ProductTable.objects.all()
    
    # Pass the data into our serializer transformer
    serializer = ProductSerializer(products, many=True)
    
    # Return the clean JSON structure
    return Response(serializer.data)

@api_view(['GET'])    
def api_root(request):
    return Response({"message": "Welcome to the Quotation System API!"})


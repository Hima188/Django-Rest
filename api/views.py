from django.http import JsonResponse
from api.serializers import ProductSerializer , OrderSerializer , ProductInfoSerializer
from api.models import Product , Order
from django.db.models import Max
from rest_framework.response import Response
from rest_framework.decorators import api_view



@api_view(['GET'])
def product_list(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products,many=True)
    return Response(data = serializer.data)

@api_view(['GET'])
def product_detail(request,pk):
    product = Product.objects.get(pk=pk)
    serializer = ProductSerializer(product)
    return Response(serializer.data)



@api_view(['GET'])
def orderlist(request):
    orders = Order.objects.all()
    serializer = OrderSerializer(orders , many=True)
    return Response(serializer.data)



@api_view(['GET'])
def product_info(request):
    products = Product.objects.all()
    serializer = ProductInfoSerializer({
        'products':products,
        'count': len(products),
        'max_price':products.aggregate(max_price = Max('price'))['max_price']
    })
    
    

    
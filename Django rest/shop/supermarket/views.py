from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Product


@api_view(['POST'])
def create_product(request):
    data = request.data
    name = data['name']
    price = data['price']
    new_product = Product.objects.create(name=name , price=price)
    return Response({
        "massage" : "new product added successfully" ,
        "product" : {
            "name" : new_product.name , 
            "price" : new_product.price,
        }
    }, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def get_product(request, product_id):
    product = Product.objects.get(id=product_id)
    return Response({
        "name" : product.name ,
        "price" : product.price,
    }, status=status.HTTP_200_OK)

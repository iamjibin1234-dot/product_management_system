from django.shortcuts import render
 
# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from django.shortcuts import get_object_or_404
from authentication.permissions import IsAuthenticatedUser

from.models import Product

from.serializers import ProductSerializer

class ProductListCreateView(APIView):

    serializer_class=ProductSerializer
    permission_classes=(IsAuthenticatedUser,)

    def get(self,request,*args,**kwargs):

        product=Product.objects.all()

        serializer=self.serializer_class(product, many=True)

        return Response(serializer.data,status=status.HTTP_200_OK)

    def post(self,request,*args,**kwargs):

        serializer=self.serializer_class(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response({'msg':'Product Created Successfully'},status=status.HTTP_201_CREATED)

        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class ProductRetrieveUpdateDeleteView(APIView):

    serializer_class=ProductSerializer
    permission_classes=(IsAuthenticatedUser,)

    def get(self,request,*args,**kwargs):

        id=kwargs.get('id')

        product=get_object_or_404(Product,id=id)

        serializer=self.serializer_class(product)

        return Response(serializer.data,status=status.HTTP_200_OK)


    def put(self,request,*args,**kwargs):

        id=kwargs.get('id')

        product=get_object_or_404(Product,id=id)

        serializer=self.serializer_class(instance=product,data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response({'msg':'product updated Successfully'},status=status.HTTP_200_OK)

        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


    def patch(self,request,*args,**kwargs):

        id=kwargs.get('id')

        product=get_object_or_404(Product,id=id)

        serializer=self.serializer_class(instance=product,data=request.data,partial=True)

        if serializer.is_valid():

            serializer.save()

            return Response({'msg':'Product updated partially'},status=status.HTTP_200_OK)

        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


    def delete(self,request,*args,**kwargs):

        id=kwargs.get('id')

        product=get_object_or_404(Product,id=id)

        product.delete()

        return Response({'msg':'product deleted successfully'},status=status.HTTP_204_NO_CONTENT)



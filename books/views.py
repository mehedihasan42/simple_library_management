from rest_framework.generics import ListCreateAPIView
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status,viewsets,filters
from . import models
from . import serialization
from rest_framework.decorators import api_view
import django_filters.rest_framework

# Create your views here.
# @api_view(['GET','POST'])
# def author_list_create(request):
#     if request.method == 'GET':
#         authors = models.Author.objects.all()
#         serializer = serialization.AuthorSerializer(authors,many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#     elif request.method == 'POST':
#         serializer = serialization.AuthorSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_201_CREATED)
#         return Response(serializer.data,status=status.HTTP_404_NOT_FOUND)


class AuthorListCreateView(viewsets.ModelViewSet):
    queryset = models.Author.objects.all()
    serializer_class = serialization.AuthorSerializer
    filter_backends = [filters.SearchFilter,filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['id']


@api_view(['GET','POST'])
def book_list_create(request):
    if request.method == 'GET':
        books = models.Books.objects.all()
        serializer = serialization.BookSerializer(books,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = serialization.BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.data,status=status.HTTP_404_NOT_FOUND)


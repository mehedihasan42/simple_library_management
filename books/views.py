from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from . import models
from . import serialization
from rest_framework.decorators import api_view

# Create your views here.
@api_view(['GET','POST'])
def author_list_create(request):
    if request.method == 'GET':
        authors = models.Author.objects.all()
        serializer = serialization.AuthorSerializer(authors,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = serialization.AuthorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.data,status=status.HTTP_404_NOT_FOUND)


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

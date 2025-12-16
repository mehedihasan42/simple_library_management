from django.urls import path,include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()


urlpatterns = [
    path('author/', views.AuthorListCreateView.as_view(),name="author_list_create"),
    path('books/', views.book_list_create,name="book_list_create")
]

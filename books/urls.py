from django.urls import path,include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('author',views.AuthorListCreateView)


urlpatterns = [
    # path('author/', views.AuthorListCreateView.as_view(),name="author_list_create"),
    path('', include(router.urls)),
    path('books/', views.book_list_create,name="book_list_create")
]

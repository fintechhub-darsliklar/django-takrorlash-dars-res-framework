from django.urls import path
from . import views

urlpatterns = [
    path('books/list/<int:pk>/', views.BookRetrieveUpdateDestroyAPIView.as_view()),
    path('books/list/', views.BookListCreateApiView.as_view()),
]

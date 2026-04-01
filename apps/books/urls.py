from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name="home_page"),
    path('book/create/', views.book_create_page, name="book_create_page"),
    # path('books/list/', ),
]

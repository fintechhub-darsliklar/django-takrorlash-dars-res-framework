from rest_framework.views import APIView
from .models import Books, Author
from .seralizers import BookSeralizer, AuthorSeralizer
from rest_framework import status
from rest_framework.response import Response
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.viewsets import ModelViewSet
from time import sleep
from django.core.cache import cache






class MyPaginator(PageNumberPagination):
    page_size = 2
    page_size_query_param = 'limit'
    max_page_size = 100


class BookListCreateApiView(ListCreateAPIView):
    serializer_class = BookSeralizer
    queryset = Books.objects.all()
    pagination_class = MyPaginator
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['author']
    search_fields = ['title', 'about', 'author__name']
    ordering_fields = ['author']


class BookRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    serializer_class = BookSeralizer

    def get_queryset(self, *args, **kwargs):
        return Books.objects.filter(id=2)


class AuthorViewSet(ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSeralizer
    pagination_class = MyPaginator

    def get_queryset(self):
        value = cache.get('author_list')
        if value:
            return value
        data = super().get_queryset()
        cache.set('author_list', data, 900)
        sleep(10)
        return data

# swagger, redoc












class BookApiView(APIView):

    def get(self, request, pk=None):
        author_id = request.GET.get("author_id", None)
        book_name = request.GET.get("book_name", None)
        limit = int(request.GET.get("limit", 10))
        page = int(request.GET.get("page", 0))
        if pk:
            books = Books.objects.filter(id=pk)
        else:
            books = Books.objects.all()
        if author_id:
            books = books.filter(author__id=author_id)
        if book_name:
            books = books.filter(title__icontains=book_name)
        if limit and page:
            books = books[page:limit]
        
        books_ser = BookSeralizer(books, many=True)
        data = {
            "message": "ok",
            "books": books_ser.data
        }
        return Response(data, status=status.HTTP_200_OK)
    
    def post(self, reqeust):

        ser = BookSeralizer(data=reqeust.data)
        if ser.is_valid(raise_exception=True):
            ser.save()
        data = {
            "message": "book create successfully",
            "books": ser.data
        }
        return Response(data, status=status.HTTP_201_CREATED)


    def put(self, request, pk=None):
        book = Books.objects.get(id=pk)
        ser = BookSeralizer(book, data=request.data)
        if ser.is_valid(raise_exception=True):
            ser.save()
        data = {
            "message": "book updated successfully",
            "books": ser.data
        }
        return Response(data, status=status.HTTP_202_ACCEPTED)
    
    def patch(self, request, pk=None):
        book = Books.objects.get(id=pk)
        ser = BookSeralizer(book, data=request.data, partial=True)
        if ser.is_valid(raise_exception=True):
            ser.save()
        data = {
            "message": "book updated successfully",
            "books": ser.data
        }
        return Response(data, status=status.HTTP_202_ACCEPTED)
    

    def delete(self, request, pk=None):
        try:
            book = Books.objects.get(id=pk)
            book.delete()
            msg = 'book deleted successfully'
            status_code = status.HTTP_204_NO_CONTENT
        except Books.DoesNotExist:
            msg = "Book not found"
            status_code = status.HTTP_404_NOT_FOUND
        data = {
            "message": msg,
        }
        return Response(data, status=status_code)






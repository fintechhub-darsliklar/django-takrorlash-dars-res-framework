from django.shortcuts import render, redirect
from .models import Author, Books
from .forms import BookForm
# Create your views here.

def home_page (request):
    books_list = Books.objects.all()
    context = {
        "books": books_list
    }
    return render(request, 'index.html', context=context)


def book_create_page(request):
    error = None
    if request.method == "POST":
        book = BookForm(data=request.POST)
        if book.is_valid():
            book.save()
            return redirect("home_page")
        error = book.errors
    book_form = BookForm()
    context = {
        "forms": book_form,
        'error': error
    }
    return render(request, 'book-create.html', context=context)

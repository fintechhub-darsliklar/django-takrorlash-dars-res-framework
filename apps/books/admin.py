from django.contrib import admin
from .models import Books, Author
from .resources import BookResource, AuthorResource
from import_export.admin import ImportExportModelAdmin
# Register your models here.

@admin.register(Books)
class BooksAdmin(ImportExportModelAdmin):
    list_display = ["title", 'about', 'author']
    search_fields = ['title', 'about', 'author__name']
    list_filter = ['author']
    resource_classes = [BookResource]


admin.site.register(Author)
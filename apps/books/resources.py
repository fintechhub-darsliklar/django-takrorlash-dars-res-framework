from import_export.resources import ModelResource
from .models import Books, Author


class BookResource(ModelResource):

    class Meta:
        model = Books



class AuthorResource(ModelResource):

    class Meta:
        model = Author
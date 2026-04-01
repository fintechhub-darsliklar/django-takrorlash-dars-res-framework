from rest_framework.serializers import ModelSerializer
from .models import Books, Author

class BookSeralizer(ModelSerializer):

    class Meta:
        model = Books
        fields = "__all__"


class AuthorSeralizer(ModelSerializer):

    class Meta:
        model = Author
        fields = "__all__"
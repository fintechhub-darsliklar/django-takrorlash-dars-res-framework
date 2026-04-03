from modernrpc.server import RpcServer
from .models import Books, Author
from .seralizers import BookSeralizer, AuthorSeralizer
# Create the server instance
server = RpcServer()

@server.register_procedure
def kitoblar_list() -> list:
    books = Books.objects.all()
    data = BookSeralizer(books, many=True).data
    return data


@server.register_procedure
def yozuvchilar_list() -> list:
    authors = Author.objects.all()
    data = AuthorSeralizer(authors, many=True).data
    return data


@server.register_procedure
def test_uchun(ism: str) -> list:
    return ism.upper()
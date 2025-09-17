from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Book, Author
from .serializers import BookSerializer


class BookListAPIView(APIView):
    def get(self, request, *args, **kwargs):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        data = request.data
        name = data.get("name")
        author_id = data.get("author")
        author_obj = Author.objects.get(id=author_id)
        book = Book.objects.create(name=name, author=author_obj)
        serializer = BookSerializer(book)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
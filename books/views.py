from rest_framework import generics, filters, status
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer


# GET /api/books/  |  POST /api/books/
# Also supports ?search=python and ?genre=Fiction
class BookListCreate(generics.ListCreateAPIView):
    queryset = Book.objects.all().order_by('title')
    serializer_class = BookSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'author']

    def get_queryset(self):
        qs = super().get_queryset()
        genre = self.request.query_params.get('genre')
        return qs.filter(genre__iexact=genre) if genre else qs


# GET, PUT, PATCH, DELETE /api/books/1/
class BookDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


# GET /api/books/available/
class AvailableBooks(generics.ListAPIView):
    queryset = Book.objects.filter(available_copies__gt=0)
    serializer_class = BookSerializer


# POST /api/books/1/borrow/
class BorrowBook(generics.GenericAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def post(self, request, pk):
        book = self.get_object()
        if book.available_copies < 1:
            return Response({"error": "No copies available."}, status=status.HTTP_400_BAD_REQUEST)
        book.available_copies -= 1
        book.save()
        return Response(self.get_serializer(book).data)


# POST /api/books/1/return/
class ReturnBook(generics.GenericAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def post(self, request, pk):
        book = self.get_object()
        if book.available_copies >= book.total_copies:
            return Response({"error": "All copies are already returned."}, status=status.HTTP_400_BAD_REQUEST)
        book.available_copies += 1
        book.save()
        return Response(self.get_serializer(book).data)

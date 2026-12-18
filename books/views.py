from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Book, Borrow
from .serializers import BookSerializer, BorrowSerializer, BorrowReturnSerializer


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BorrowViewSet(viewsets.ModelViewSet):
    queryset = Borrow.objects.all().order_by('-borrowed_on')
    serializer_class = BorrowSerializer

    # POST /api/borrows/1/return/
    @action(detail=True, methods=['post'], url_path='return')
    def return_book(self, request, pk=None):
        borrow = self.get_object()
        serializer = BorrowReturnSerializer(borrow, data={})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(BorrowSerializer(borrow).data)
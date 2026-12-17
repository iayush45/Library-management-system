from rest_framework import viewsets ,mixins
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework import status
from .models import Book, Borrow
from .serializers import BookSerializer, BorrowSerializer


class BookViewSet(mixins.CreateModelMixin,
                   mixins.RetrieveModelMixin,
                   mixins.UpdateModelMixin,
                   mixins.DestroyModelMixin,
                   mixins.ListModelMixin,
                   viewsets.GenericViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BorrowViewSet(mixins.CreateModelMixin,
                   mixins.RetrieveModelMixin,
                   mixins.UpdateModelMixin,
                   mixins.DestroyModelMixin,
                   mixins.ListModelMixin,
                   viewsets.GenericViewSet):
    queryset = Borrow.objects.all().order_by('-borrowed_on')
    serializer_class = BorrowSerializer

    # runs on POST, after validation and before saving
    def perform_create(self, serializer):
        book = serializer.validated_data['book']
        if book.available_copies < 1:
            raise ValidationError("No copies available.")
        serializer.save()
        book.available_copies -= 1
        book.save()

    # POST /api/borrows/1/return/
    @action(detail=True, methods=['post'], url_path='return')
    def return_book(self, request, pk=None):
        borrow = self.get_object()
        if borrow.returned: 
            return Response({"error": "Already returned."}, status=status.HTTP_400_BAD_REQUEST)
        borrow.returned = True
        borrow.save()
        borrow.book.available_copies += 1
        borrow.book.save()
        return Response(self.get_serializer(borrow).data)
from rest_framework import mixins
from rest_framework.decorators import action
from rest_framework.response import Response

from base.views import BaseViewSet
from .models import Book, Borrow
from .serializers import BookSerializer, BorrowSerializer, BorrowReturnSerializer


class BookViewSet(mixins.CreateModelMixin,
                  mixins.RetrieveModelMixin,
                  mixins.UpdateModelMixin,
                  mixins.DestroyModelMixin,
                  mixins.ListModelMixin,
                  BaseViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BorrowViewSet(mixins.CreateModelMixin,
                    mixins.RetrieveModelMixin,
                    mixins.UpdateModelMixin,
                    mixins.DestroyModelMixin,
                    mixins.ListModelMixin,
                    BaseViewSet):
    queryset = Borrow.objects.all().order_by('-borrowed_on')
    serializer_class = BorrowSerializer

    @action(detail=True, methods=['post'], url_path='return')
    def return_book(self, request, pk=None):
        borrow = self.get_object()
        serializer = BorrowReturnSerializer(borrow, data={})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(BorrowSerializer(borrow).data)

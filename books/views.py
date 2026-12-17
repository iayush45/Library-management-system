from rest_framework import viewsets ,mixins
from .models import Book
from .serializers import BookSerializer


class BookViewSet(mixins.CreateModelMixin,
                   mixins.RetrieveModelMixin,
                   mixins.UpdateModelMixin,
                   mixins.DestroyModelMixin,
                   mixins.ListModelMixin,
                   viewsets.GenericViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

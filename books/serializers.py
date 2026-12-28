from django.db import transaction
from django.utils import timezone
from rest_framework import serializers

from base.serializer import BaseSerializer, BaseModelSerializer
from .models import Book, Borrow


class BookSerializer(BaseModelSerializer):
    class Meta:
        model = Book
        fields = [
            'id', 'title', 'author', 'isbn', 'genre',
            'published_year', 'total_copies', 'available_copies', 'created_at',
        ]

    def validate(self, data):
        total = data.get('total_copies', getattr(
            self.instance, 'total_copies', 1))
        available = data.get('available_copies', getattr(
            self.instance, 'available_copies', total))
        if available > total:
            raise serializers.ValidationError(
                "Available copies cannot exceed total copies.")
        return data


class BorrowSerializer(BaseModelSerializer):
    book_title = serializers.CharField(source='book.title', read_only=True)
    student_name = serializers.CharField(source='student.name', read_only=True)

    class Meta:
        model = Borrow
        fields = ['id', 'book', 'book_title', 'student', 'student_name',
                  'borrowed_on', 'due_date', 'returned']

        read_only_fields = ['borrowed_on', 'returned']

    # CHECK: runs during is_valid()
    def validate_book(self, book):
        if book.available_copies == 0:
            raise serializers.ValidationError("No copies available.")
        return book

    def validate_due_date(self, value):
        if value < timezone.now().date():
            raise serializers.ValidationError("Due date cannot be in the past.")
        return value

    # CHANGE: runs when serializer.save() creates a new borrow
    def create(self, validated_data):
        book = validated_data['book']
        with transaction.atomic():
            borrow = super().create(validated_data)
            book.available_copies -= 1
            book.save()
        return borrow


class BorrowReturnSerializer(BaseSerializer):

    def validate(self, attrs):
        if self.instance.returned:
            raise serializers.ValidationError("Already returned.")
        return attrs

    # CHANGE: runs when save() is called with an existing instance
    def update(self, instance, validated_data):
        with transaction.atomic():
            instance.returned = True
            instance.save()
            instance.book.available_copies += 1
            instance.book.save()
        return instance

from rest_framework import serializers
from .models import Book, Borrow


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = "__all__"

    def validate(self, data):
        total = data.get('total_copies', getattr(
            self.instance, 'total_copies', 1))
        available = data.get('available_copies', getattr(
            self.instance, 'available_copies', total))
        if available > total:
            raise serializers.ValidationError(
                "Available copies cannot exceed total copies.")
        return data


class BorrowSerializer(serializers.ModelSerializer):
    book_title = serializers.CharField(source='book.title', read_only=True)
    student_name = serializers.CharField(source='student.name', read_only=True)

    class Meta:
        model = Borrow
        fields = ['id', 'book', 'book_title', 'student', 'student_name',
                  'borrowed_on', 'due_date', 'returned']
        read_only_fields = ['borrowed_on', 'returned']
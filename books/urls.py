from django.urls import path
from .views import BookListCreate, BookDetail, AvailableBooks, BorrowBook, ReturnBook

urlpatterns = [
    path('books/', BookListCreate.as_view()),
    path('books/available/', AvailableBooks.as_view()),
    path('books/<int:pk>/', BookDetail.as_view()),
    path('books/<int:pk>/borrow/', BorrowBook.as_view()),
    path('books/<int:pk>/return/', ReturnBook.as_view()),
]

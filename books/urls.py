from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import BookViewSet, BorrowViewSet

router = DefaultRouter()
router.register('books/borrows', BorrowViewSet)  # must come FIRST
router.register('books', BookViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

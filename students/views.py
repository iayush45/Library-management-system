

# Create your views here.
from rest_framework import viewsets, mixins
from .models import Student
from .serializers import StudentSerializer


class StudentViewSet(mixins.CreateModelMixin,
                     mixins.RetrieveModelMixin,
                     mixins.UpdateModelMixin,
                     mixins.DestroyModelMixin,
                     mixins.ListModelMixin,
                     viewsets.GenericViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

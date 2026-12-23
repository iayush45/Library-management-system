from rest_framework import serializers

from .models import Student


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student

        fields = ['id', 'student_id', 'name', 'email', 'branch', 'joined_on']

        read_only_fields = ['joined_on']

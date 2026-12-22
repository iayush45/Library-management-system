from rest_framework import serializers

from books.abstractmodel import BaseModel


class Base_Serializer(serializers.ModelSerializer):
    class Meta:
        model = BaseModel
        fields = [
            'uu_id' ,'is_active' ,'created_at' ,'updated_at' , 'created_by' ,'updated_by'
        ]

class GenericModelSerializer(Base_Serializer):

    class Meta(Base_Serializer.Meta):
        model = BaseModel
        fields = [
            'uu_id', 'is_active', 'created_at', 'updated_at', 'created_by', 'updated_by'
        ]
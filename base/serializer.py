from rest_framework import serializers


class BaseSerializer(serializers.Serializer):
    pass


class GenericModelSerializer(serializers.ModelSerializer):
    pass

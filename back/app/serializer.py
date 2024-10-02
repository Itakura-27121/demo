from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Detail


class AccountSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = '__all__'

class DetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = Detail
        fields = '__all__'

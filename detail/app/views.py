import os

from django.contrib.auth import get_user_model
from django.contrib.auth.models import User
from django.urls import reverse_lazy

from django.conf import settings
from django.http.response import HttpResponse
from rest_framework import status, viewsets, permissions
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Detail

from app.serializer import DetailSerializer


# RestAPIのviewsets
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = DetailSerializer
    # APIのフィルタで使えるフィールドを指定
    filter_fields = ("id", "username", 'email')

class GetTestAPI(APIView):
    permission_classes = (permissions.AllowAny,)

    def get(self, request, format=None):
        return Response(data={'status': 'Hello World!'}, status=status.HTTP_200_OK)

class AllDetailAPI(APIView):
    permission_classes = (permissions.AllowAny,)

    def get(self, request, *args, **kwargs):
        print('get request')

        details = Detail.objects.all()

        data = {
            'details': {}
        }

        for detail in details:
            data['details'][detail.id] = {
                'id': detail.id,
                'username': detail.username,
                'name': detail.detail_name,
                'price': detail.price,
                'created_at': detail.created_at,
            }        
        resStatus = status.HTTP_200_OK

        return Response(data=data, status=resStatus)


class DetailAPI(APIView):
    permission_classes = (permissions.AllowAny,)

    def get(self, request, *args, **kwargs):
        print('get request')
        if 'pk' in kwargs:
            username = kwargs['pk']
        else:
            username = None

        details = Detail.objects.filter(username=username)

        data = {
            'details': {}
        }

        for detail in details:
            data['details'][detail.id] = {
                'id': detail.id,
                'username': detail.username,
                'name': detail.detail_name,
                'price': detail.price,
                'created_at': detail.created_at,
            }        
        resStatus = status.HTTP_200_OK

        return Response(data=data, status=resStatus)

    def post(self, request, *args, **kwargs):
        print('post request')
        serializer_class = DetailSerializer

        if 'pk' in kwargs:
            if request.data['username'] != kwargs['pk']:
                return Response(data={'error': 'Invalid username in Request Data.'}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response(data={'error': 'Invalid username in URL.'}, status=status.HTTP_400_BAD_REQUEST)
        
        obj_id = self.save_obj(request.data)

        return Response(data={'id': obj_id}, status=status.HTTP_200_OK)

    def save_obj(self, data)-> int:
        obj = Detail(
            username = data['username'],
            detail_name = data['detail_name'],
            price = data['price'],
            created_by = data['created_by'],
        )
        obj.save()
        return  obj.id


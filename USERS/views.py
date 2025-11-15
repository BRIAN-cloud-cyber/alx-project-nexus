from django.shortcuts import render

from rest_framework.response import Response
from rest_framework import generics,status 
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer,LoginSerializer 
 
# Create your views here.
class RegisterView(generics.GenericAPIView):
    serializer_class=RegisterSerializer

    def post(self,request,*args,**kwargs  ):
        print(request.data )
        serializer=self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user=serializer.save()
        return Response({
            "user":RegisterSerializer(user,context=self.get_serializer_context()).data,
            "message":"User Registered Successfully"
        })
    
class LoginView(generics.GenericAPIView):   
    serializer_class=LoginSerializer

    def post(self,request,*args,**kwargs):
        serializer=self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user=serializer.validated_data['user']
        refresh=RefreshToken.for_user(user)
        return Response({
            "refresh":str(refresh),
            "access":str(refresh.access_token),
            "message":"User Logged In Successfully"
        })
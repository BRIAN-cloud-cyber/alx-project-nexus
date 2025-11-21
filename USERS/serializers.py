from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import CustomUser

class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True) # password only for writing,not returned in API response

    class Meta:
        model=CustomUser
        fields=['username','email','password']

    def create(self, validated_data):  # CREATING NEW USER 
        user=CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user

class LoginSerializer(serializers.Serializer): # LOGIN DETAILS 
    username=serializers.CharField()
    password=serializers.CharField()

    def validate(self,data):
        user=authenticate (
            username=data.get("username"),
            password=data.get("password") 
        )
        
        if not user:
            raise serializers.ValidationError("Invalid Credentials")
        data['user']=user
        return data
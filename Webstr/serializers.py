from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Profile,Category,Product



class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['User']

class UserSerializer(serializers.ModelSerializer):
    user = ProfileSerializer(many=True)
    class Meta:
        model = Profile
        fields = ['name']




class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name_category']

class ProductSerializer(serializers.ModelSerializer):
    categories = CategorySerializer(many=True)
    class Meta:
        model = Product
        fields = ['name', 'categories','description','price']
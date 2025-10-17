from rest_framework import serializers
from django.contrib.auth.models import User

from .models import Category, Product, OrderItem

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]


class ProductSerializer(serializers.ModelSerializer):
    category = serializers.StringRelatedField()   # shows category name
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source="category", write_only=True
    )

    class Meta:
        model = Product
        fields = ["id", "title", "about", "price", "category", "category_id", "created", "updated"]


class OrderItemSerializer(serializers.ModelSerializer):
    product = serializers.StringRelatedField()  
    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(), source="product", write_only=True
    )
    user = serializers.StringRelatedField()
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source="user", write_only=True
    )

    class Meta:
        model = OrderItem
        fields = ["id", "product", "product_id", "user", "user_id", "quantity", "ordered_at"]

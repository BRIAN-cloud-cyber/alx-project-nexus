from rest_framework import serializers
from .models import Review

class ReviewSerializer(serializers.ModelSerializer):
    user=serializers.StringRelatedField(read_only=True)
    product=serializers.StringRelatedField(source='product', read_only=True)
    class Meta:
        model = Review
        fields = ['review_id', 'product', 'user', 'rating', 'comment', 'created_at']
        read_only_fields = ['review_id', 'created_at', 'user', 'product' ]
        


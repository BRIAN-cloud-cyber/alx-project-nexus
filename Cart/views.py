from django.shortcuts import render
from rest_framework import permissions,generics
from .models import Add_to_Cart
from .serializers import Add_to_CartSerializer

# show all cart items for the logged-in user + add items to cart
class Add_to_CartListCreateView(generics.ListCreateAPIView):
    serializer_class=Add_to_CartSerializer
    permission_classes=[permissions.IsAuthenticated]

    def get_queryset(self):
        return Add_to_Cart.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
         serializer.save(user=self.request.user)

# update quantity or remove an item
class Add_to_CartDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class=Add_to_CartSerializer
    permission_classes=[permissions.IsAuthenticated]

    def get_queryset(self):
        return Add_to_Cart.objects.filter(user=self.request.user)
    
    

 

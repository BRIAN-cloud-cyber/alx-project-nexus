#from django.shortcuts import render
from rest_framework import generics,permissions
from .models import payment
from .serializers import paymentSerializer

class paymentCreateView(generics.CreateAPIView):
    queryset=payment.objects.all()
    serializer_class=paymentSerializer
    permission_classes=[permissions.IsAuthenticated]

    def perfom_create(self,serializer):
        payment=serializer.save(user=self.request.user)

        payment.status='PAID'
        payment.save()

 

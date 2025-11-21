from django.urls import path
from .views import paymentCreateView

urlpatterns=[
    path('payment/',paymentCreateView.as_view(),name='payment-create')
    
]

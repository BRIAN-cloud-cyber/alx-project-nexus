from django.urls import path
from .views import Add_to_CartListCreateView,Add_to_CartDetailView

urlpatterns=[
    path('cart/', Add_to_CartListCreateView.as_view(), name='cart-list-create'),
    path('<int:pk>/', Add_to_CartDetailView.as_view(), name='cart-details')
]
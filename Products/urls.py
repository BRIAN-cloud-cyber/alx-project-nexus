from django.urls import path
from .views import CategoryListCreateView,ProductListCreateView,ProductRetrieveUpdateDestroyView,CategoryRetrieveUpdateDestroyView  
urlpatterns=[
    path('categories/',CategoryListCreateView.as_view(),name='category-list-create'),
    path('categories/<int:pk>/',CategoryRetrieveUpdateDestroyView.as_view(),name='category-details'),
   # product endpoints
    path('products/',ProductListCreateView.as_view(),name='product-list-create'),
    path('products/<int:pk>/',ProductRetrieveUpdateDestroyView.as_view(),name='product-details'),
]


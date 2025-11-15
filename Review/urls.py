from django.urls import path
from .views import ReviewListView, ReviewCreateView
urlpatterns = [
    path('reviews/create/', ReviewCreateView.as_view(), name='review-create'),
    path('reviews/', ReviewListView.as_view(), name='review-list'),
]
     
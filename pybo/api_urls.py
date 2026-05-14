from django.urls import path
from pybo import api_views

urlpatterns = [
    path('questions/', api_views.question_list),
    path('questions/<int:pk>/', api_views.question_detail),
]
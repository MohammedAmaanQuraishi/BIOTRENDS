from django.urls import path
from .views import run_analysis

urlpatterns = [
    path('analyze/', run_analysis),
]
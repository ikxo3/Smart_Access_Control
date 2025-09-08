from django.urls import path
from .views import control

urlpatterns = [
    path('control/', control, name='control'),
]

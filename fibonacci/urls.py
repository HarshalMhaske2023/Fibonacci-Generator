from django.urls import path
from . import views

urlpatterns = [
    path('', views.fibonacci_view, name='fibonacci'),
    path('api/<int:terms>/', views.fibonacci_api, name='fibonacci_api'),
]

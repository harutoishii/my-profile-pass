from django.urls import path
from . import views

urlpatterns = [
    path('', views.generate, name='generate'),
    path('saved/', views.saved_list, name='saved_list'),
]
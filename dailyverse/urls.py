from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('themes/', views.themes_list, name='themes'),
]

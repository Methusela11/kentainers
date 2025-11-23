from django.urls import path

from main import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('home/', views.home, name='home'),
    path('projects/', views.projects, name='projects'),
    path('shop/',views.shop_all, name='shop'),
]
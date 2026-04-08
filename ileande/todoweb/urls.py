from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('',views.index,name='index'),
    path('YourBoard/', views.board_page,name='YourBoard'),
]

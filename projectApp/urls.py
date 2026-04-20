from django.contrib import admin
from django.urls import path
from projectApp.urls import index_view, contact_view

urlpatterns = [
    path('home', index_view),
    path('contact', contact_view),
]

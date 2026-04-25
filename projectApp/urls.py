from django.contrib import admin
from django.urls import path
from projectApp.views import index_view, contact_view

urlpatterns = [
    path('', index_view),
    path('contact', contact_view),
]

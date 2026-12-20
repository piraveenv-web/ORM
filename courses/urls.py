from django.urls import path
from . import views

urlpatterns = [
    path("", views.registration_list, name="registration_list"),
    path("add/", views.add_registration, name="add_registration"),
]

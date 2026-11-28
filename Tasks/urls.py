from django.urls import path
from . import views

urlpatterns = [
    path("api/generate_plan/", views.generate_plan, name="generate-plan"),
]

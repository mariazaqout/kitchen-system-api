from django.urls import path

from . import views

urlpatterns = [
    path("api/login/", views.login_view, name="api-login"),
    path("api/search/", views.search_view, name="api-search"),
    path("api/add_employee/", views.add_employee, name="add-employee"),
    path("api/remove_employee/", views.remove_employee, name="remove-employee"),
]

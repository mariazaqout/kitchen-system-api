from django.urls import path

from . import views

urlpatterns = [
    path("api/plan/", views.view_plan, name="view-plan"),
    path("api/my_tasks/", views.my_tasks, name="my-tasks"),
    path("api/tasks/<int:pk>/", views.update_task, name="update-task"),
    path("api/employees/", views.employee_list, name="employee-list"),
]

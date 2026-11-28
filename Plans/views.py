from collections import OrderedDict

from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response

from Login.models import Employee
from Login.serializers import EmployeeSerializer
from Tasks.models import Task
from Tasks.serializers import TaskSerializer


@api_view(["GET"])
@permission_classes([IsAdminUser])
def view_plan(request):
    """The whole plan, grouped by week."""
    plan = OrderedDict()
    for task in Task.objects.select_related("employee__user").order_by("week", "employee__employee_id"):
        plan.setdefault(task.week, []).append(TaskSerializer(task).data)
    return Response({"weeks": plan})


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def my_tasks(request):
    """Tasks of the logged-in employee."""
    employee = Employee.objects.filter(user=request.user).first()
    if employee is None:
        return Response(
            {"detail": "You are not registered as an employee."}, status=status.HTTP_404_NOT_FOUND
        )
    tasks = employee.tasks.order_by("week")
    return Response(TaskSerializer(tasks, many=True).data)


@api_view(["PATCH"])
@permission_classes([IsAuthenticated])
def update_task(request, pk):
    """Employees mark their own tasks as done / not done; admins can update any task."""
    task = get_object_or_404(Task, pk=pk)
    if not request.user.is_staff and task.employee.user_id != request.user.id:
        return Response({"detail": "This is not your task."}, status=status.HTTP_403_FORBIDDEN)
    allowed = {"done"} if not request.user.is_staff else {"done", "description", "week"}
    data = {key: value for key, value in request.data.items() if key in allowed}
    serializer = TaskSerializer(task, data=data, partial=True)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data)


@api_view(["GET"])
@permission_classes([IsAdminUser])
def employee_list(request):
    employees = Employee.objects.select_related("user").order_by("employee_id")
    return Response(EmployeeSerializer(employees, many=True).data)

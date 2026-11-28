from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response

from Login.models import Employee

from .models import Task
from .serializers import TaskSerializer

WEEKS = ["Week 1", "Week 2", "Week 3", "Week 4"]


@api_view(["POST"])
@permission_classes([IsAdminUser])
def generate_plan(request):
    """Replace the current plan with one task per employee for each of the next four weeks."""
    Task.objects.all().delete()
    tasks = [
        Task(employee=employee, description=f"Task for {employee.username}", week=week)
        for week in WEEKS
        for employee in Employee.objects.select_related("user")
    ]
    Task.objects.bulk_create(tasks)
    return Response(TaskSerializer(Task.objects.all(), many=True).data, status=status.HTTP_200_OK)

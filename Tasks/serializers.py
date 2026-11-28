from rest_framework import serializers

from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    employee_id = serializers.CharField(source="employee.employee_id", read_only=True)
    employee_name = serializers.CharField(source="employee.user.username", read_only=True)

    class Meta:
        model = Task
        fields = ["id", "employee", "employee_id", "employee_name", "description", "week", "done"]
        read_only_fields = ["employee"]

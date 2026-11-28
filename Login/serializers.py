from django.contrib.auth.models import User
from rest_framework import serializers

from .models import Employee


class LoginSerializer(serializers.Serializer):
    identifier = serializers.CharField()
    password = serializers.CharField(write_only=True)


class EmployeeSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = Employee
        fields = ["employee_id", "username"]


class SearchSerializer(serializers.Serializer):
    query = serializers.CharField()


class EmployeeAddSerializer(serializers.Serializer):
    employee_id = serializers.CharField(max_length=10)
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True, min_length=6)

    def validate_employee_id(self, value):
        if Employee.objects.filter(employee_id=value).exists():
            raise serializers.ValidationError("An employee with this ID already exists.")
        return value

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("This username is already taken.")
        return value

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"], password=validated_data["password"]
        )
        return Employee.objects.create(user=user, employee_id=validated_data["employee_id"])


class EmployeeRemoveSerializer(serializers.Serializer):
    employee_id = serializers.CharField()

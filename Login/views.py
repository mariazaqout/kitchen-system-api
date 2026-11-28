from django.contrib.auth import authenticate, login
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.response import Response

from .models import Employee
from .serializers import (
    EmployeeAddSerializer,
    EmployeeRemoveSerializer,
    EmployeeSerializer,
    LoginSerializer,
    SearchSerializer,
)


@api_view(["POST"])
@permission_classes([AllowAny])
def login_view(request):
    """Log in with either an employee ID or a username, plus the password."""
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    identifier = serializer.validated_data["identifier"]
    password = serializer.validated_data["password"]

    employee = Employee.objects.select_related("user").filter(employee_id=identifier).first()
    username = employee.user.username if employee else identifier
    user = authenticate(request, username=username, password=password)

    if user is not None:
        login(request, user)
        role = "admin" if user.is_staff else "employee"
        return Response(
            {"status": "success", "message": f"{role.capitalize()} login successful", "role": role},
            status=status.HTTP_200_OK,
        )
    return Response(
        {"status": "error", "message": "Invalid credentials", "role": None},
        status=status.HTTP_401_UNAUTHORIZED,
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def search_view(request):
    serializer = SearchSerializer(data=request.query_params)
    serializer.is_valid(raise_exception=True)
    employee = Employee.objects.filter(employee_id=serializer.validated_data["query"]).first()
    if employee is None:
        return Response(
            {"status": "error", "message": "Employee not found.", "employee": None},
            status=status.HTTP_404_NOT_FOUND,
        )
    return Response(
        {"status": "success", "message": "Employee found.", "employee": EmployeeSerializer(employee).data}
    )


@api_view(["POST"])
@permission_classes([IsAdminUser])
def add_employee(request):
    serializer = EmployeeAddSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {"status": "success", "message": "Employee added successfully."}, status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["DELETE"])
@permission_classes([IsAdminUser])
def remove_employee(request):
    serializer = EmployeeRemoveSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    employee = Employee.objects.filter(employee_id=serializer.validated_data["employee_id"]).first()
    if employee is None:
        return Response(
            {"status": "error", "message": "Employee not found."}, status=status.HTTP_404_NOT_FOUND
        )
    employee.user.delete()  # also deletes the Employee row
    return Response(
        {"status": "success", "message": "Employee removed successfully."}, status=status.HTTP_200_OK
    )

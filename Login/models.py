from django.contrib.auth.models import User
from django.db import models


class Employee(models.Model):
    user = models.OneToOneField(User, related_name="employee", on_delete=models.CASCADE)
    employee_id = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return f"{self.employee_id} - {self.user.username}"

    @property
    def username(self):
        return self.user.username

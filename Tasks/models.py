from django.db import models

from Login.models import Employee


class Task(models.Model):
    employee = models.ForeignKey(Employee, related_name="tasks", on_delete=models.CASCADE)
    description = models.CharField(max_length=255)
    week = models.CharField(max_length=20)
    done = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.week}: {self.description}"

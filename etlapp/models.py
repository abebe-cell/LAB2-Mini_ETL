from django.db import models

class CleanStudent(models.Model):
    student_id = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.student_id} - {self.name}"   
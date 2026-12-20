from django.db import models

class CourseRegistration(models.Model):
    registration_id = models.AutoField(primary_key=True)
    student_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    course_name = models.CharField(max_length=100)
    registration_date = models.DateField()
    semester = models.PositiveSmallIntegerField()

    class Meta:
        db_table = "course_registrations"
        ordering = ["registration_id"]

    def __str__(self):
        return f"{self.student_name} - {self.course_name}"

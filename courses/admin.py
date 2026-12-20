from django.contrib import admin
from .models import CourseRegistration

@admin.register(CourseRegistration)
class CourseRegistrationAdmin(admin.ModelAdmin):
    list_display = ("registration_id", "student_name", "email", "department", "course_name", "semester")
    search_fields = ("student_name", "email", "course_name")

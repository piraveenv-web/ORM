from django.shortcuts import render, redirect
from django.contrib import messages
from .models import CourseRegistration

def registration_list(request):
    registrations = CourseRegistration.objects.all()
    return render(request, "courses/registration_list.html", {"registrations": registrations})

def add_registration(request):
    if request.method == "POST":
        try:
            CourseRegistration.objects.create(
                student_name=request.POST.get("student_name", "").strip(),
                email=request.POST.get("email", "").strip(),
                department=request.POST.get("department", "").strip(),
                course_name=request.POST.get("course_name", "").strip(),
                registration_date=request.POST.get("registration_date"),
                semester=request.POST.get("semester"),
            )
            messages.success(request, "Course registration saved successfully.")
            return redirect("registration_list")
        except Exception as error:
            messages.error(request, f"Could not save registration: {error}")
    return render(request, "courses/add_registration.html")

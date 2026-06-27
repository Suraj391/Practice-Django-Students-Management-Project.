from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from django.core.mail import send_mail
from django.conf import settings

def index(request):
    return render(request, 'students/index.html')

def registration(request):
    if request.method == "POST":

        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        phone_number = request.POST.get("phone_number")
        gender = request.POST.get("gender")
        course = request.POST.get("course")

        student = Student.objects.create(
            full_name=full_name,
            email=email,
            phone_number=phone_number,
            gender=gender,
            course=course
        )

        send_mail(
            subject="Registration Successful",
            message=f"Hello {student.full_name},\n\nWelcome to my list.\nYour registration has been completed successfully.",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[student.email],
            fail_silently=False,
        )

        return redirect("student_details")

    return render(request, "students/registration.html")


def student_details(request):
    students = Student.objects.all()
    return render(request, 'students/student_details.html', {'students': students})

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.full_name = request.POST.get("full_name")
        student.email = request.POST.get("email")
        student.phone_number = request.POST.get("phone_number")
        student.gender = request.POST.get("gender")
        student.course = request.POST.get("course")

        student.save()

        return redirect("student_details")

    return render(request, "students/edit_student.html", {"student": student})


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect("student_details")

def course(request):
    return render(request, 'students/course.html')
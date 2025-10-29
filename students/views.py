from django.http import HttpResponse
from django.shortcuts import render
from .models import Student, Club 
from django.shortcuts import render, get_object_or_404, redirect
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .form import RegisterForm
from django.contrib.auth.decorators import login_required

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/index.html', {'students': students})


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'students/detail.html', {'student': student})

def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    clubs = Club.objects.all()

    if request.method == "POST":
        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.age = request.POST.get('age')
        student.group = request.POST.get('group')  

        if 'photo' in request.FILES:
            student.photo = request.FILES['photo']

        student.save()

        selected_clubs = request.POST.getlist('clubs')
        student.clubs.set(selected_clubs)

        return redirect('student_detail', pk=student.pk)

    return render(request, 'students/edit_student.html', {
        'student': student,
        'all_clubs': clubs
    })

def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect("student_list")



def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"]
            )
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "students/register.html", {"form": form})

@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, "students/index.html", {"students": students})



def club_list(request):
    students = Student.objects.all()
    return render(request, 'students/club.html', {'students': students})
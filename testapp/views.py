from django.shortcuts import render,redirect
from .models import Student
from django.contrib.auth.decorators import login_required
from django.db.models.functions import Lower
from django.db.models import Q

# Create your views here.
@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request,'testapp/list.html',{'students':students})
def home(request):
    return redirect('login')
def add_student(request):
    if request.method == "POST":
        print("post working")
        name = request.POST['name']
        age = request.POST['age']
        course = request.POST['course']
        email = request.POST['email']
        Student.objects.create(name=name,age=age,course=course,email=email)
        return redirect('student_list')
    return render(request,'testapp/add.html')

def delete_student(request,id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/')
def update_student(request,id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.course = request.POST['course']
        student.email = request.POST['email']
        student.save()
        return redirect('student_list')
    return render(request,'testapp/update.html',{'student':student})
def student_list(request):
    query = request.GET.get('q')
    if query:
        students = Student.objects.filter(name__icontains=query)|Student.objects.filter(course__icontains=query)|Student.objects.filter(email__icontains=query)
    else:
        students = Student.objects.all()
    return render(request,'testapp/list.html',{'students':students})
from django.shortcuts import render, redirect
from .forms import StudentForm, ParentsForm, CourseForm, SubjectForm, TeacherForm, LoginForm
from .models import Course, Parents_Detail, Teacher, Student, Subject, Login

def courses(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('courses')  
    else:
        form = CourseForm()
    
    courses = Course.objects.all()
    return render(request, 'Course.html', {'form': form, 'courses': courses})

def parents(request):
    if request.method == 'POST':
        form = ParentsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('parents')
    else:
        form = ParentsForm()
    
    parents = Parents_Detail.objects.all()
    return render(request, 'Parents.html', {'form': form, 'parents': parents})

def students(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('students')
    else:
        form = StudentForm()
    
    students = Student.objects.all()
    return render(request, 'Students.html', {'form': form, 'students': students})

def subjects(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('subjects')
    else:
        form = SubjectForm()
    
    subjects = Subject.objects.all()
    return render(request, 'Subjects.html', {'form': form, 'subjects': subjects})

def teachers(request):
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('teachers')
    else:
        form = TeacherForm()
    
    teachers = Teacher.objects.all()
    return render(request, 'Teacher.html', {'form': form, 'teachers': teachers})

def login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = LoginForm()
    
    login = Login.objects.all()
    return render(request, 'Login.html', {'form': form, 'login': login})

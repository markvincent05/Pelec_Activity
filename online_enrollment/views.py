from django.shortcuts import render, redirect
from .forms import StudentForm, ParentsForm, CourseForm, SubjectForm, TeacherForm, LoginForm, RegisterForm
from .models import Course, Parents_Detail, Teacher, Student, Subject, Login, Register

# def courses(request):
#     courses = Course.objects.all().values()
#     return render(request, 'Course.html', {'courses': courses})
    
# def parents(request):
#     parents = Parents_Detail.objects.all().values()
#     return render(request, 'Parents.html', {'parents': parents})
    
# def students(request):
#     students = Student.objects.all().values()
#     return render(request, 'Student.html', {'students': students})
    	
# def subjects(request):
#     subjects = Subject.objects.all().values()
#     return render(request, 'Subject.html', {'subject': subjects})
    		

# def teachers(request):
#     teachers = Teacher.objects.all().values()
#     return render(request, 'Teacher.html', {'teachers': teachers})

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
    return render(request, 'Student.html', {'form': form, 'students': students})

def subjects(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('subjects')
    else:
        form = SubjectForm()
    
    subjects = Subject.objects.all()
    return render(request, 'Subject.html', {'form': form, 'subjects': subjects})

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
        form = Login(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = LoginForm()
    
    login = Login.objects.all()
    return render(request, 'Login.html', {'form': form, 'login': login})

def register(request):
    if request.method == 'POST':
        form = Register(request.POST)
        if form.is_valid():
            form.save()
            return redirect('register')
    else:
        form = RegisterForm()
    
    register = Register.objects.all()
    return render(request, 'Register.html', {'form': form, 'register': register})
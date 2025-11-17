from django import forms
from .models import Student, Parents_Detail, Course, Subject, Teacher, Login, Register


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['Name', 'Age', 'Address', 'Email', 'Course']


class ParentsForm(forms.ModelForm):
    class Meta:
        model = Parents_Detail
        fields = ['Name', 'Age', 'Address', 'Occupation', 'Relations_to_Student']


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['Course', 'No_of_Student', 'Program_Head', 'Schedule', 'Unit']

class TeacherForm(forms.ModelForm):  
    class Meta:
        model = Teacher
        fields = ['Name', 'Email', 'Age', 'Department', 'Subject']


class SubjectForm(forms.ModelForm):  
    class Meta:
        model = Subject
        fields = ['Name_of_Subject', 'Time', 'Schedule', 'Prof', 'No_of_Student']

class LoginForm(forms.ModelForm):
    class Meta:
        model = Login
        fields = ['Username', 'Password']

class RegisterForm(forms.ModelForm):
    class Meta:
        model = Register
        fields = ['First_Name', 'Last_Name', 'Email', 'Pass', 'Contact_no']
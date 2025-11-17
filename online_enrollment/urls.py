from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.students,name='students'),
    path('subjects/', views.subjects,name='subjects'),
    path('teachers/', views.teachers,name='teachers'),
    path('parents/', views.parents,name='parents'),
    path('courses/', views.courses,name='courses'),
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register')
]
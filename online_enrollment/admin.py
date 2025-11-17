from django.contrib import admin
from .models import TestingDatabase, Student, Subject, Parents_Detail, Teacher, Course
# Register your models here.
admin.site.register(TestingDatabase)
admin.site.register(Student)
admin.site.register(Subject)
admin.site.register(Parents_Detail)
admin.site.register(Teacher)
admin.site.register(Course)


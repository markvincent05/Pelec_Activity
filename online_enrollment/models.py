from django.db import models

class TestingDatabase(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.first_name}"
        
class Student(models.Model):
    Name = models.CharField(max_length=100)
    Age = models.IntegerField()
    Address = models.CharField(max_length=100)
    Email = models.EmailField()
    Course = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.Name}"
    
class Parents_Detail(models.Model):
    Name = models.CharField(max_length=100)
    Age = models.IntegerField()
    Address = models.CharField(max_length=100)
    Occupation = models.CharField(max_length=100)
    Relations_to_Student = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.Name}"

class Course(models.Model):
    Course = models.CharField(max_length=100)
    No_of_Student = models.IntegerField()
    Program_Head = models.CharField(max_length=100)
    Schedule = models.CharField(max_length=100)
    Unit = models.IntegerField()

    def __str__(self):
        return f"{self.Course}"

class Teacher(models.Model):
    Name = models.CharField(max_length=100)
    Email = models.EmailField()
    Age = models.IntegerField()
    Department = models.CharField(max_length=100)
    Subject = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.Name}"
    
class Subject(models.Model):
    Name_of_Subject = models.CharField(max_length=100)
    Time = models.TimeField()
    Schedule = models.CharField(max_length=100)
    Prof = models.CharField(max_length=100)
    No_of_Student = models.IntegerField()

    def __str__(self):
        return f"{self.Name_of_Subject}"
    
class Login(models.Model):
    Username = models.CharField(max_length=100)
    Password = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.username}"
    
class Register(models.Model):
    First_Name = models.CharField(max_length=100)
    Last_Name = models.CharField(max_length=100)
    Email = models.EmailField()
    Contact_no = models.IntegerField()
    Pass = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.Email}"

    
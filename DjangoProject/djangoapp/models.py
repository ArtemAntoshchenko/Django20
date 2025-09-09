from django.db import models

class Student(models.Model):
    student_id=models.IntegerField(primary_key=True)
    name=models.CharField()
    email=models.CharField()

class Course(models.Model):
    student=models.ManyToManyField(Student, through='Enrollment')
    title=models.CharField()
    department=models.IntegerField()
    credits=models.IntegerField()

class Enrollment(models.Model):
    student=models.ForeignKey(Student, on_delete=models.CASCADE)
    course =models.ForeignKey(Course, on_delete=models.CASCADE)
    enrollment_date=models.DateField()
    grade=models.IntegerField()
    semester=models.IntegerField()

from django.shortcuts import render, HttpResponse
from .models import Course, Student, Enrollment
from django.db.models import Avg, Min, Max, Sum
from datetime import date

def index(request):
    courses=[
        Course(title='Математика', department=2, credits=4),
        Course(title='Физика', department=3, credits=6),
        Course(title='Компьютерные науки', department=1, credits=3),
        Course(title='Русский язак', department=4, credits=1)
    ]
    students=[
        Student(name='Artem', student_id=1, email='abc@mail.ru'),
        Student(name='Ilya', student_id=2, email='abf@mail.ru'),
        Student(name='Robert', student_id=3, email='abd@mail.ru'),
        Student(name='Marta', student_id=4, email='abw@mail.ru'),
        Student(name='Djon', student_id=5, email='abc@mail.us'),
        Student(name='Lee', student_id=6, email='abc@mail.ch'),
    ]
    # course_create=Course.objects.bulk_create(courses)
    # student_create=Student.objects.bulk_create(students)

    math=Course.objects.get(title='Математика')
    physics=Course.objects.get(title='Физика')
    computer_science=Course.objects.get(title='Компьютерные науки')
    russian=Course.objects.get(title='Русский язак')

    artem=Student.objects.get(name='Artem')
    ilya=Student.objects.get(name='Ilya')
    robert=Student.objects.get(name='Robert')
    marta=Student.objects.get(name='Marta')
    djon=Student.objects.get(name='Djon')
    lee=Student.objects.get(name='Lee')

    # math.student.add(artem,through_defaults={'enrollment_date':date(2025,4,1), 'grade':3, 'semester':2})
    # math.student.add(ilya,through_defaults={'enrollment_date':date(2025,4,1), 'grade':3, 'semester':1})
    # math.student.add(marta,through_defaults={'enrollment_date':date(2023,2,1), 'grade':5, 'semester':3})
    # physics.student.add(artem,through_defaults={'enrollment_date':date(2024,4,5), 'grade':3, 'semester':1})
    # physics.student.add(robert,through_defaults={'enrollment_date':date(2025,3,12), 'grade':4, 'semester':4})
    # computer_science.student.add(djon,through_defaults={'enrollment_date':date(2020,3,22), 'grade':5, 'semester':2})
    # computer_science.student.add(marta,through_defaults={'enrollment_date':date(2023,3,12), 'grade':4, 'semester':1})
    # russian.student.add(lee,through_defaults={'enrollment_date':date(2023,3,12), 'grade':5, 'semester':4})
    # russian.student.add(ilya,through_defaults={'enrollment_date':date(2022,3,22), 'grade':5, 'semester':3})
    
    # grade_up=Enrollment.objects.filter(course=computer_science)
    # for i in grade_up:
    #     if i.grade>=5:
    #         continue
    #     else:
    #         i.grade= i.grade*1.1

    # avg_grade=Enrollment.objects.filter(semester=1).aaggregate(Avg('grade'))
    # print(avg_grade)
    # for i in avg_grade:
    #     if i.grade<=3:
    #         continue
    #     else:
    #         avg=i.aaggregate(Avg('grade'))
    #         print(avg)
    excellent_student=Student.objects.aaggregate(Avg('enrollment__grade'))
    print(excellent_student)
    

    return HttpResponse()


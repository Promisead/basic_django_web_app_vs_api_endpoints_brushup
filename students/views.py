""" from django.shortcuts import render
from  django.http import HttpResponse

# Create your views here.

def student_list(request):

    students = [
        {'id': 1, 'name': 'Alice', 'age': 20},
        {'id': 2, 'name': 'Bob', 'age': 22},    
        {'id': 3, 'name': 'Charlie', 'age': 21},
    ]
    return HttpResponse(students) """

from django.shortcuts import render
from .models import Student

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

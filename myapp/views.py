from urllib import request
from django.core.paginator import Paginator
from django.db.models.fields import return_None
from django.shortcuts import render,redirect
from .models import Student
from .forms import Studentform
from django.core.files.storage import FileSystemStorage

def addstudents(request):
    x = Studentform()
    if request.method == 'POST':
         x = Studentform(request.POST,request.FILES)
         if x.is_valid():
             x.save()

             return redirect('/')

    return render(request,'add_student.html',{'form':x})

def display(request):
    query = request.GET.get('q', '')
    students = Student.objects.all().order_by('-created_at')

    if query:
        students = students.filter(name__icontains=query)

    paginator = Paginator(students, 4)
    page_number = request.GET.get('page')
    data = paginator.get_page(page_number)

    return render(request, 'display.html', {
        'data': data,
        'query': query})

def update(request, id):
    y = Student.objects.get(id=id)
    x = Studentform(instance=y)
    if request.method == "POST":
     x = Studentform(request.POST ,request.FILES, instance=y)

     if x.is_valid():
         x.save()
         return redirect('display')

    return render(request, 'edit_student.html', {'form': x})

def delete(request, id):
    y = Student.objects.filter(id=id)

    if request.method == "POST":
        y.delete()
        return redirect('display')

    return render(request, 'delete.html', {'student': y})





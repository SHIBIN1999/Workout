from django.shortcuts import render
from django.http import HttpResponse
from . models import Student
from . forms import StudentForm



def create(request):
    frm=StudentForm()
    if request.POST:
        title=request.POST.get('title')
        summary=request.POST.get('summary')
        year=request.POST.get('year')
        Obj=Student(title=title,summary=summary,year=year)
        Obj.save()

   
    return render(request,'create.html',{'frm':frm})



def list(request):
    obj_id=Student.objects.all()
    return render(request,'list.html',{'obj':obj_id})

def table(request):
    obj_id=Student.objects.all()
    return render(request,'table.html',{'obj':obj_id})

def delete(request,pk):
    obj_id=Student.objects.get(pk=pk)
    obj_id.delete()
    obj_id=Student.objects.all()
    return render(request,'table.html',{'obj':obj_id})




def edit(request,pk):
    obj_id=Student.objects.get(pk=pk)
    if request.POST:
        title=request.POST.get('title')
        summary=request.POST.get('summary')
        year=request.POST.get('year')
        obj_id.title=title
        obj_id.summary=summary
        obj_id.year=year
        obj_id.save()


    return render(request,'edit.html',{'obj.id':obj_id})


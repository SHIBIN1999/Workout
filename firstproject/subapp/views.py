from django.shortcuts import render
from django.http import HttpResponse



def create(request):
    if request.POST:
        print(request.POST)
   
    return render(request,'create.html')



# def create(request):
#     if request.method == "POST":
#         title = request.POST.get('title')
#         print(title)  # Debugging: print in console
#         # You can save to DB here

#     return render(request, 'create.html')

def list(request):
    return render(request,'list.html')


def edit(request):
    return render(request,'edit.html')
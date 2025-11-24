from django.shortcuts import render,redirect
from .models import*

# Create your views here.
def sample(request):
    if request.method=='POST':
        name=request.POST['name']
        age=request.POST['age']
        course=request.POST['course']
        email=request.POST['email']
        print(name,age,course,email)
        data=students.objects.create(name=name,age=age,course=course,email=email)
        data.save()
    return render(request,'index.html')

def sample2(request):
    stds=students.objects.all()
    crs=[]
    for i in stds:
        crs.append(i.course)
    # print(crs)
    crs=list(set(crs))
    # print(crs)
    if request.method=='POST':
        course=request.POST['course']
        stds=students.objects.filter(course=course)
        print(stds)
    return render(request,'sample.html',{'stds':stds,'crs':crs})

def edit(request,pk):
    std=students.objects.get(pk=pk)
    if request.method=='POST':
        name=request.POST['name']
        age=request.POST['age']
        course=request.POST['course']
        email=request.POST['email']
        students.objects.filter(pk=pk).update(name=name,email=email,age=age,course=course)
        return redirect(sample2)
    return render(request,'edit.html',{'std':std})

def delete(request,pk):
    students.objects.get(pk=pk).delete()
    return redirect(sample2)
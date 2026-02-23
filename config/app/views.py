
from django.http import HttpRequest
from .forms import *
from django.shortcuts import render, redirect,get_object_or_404
from .models import *

def index(request:HttpRequest):
    servicecategories=ServiceCategory.objects.all()
    mechanics=Mechanic.objects.all()
    service=Service.objects.all()

    context={
        'title':'Bongo service',
        "services":service,
        'servicecategories': servicecategories,
        "mechanic": mechanics

    }

    return render(request,'app/index.html',context)

def categor_service(request,category_id):
    service=Service.objects.filter(servicecategory=category_id)
    servicecategories = ServiceCategory.objects.all()
    context={
        "title":"Bongo service",
        "services":service,
        "servicecategories": servicecategories
    }
    return render(request,"app/info.html",context)

def service_detail(request, pk):
    service = Service.objects.get(pk=pk)

    context = {
        "service": service
    }
    return render(request, "app/detail.html", context)
def mechanic_detail(request, pk):
    mechanic = Mechanic.objects.get(pk=pk)

    context = {
        "mechanic": mechanic
                }
    return render(request, "app/detail.html", context)



def mechanic_info(request,mechanic_id):
    mechanic=Mechanic.objects.get(id=mechanic_id)
    context={
        "mechanic":mechanic,
    }
    return render(request,'app/mechanic.html',context)

def create_service(request):
    if request.method == 'POST':
        form = ServiceForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ServiceForm()
    context = {
        'form': form
    }
    return render(request, 'app/create_service.html', context)

def create_servicecategory(request):
    if request.method == 'POST':
        form = ServiceCategoryForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ServiceCategoryForm()
    context = {
        'form': form
    }
    return render(request, 'app/create_service.html', context)

def create_mechanic(request):
    if request.method == 'POST':
        form = MechanicForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MechanicForm()
    context = {
        'form': form
    }
    return render(request, 'app/create_service.html', context)

def update_service(request,pk):
    service=Service.objects.get(pk=pk)
    if request.method=='POST':
        form=ServiceForm(data=request.POST,files=request.FILES,instance=service)
        if form.is_valid():
            form.save()
            return redirect('home')
        
    form=ServiceForm(instance=service)
    context={
        'form':form
    }
    return render(request,'app/create_service.html',context)
def update_mechanic(request, pk):
    mechanic = get_object_or_404(Mechanic, pk=pk)
    if request.method == 'POST':
        form = MechanicForm(data=request.POST, files=request.FILES, instance=mechanic)
        if form.is_valid():
            form.save()
            return redirect('home')
    else: # GET so'rovi bo'lganda formani to'ldirilgan holda ko'rsatish
        form = MechanicForm(instance=mechanic)
    
    context = {
        'form': form,
        'mechanic': mechanic  # MANA SHU QATORNI QO'SHING
    }
    return render(request, 'app/create_service.html', context)


def update_servicecategory(request,pk):
    service=ServiceCategory.objects.get(pk=pk)
    if request.method=='POST':
        form=ServiceCategoryForm(data=request.POST,files=request.FILES,instance=service)
        if form.is_valid():
            form.save()
            return redirect('home')
        
    form=ServiceCategoryForm(instance=service)
    context={
        'form':form
    }
    return render(request,'app/create_service.html',context)



def delete_service(request,pk):
    book=Service.objects.get(pk=pk)

    if request.method=='POST': 
        book.delete()

        return redirect('home') 
    context={
        'book':book
    }
    return render(request,'app/confirm_delete.html',context)

def delete_servicecategory(request,pk):
    book=ServiceCategory.objects.get(pk=pk)

    if request.method=='POST': 
        book.delete()

        return redirect('home') 
    context={
        'book':book
    }
    return render(request,'app/confirm_delete.html',context)

def delete_mechanic(request,pk):
    book=Mechanic.objects.get(pk=pk)

    if request.method=='POST': 
        book.delete()

        return redirect('home') 
    context={
        'book':book
    }
    return render(request,'app/confirm_delete.html',context)
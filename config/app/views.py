from django.shortcuts import render
from django.http import HttpRequest
from torch.nn.functional import rrelu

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

def service_by(request,pk):
    service=Service.objects.get(pk=pk)

    context={
        "service":service
    }
    return render(request,"app/about.html",context)

def mechanic_info(request,mechanic_id):
    mechanic=Mechanic.objects.get(id=mechanic_id)
    context={
        "mechanic":mechanic,
    }
    return render(request,'app/mechanic.html',context)


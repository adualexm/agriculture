from django.shortcuts import render
from .models import Farm



# Create your views here.
def home(request):
    farms = Farm.objects.all()
    return render(request,'home.html',{'farms':farms})
   
def detail(request, farm_id):
    farm = Farm.objects.get(id=farm_id)
    return render(request, 'detail.html', {'farm': farm})

def about(request):
    return render(request,'about.html')

def conatct(request):
    return render(request,'conatct.html')



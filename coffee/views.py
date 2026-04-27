from django.shortcuts import render
from django.http import HttpResponse
from .models import Coffee
from django.shortcuts import redirect


# Create your views here.

def home(request):
    Coffees = Coffee.objects.all()
    return render(request,'home.html',{'coffees':Coffees})
def data(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')
        img = request.FILES.get('img')   # ✅ correct way

        Coffee.objects.create(
            name=name,
            price=price,
            quantity=quantity,
            img=img
        )
        redirect('home.html')

    return render(request, 'data.html')
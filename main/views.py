from django.shortcuts import render

# Create your views here.
def landing(request):
    return render(request, 'landing.html')

def home(request):
    return render(request, 'home.html')

def projects(request):
    return render(request, 'projects.html')

def shop_all(request):
    return render(request, 'shop_all.html')

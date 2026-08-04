from django.shortcuts import render,get_object_or_404,redirect
from .models import Player
from django.contrib.auth.forms import AuthenticationForm,UserCreationForm
from django.contrib.auth import login,logout
# Create your views here.


def home(request):
    q=request.GET.get('q')
    if q:
        play= Player.objects.filter(name__icontains=q)
    else:
        play= Player.objects.all()
    return render(request,"home.html",{'play':play})
def add(request):
    if request.method=="GET":
        return render(request,"add.html")
    else:
        p=Player()
        p.name=request.POST.get("name")
        p.run=request.POST.get("run")
        p.test=request.POST.get("test")
        p.email=request.POST.get("email")
        p.date=request.POST.get("date")
        p.save()
        return redirect('home')
def edit(request,id):
    p=get_object_or_404(Player,pk=id)
    if request.method=="GET":
        return render(request,"edit.html",{'p':p})
    else:
        p.name=request.POST.get("name")
        p.run=request.POST.get("run")
        p.test=request.POST.get("test")
        p.email=request.POST.get("email")
        p.date=request.POST.get("date")
        p.save()
        return redirect('home')
def delete(request,id):
    p=get_object_or_404(Player,pk=id)
    p.delete()
    return redirect("home") 

def details(request,id):
    p=get_object_or_404(Player,pk=id)
    return render(request,"details.html",{"p":p})
def welcome(request):
    return render(request,"welcome.html")

def signup(request):
    if request.method=="POST":
        form=UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login_view")
    else:
        form=UserCreationForm()
    return render(request,"signup.html",{"form":form})
def login_view(request):
    if request.method=="POST":
        form=AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            return redirect("home")
    else:
        form=AuthenticationForm()
    return render(request,"login.html",{"form":form})
def logout_view(request):
    logout(request)
    return render(request,"logout.html")


def custom_404(request,exception):
    return render(request,"404.html",status=404)



          
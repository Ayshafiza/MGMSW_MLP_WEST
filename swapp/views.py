from django.shortcuts import render,HttpResponse,redirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required,user_passes_test
from .models import *
from django.contrib.auth import login,logout,authenticate
from . forms import *
# Create your views here.
def index(request):
    service=Services.objects.all()
    return render(request,'index.html',{'service':service})


def portfolio_details(request,id):
    service=Services.objects.get(id=id)
    extra_images = Serviceimages.objects.filter(service=service)

    return render(request,'portfolio-details.html',{'service':service,'extra_images':extra_images})

def user_login(request):
    if request.method=='POST':
        name=request.POST.get('namee')
        password=request.POST.get('password')
        # if User.objects.filter(username=name,password=password).exists():
        #     user=User.objects.get(username=name,password=password)
        #     login(request,user)
        #     user.save()
        user = authenticate(username=name, password=password)
        
        if user:
            login(request, user)
            if user.is_superuser or user.is_staff:
                return redirect('admin_dashboard')
            return HttpResponse("<script>alert('welcome');window.location='index';</script>")
        return HttpResponse('<script>alert("invalid credentials");window.location="user_login"</script>')
        
    return render(request,'login.html')



def register(request):
    if request.method == 'POST':
        name=request.POST.get('namee')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confpassword')
        email=request.POST.get('email')
        place=request.POST.get('place')
        phone=request.POST.get('phone')
        
        if User.objects.filter(username=name,password=password).exists():
            return HttpResponse("<script>alert('user already exists');window.location='register';</script>")
        if password==confirm_password:
            user=User.objects.create(username=name,password=password,email=email)
            user.save()
            consumer=Consumer.objects.create(
                user=user,
                name=name,
                password=password,
                email=email,
                place=place,
                phone=phone
            )
            consumer.save()
            return HttpResponse("<script>alert('Registered Successfully');window.location='user_login';</script>")

    return render(request,'register.html')

def is_admin(user):
    return user.is_superuser or user.is_staff


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    data = Consumer.objects.all()
    services=Services.objects.all()
    extra_image_form=ServiceImagesForm()
    if request.method=='POST':
        form=Serviceform(request.POST,request.FILES) #service form
        if form.is_valid(): 
            form.save()
            
            return redirect('admin_dashboard')
    else:
        form=Serviceform()  
    return render(request,'admin_dashboard.html',{'data': data,'services':services,'form':form,'extra_image_form': extra_image_form})

def extraimages(request):
    # service=Services.objects.get(id=id)
    if request.method == 'POST':
        extra_image_form=ServiceImagesForm(request.POST,request.FILES)
        if extra_image_form.is_valid():
            # extra_image = extra_image_form.save(commit=False)
            # extra_image.service=service
            extra_image_form.save()
            return redirect('admin_dashboard')
        else:
            extra_image_form=ServiceImagesForm()
    return render(request,'admin_dashboard.html',{'extra_image_form':extra_image_form})                   

def updateservice(request,id):
    service=Services.objects.get(id=id)
    if request.method=="POST":
        name=request.POST.get('name')
        description=request.POST.get('description')
        link=request.POST.get('link')
        service.name=name
        service.description=description
        service.link=link
        service.save()
        return redirect('admin_dashboard')
    return render(request,'update.html',{'service':service})
    
    # service = Services.objects.get(id=id)

    # if request.method == 'POST':
    #     form = Serviceform(request.POST, request.FILES, instance=service)
    #     if form.is_valid():
    #         form.save()
    #         return redirect('admin_dashboard')
    # else:
    #     form = Serviceform(instance=service)  # ✅ Pre-fill form with existing data

    # return render(request, 'update.html', {'form': form})

def delete(request,id):
    service=Services.objects.get(id=id)
    
    service.delete()
    return redirect('admin_dashboard')
    


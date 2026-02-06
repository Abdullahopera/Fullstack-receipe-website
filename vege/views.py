from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from vege.models import*
from django.contrib.auth.decorators import login_required


@login_required(login_url="/login_page/")
def receipe(request):
    if request.method =="POST":
        data=request.POST
        receipe_image=request.FILES.get('receipe_image')
        receipe_name=data.get('receipe_name')
        receipe_description =data.get('receipe_description')
        Receipe.objects.create(
        receipe_image=receipe_image,
        receipe_description=receipe_description,
        receipe_name=receipe_name,)
        return redirect('/receipes/')
    queryset = Receipe.objects.all()
    if request.GET.get('search_re'):
        queryset=queryset.filter(receipe_name__icontains = request.GET.get('search_re'))
    context ={'receipes': queryset}
    return render(request,"receipe.html",context)
@login_required(login_url="/login_page/")
def update_receipe(request,id):
    querryset= Receipe.objects.get(id=id)
    if request.method =="POST":
        data=request.POST
        receipe_image=request.FILES.get('receipe_image')
        receipe_name=data.get('receipe_name')
        receipe_description =data.get('receipe_description')
        querryset.receipe_name=receipe_name
        querryset.receipe_description=receipe_description
        if receipe_image:
            querryset.receipe_image=receipe_image
        querryset.save()
        return redirect('/receipes/')
    context ={ 'receipe':querryset}
    return render(request,'update.html',context)
@login_required(login_url="/login_page/")
def delete_receipe(request,id):
    querryset= Receipe.objects.get(id=id)
    querryset.delete()
    return redirect('/receipes/')
def login_page(request):
    if request.method == 'POST':
        username =request.POST.get('username')
        password = request.POST.get('password')
        if not User.objects.filter(username= username).exists():
            messages.error(request,'Invslid Username')
            return redirect('/login_page/')
        user = authenticate(username= username,password = password)
        if user is None:
            messages.error(request,'Invalid Password')
            return redirect('/login_page/')
        else:
            login(request,user)
            return redirect('/receipes/')

    return render(request,'login.html')
def logout_page(request):
    logout(request)
    return render(request,'login.html')
def register(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = User.objects.filter(username=username)
        if user.exists():
            messages.info(request,'Username already taken')
            return redirect('/register/')
        user = User.objects.create(
            first_name=first_name,
            last_name= last_name,
            username=username
        )
        user.set_password(password)
        user.save()
        messages.info(request,'Account created succesfully')
        return redirect('/register/')
    return render(request,'register.html')
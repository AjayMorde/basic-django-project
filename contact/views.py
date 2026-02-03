from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Contact


# ---------- LOGIN ----------
def login_page(request):
    error = None

    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user_obj = User.objects.get(email=email)
        except User.DoesNotExist:
            return render(request, 'login.html', {'error': 'Invalid email or password'})

        user = authenticate(
            request,
            username=user_obj.username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('/home/')
        else:
            error = "Invalid email or password"

    return render(request, 'login.html', {'error': error})


# ---------- SIGNUP ----------
def signup_page(request):
    error = None

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            error = "Username already exists"
        elif User.objects.filter(email=email).exists():
            error = "Email already registered"
        else:
            User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            return redirect('/login/')   # 👈 IMPORTANT

    return render(request, 'signup.html', {'error': error})


# ---------- LOGOUT ----------
def logout_page(request):
    logout(request)
    return redirect('/login/')


# ---------- PROTECTED PAGES ----------
@login_required(login_url='/login/')
def home(request):
    return render(request, 'home.html')


@login_required(login_url='/login/')
def about(request):
    return render(request, 'about.html')


@login_required(login_url='/login/')
def services(request):
    return render(request, 'services.html')


@login_required(login_url='/login/')
def contact(request):
    if request.method == "POST":
        Contact.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message'),
        )
        return render(request, 'thanks.html')

    return render(request, 'contact.html')
from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_user(request):
    logout(request)
    return redirect('/login/')

from django.shortcuts import render, redirect
from blogs.models import Category, Blogs
from .forms import RegistrationForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib import messages


def home(request):
    categories = Category.objects.all()
    featured_post = Blogs.objects.filter(is_feacherd = True, status = 'published')
    posts = Blogs.objects.filter(is_feacherd = False, status ='published')
    context = {
        'categories': categories,
        'featured_post': featured_post,
        'posts': posts
    }
    return render(request, 'home.html', context)

# Register

def register(request):
    if request.method=="POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('register')
        
    else:    
        form = RegistrationForm()

    context = {
        'form': form
    }
    return render(request, 'register.html', context)


# LOGIN
def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Logged in successfully!")
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


# LOGOUT
def user_logout(request):
    logout(request)
    messages.info(request, "Logged out successfully!")
    return redirect('home')
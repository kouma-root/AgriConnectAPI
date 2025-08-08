from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .forms import CustomerUserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import CustomerUserCreationForm
from django.contrib import messages

# Create your views here.

def register_view(request):
    if request.method == 'POST':
        form = CustomerUserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')
    else:
            form = CustomerUserCreationForm()
    return render(request, 'users/register.html', {'form': form})



def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')  # Still called 'username' in form
        password = request.POST.get('password')
        user = authenticate(request, email=email, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid credentials")
    return render(request, 'users/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard_view(request):
    return render(request, 'users/dashboard.html')
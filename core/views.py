from django.shortcuts import render
from .forms import ApplicationForm
from .forms import ApplicationForm
from django.shortcuts import render, redirect

def home(request):
    return render(request, 'home.html')

def portal(request):
    return render(request, "portal.html")
def universities(request):
    return render(request, 'universities.html')


def course(request):
    return render(request, 'course.html')

def apply(request):
    if request.method == "POST":
        form = ApplicationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('portal')

    else:
        form = ApplicationForm()

    return render(request, 'apply.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        return redirect('portal')

    return render(request, 'login.html')


def signup_view(request):
    if request.method == "POST":
        return redirect('portal')

    return render(request, 'signup.html')

def registration(request):
    return render(request, 'registration.html')
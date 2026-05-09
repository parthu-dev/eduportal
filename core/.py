from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def portal(request):
    return render(request, "portal.html")
def universities(request):
    return render(request, 'universities.html')


def course(request):
    return render(request, 'course.html')
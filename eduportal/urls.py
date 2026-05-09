from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('portal/', views.portal, name='portal'),
    path('universities/', views.universities, name='universities'),
    path('course/', views.course, name='course'),
    path('apply/', views.apply, name='apply'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('registration/', views.registration, name='registration'),
]
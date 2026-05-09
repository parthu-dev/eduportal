from django.contrib import admin
from .models import University, Course, Application

admin.site.register(University)
admin.site.register(Course)
admin.site.register(Application)
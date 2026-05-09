from django.db import models


class University(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name


class Course(models.Model):
    university = models.ForeignKey(
        University,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    eligibility = models.CharField(max_length=100)
    fees = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    

class Application(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    course = models.CharField(max_length=100)

    def __str__(self):
        return self.name
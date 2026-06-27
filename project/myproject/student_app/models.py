from django.db import models

# Create your models here.
class Student(models.Model):

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    COURSE_CHOICES = [
        ('BCA', 'BCA'),
        ('B.Tech', 'B.Tech'),
        ('B.Sc', 'B.Sc'),
        ('MCA', 'MCA'),
        ('M.Tech', 'M.Tech'),
    ]

    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    course = models.CharField(max_length=20, choices=COURSE_CHOICES)

    def __str__(self):
        return self.full_name
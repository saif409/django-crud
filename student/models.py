from django.db import models
from django.contrib.auth.models import User

# Create your models here.

ROLE_CHOICES = (
    (1, 'Admin'),
    (2, 'Student'),
    (3, 'HR'),
    (4, 'Employee'),
)


class Students(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='user_info')
    email = models.EmailField(null=True, blank=True)
    profile_picture = models.ImageField(null=True)
    student_id = models.IntegerField()
    address = models.TextField(max_length=300, blank=True)
    phone = models.CharField(max_length=11, blank=False)
    university_name = models.CharField(max_length=200)
    bio = models.CharField(max_length=500, null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_approved = models.BooleanField(default=False)
    role = models.IntegerField(choices=ROLE_CHOICES, null=True)
    is_delete = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username
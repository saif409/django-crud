"""
URL configuration for crud project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.user_login, name='user_login'),
    path('logout/', views.user_logout, name='logout'),
    path('add-new-student/', views.AddNewStudent.as_view(), name='add_new_student'),
    path('student-profile/<int:id>/', views.StudentProfileView.as_view(), name="student_profile"),
    path('profile/', views.ProfileView.as_view(), name="profile"),
    path('student-remove/<int:id>/', views.student_remove, name="student_remove"),
    path('home/', views.AdminHome.as_view(), name="home"),
    path('student-list/', views.StudentList.as_view(), name="student_list"),
]

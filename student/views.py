from django.shortcuts import render
from datetime import datetime, timedelta
from django.utils.decorators import method_decorator
from django.shortcuts import render, redirect, HttpResponse, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.shortcuts import render, redirect
from django.views import View
from.models import Students




# Create your views here.

class AdminHome(View):
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        student_obj= Students.objects.all()[::-1]
        total_admin =Students.objects.all().filter(role=1).count()
        total_student = Students.objects.all().filter(role=2).count()
        total_hr =Students.objects.all().filter(role=3).count()
        total_employee =Students.objects.all().filter(role=4).count()
        context = {
            "student_obj":student_obj,
            "total_student":total_student,
            "total_admin":total_admin,
            "total_hr":total_hr,
            "total_employee":total_employee,
        }
        return render(request, 'admin_home.html', context)

class StudentList(View):
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        student_obj = Students.objects.all().filter(is_delete=False)[::-1]

        context = {
            "student_obj": student_obj
        }
        return render(request, 'students/student-list.html', context)




def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')
    else:
        if request.method == "POST":
            user = request.POST.get('user', )
            password = request.POST.get('pass', )
            auth = authenticate(request, username=user, password=password)
            if auth is not None:
                login(request, auth)
                obj_users = request.user
                if (obj_users.user_info.is_delete == True):
                    logout(request)
                    return redirect('user_login')
                    messages.add_message(request, messages.ERROR, 'Your ID is deactivate, please contact with admin section')
                else:
                    return redirect('home')
            else:
                messages.add_message(request, messages.ERROR, 'Username or password mismatch!')
        return render(request, "login.html")



def user_logout(request):
    logout(request)
    return redirect('user_login')


class AddNewStudent(View):
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):

        context = {

            "isact_employeelist": "active"
        }
        return render(request, "students/create_new_students.html", context)

    def post(self, request):
        fname = request.POST.get('fname', )
        lname = request.POST.get('lname', )
        uname = request.POST.get('uname')
        password = request.POST.get('password', )
        student_id = request.POST.get("student_id")
        email = request.POST.get("email")
        address = request.POST.get("address")
        profile_picture = request.FILES.get("profile_picture")
        university_name = request.POST.get("university_name")
        phone = request.POST.get("phone")
        role = request.POST.get("role")
        bio = request.POST.get("bio")
        user = User.objects.filter(username=uname)
        if user:
            messages.success(request, "Username Already Exist")
            return redirect('student_list')
        else:
            auth_info = {
                'first_name': fname,
                'last_name': lname,
                'username': uname,
                'password': make_password(password),
            }
            user = User(**auth_info)
            user.save()
        user_obj = Students(user=user, profile_picture=profile_picture, email=email, phone=phone,
                            university_name=university_name, bio=bio, role=role,student_id=student_id, address=address)
        user_obj.save()
        messages.success(request, "Student Create Successfully !!")
        return redirect('student_list')

def student_remove(request, id):
    obj = get_object_or_404(Students, id=id)
    obj.is_delete = True
    obj.save()
    messages.success(request, "Student Delete Successfully")
    return redirect('student_list')

class StudentProfileView(View):
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def get(self, request, id):
        obj = get_object_or_404(Students, id=id)

        context = {
            "student": obj,
            "isact_employeelist": "active",

        }
        return render(request, "students/student_profile.html", context)

    def post(self, request, id):
        obj = get_object_or_404(Students, id=id)

        obj.user.user_info.user.first_name = request.POST.get("fname")
        obj.user.last_name = request.POST.get("lname")
        obj.user.username = request.POST.get("uname")
        if request.FILES.get("file_upload"):
            obj.profile_picture = request.FILES.get("profile_picture")
        obj.student_id = request.POST.get("student_id")
        obj.email = request.POST.get("email")
        obj.address = request.POST.get("address")
        obj.university_name = request.POST.get("university_name")
        obj.phone = request.POST.get("phone")
        obj.role = request.POST.get("role")
        obj.save()
        messages.success(request, "Students Profile Update Successfully !!")
        return redirect('student_profile', id=id)


class ProfileView(View):
    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        obj = User.objects.get(id=request.user.id)

        context = {
            "isact_profile": "active",
            "obj": obj,
        }
        return render(request, "students/user-profile.html", context)
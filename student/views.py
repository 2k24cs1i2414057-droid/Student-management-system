from django.shortcuts import render ,redirect
from .models import Student
# Create your views here.

def Student_home(request):


    student_data= Student.objects.all()

    

    #print(student_data)   

    data={
        "student_data":student_data,
        "age":20
    }


    return render(request , "student/student.html", data)


def add_student(request):

    if request.method =="POST":
        Student_name = request.POST.get("input_name")
        Student_email = request.POST.get("input_email")
        Student_phone_number = request.POST.get("input_phone_number")


        Student.objects.create(
            name= Student_name,
            email= Student_email,
            phone_number= Student_phone_number
        )

        return redirect("/student/std/")



    return render(request,"student/student/add_student.html")


def cancel(request):
    return redirect("/student/std/")


def delete_student(request,id):
    my_student = Student.objects.get(id=id)

    my_student.delete()

    return redirect("/student/std/")


def update_student(request,id):

    student = Student.objects.get(id =id)


    if request.method =="POST":
        student.name = request.POST.get("name")
        student.email = request.POST.get("email")
        student.phone_number = request.POST.get("phone_number")

        student.save()

        return redirect("/student/std/")

    parameters ={
        "student": student
    }



    return render(request , "student/student/update_student.html" , parameters)
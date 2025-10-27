import profile
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from django.contrib.auth.hashers import make_password
import random
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User, Group
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from django.db import connection
from datetime import datetime



# Create your views here.
from django.views.decorators.csrf import csrf_exempt

from myapp.models import Department, Course, Student, Complaint, Hod, Staff

def login_get(request):
    # return render(request,"login intex.html")
    return render(request,"new_login_index.html")

def login_post(request):
    username=request.POST['username']
    password=request.POST['password']
    log=authenticate(request,username=username,password=password)
    if log is not None:
        print("kkkkkkkkkkkkkkkkk")
        login(request,log)
        if log.groups.filter(name='Admin'):
            return redirect('/myapp/adminhome/')

        elif log.groups.filter(name='Hod'):
           return redirect('/myapp/addhome/')
        elif log.groups.filter(name='Staff'):
           return redirect('/myapp/staffhome/')


        else:
            messages.warning (request,'invalied user')
            return redirect('/myapp/login_get/')

    else:
        messages.warning(request,'usernot found')
        return redirect('/myapp/login_get/')

def log_out(request):
    logout(request)
    messages.success(request,'logout successfully')
    return redirect('/myapp/login_get/')

def adminhome(request):
    # return render(request, 'admin/home_index.html')
    return render(request, 'admin/admin_home.html')


@login_required(login_url='/myapp/login_get/')
def add_department(request):
    return render(request,'admin/add department.html')
@login_required(login_url='/myapp/login_get/')
def add_department_post(request):
    departmentname=request.POST['departmentname']
    data=Department()
    data.department_name=departmentname
    data.save()
    messages.success(request,'Added successfully')
    return redirect('/myapp/view_department/#abc')

@login_required(login_url='/myapp/login_get/')
def view_department(request):
    data=Department.objects.all()
    return render(request,'admin/view_department.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def edit_department(request,id):
    data = Department.objects.get(id=id)
    return render(request,'admin/edit department.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def edit_department_post(request):
    departmentname=request.POST['departmentname']
    id=request.POST['id']
    data=Department.objects.get(id=id)
    data.department_name=departmentname
    data.save()
    return redirect('/myapp/view_department/#abc')

@login_required(login_url='/myapp/login_get/')
def delete_department(request,id):
    Department.objects.filter(id=id).delete()
    return redirect('/myapp/view_department/#abc')

@login_required(login_url='/myapp/login_get/')
def addcourse(request):
    data=Department.objects.all()
    return render(request,'admin/add course.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def addcourse_post(request):
    coursename=request.POST['coursename']
    semestername=request.POST['semestername']
    departmentname=request.POST['departmentname']
    data=Course()
    data.course_name=coursename
    data.semester=semestername
    data.DEPARTMENT=Department.objects.get(id=departmentname)
    data.save()
    messages.success(request,'Added successfully')
    return redirect('/myapp/view_course/#abc')

@login_required(login_url='/myapp/login_get/')
def add_student(request):
    data=Course.objects.all()
    return render(request,'admin/add student.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def add_student_post(request):
    name=request.POST['name']
    emailname=request.POST['emailname']
    coursename=request.POST['course']
    gendername=request.POST['gendername']
    photoname=request.FILES['photoname']
    phone=request.POST['phonename']

    fs=FileSystemStorage()
    from datetime import datetime
    date=datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
    fs.save(date,photoname)
    path=fs.url(date)

    import random
    new_pass = random.randint(00000, 99999)
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login("leagaladvisorteam@gmail.com", " eugnxtyylwtqwlav")  # App Password
    to = emailname
    subject = "Test Email"
    body = "Your new password is " + str(new_pass)
    msg = f"Subject: {subject}\n\n{body}"
    server.sendmail("s@gmail.com", to, msg)  # Disconnect from the server
    server.quit()

    s=User.objects.create_user(username=emailname,password=str(new_pass))
    s.groups.add(Group.objects.get(name="student"))
    s.save()

    data=Student()
    data.name=name
    data.email=emailname
    data.phone=phone
    data.COURSE=Course.objects.get(id=coursename)
    data.gender=gendername
    data.photo=path
    data.USER=s
    data.save()
    messages.success(request, 'Added successfully')
    return redirect('/myapp/views_students/#abc')


@login_required(login_url='/myapp/login_get/')
def Change_Password(request):
    return render(request,'admin/Change Password.html')

@login_required(login_url='/myapp/login_get/')
def Change_Password_post(request):
    currentpassword=request.POST['currentpasswordname']
    newpasswordname=request.POST['newpasswordname']
    conformpasswordname=request.POST['conformpasswordname']
    user=request.user
    if not user.check_password(currentpassword):
        messages.error(request,'invalid error')
        return redirect('/myapp/Change_Password/#abc')
    elif newpasswordname==conformpasswordname:
        user.set_password(conformpasswordname)
        user.save()
        return redirect('/myapp/login_get/')
    else:
        messages.error(request,'invalid error')
        return redirect('/myapp/login_get/')


@login_required(login_url='/myapp/login_get/')
def Add_HOD(request):
    data=Department.objects.all()
    return render(request,'admin/add hod.html',{'data':data})
@login_required(login_url='/myapp/login_get/')
def Add_HOD_post(request):
    name=request.POST['name']
    departmentname=request.POST['department']
    emailname=request.POST['email']
    phonename=request.POST['phonename']
    photoname=request.FILES['photoname']

    fs=FileSystemStorage()
    from datetime import datetime
    date=datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
    fs.save(date,photoname)
    path=fs.url(date)

    import random
    new_pass = random.randint(00000, 99999)
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login("leagaladvisorteam@gmail.com", " eugnxtyylwtqwlav")  # App Password
    to = emailname
    subject = "Test Email"
    body = "Your new password is " + str(new_pass)
    msg = f"Subject: {subject}\n\n{body}"
    server.sendmail("s@gmail.com", to, msg)  # Disconnect from the server
    server.quit()

    s=User.objects.create_user(username=emailname,password=str(new_pass))
    s.groups.add(Group.objects.get(name="hod"))
    s.save()

    data=Hod()
    data.name=name
    data.department_name=departmentname
    data.email=emailname
    data.phone=phonename
    data.DEPARTMENT=Department.objects.get(id=departmentname)
    data.photo=path
    data.USER=s
    data.save()
    messages.success(request,'Added successfully')
    return redirect('/myapp/view_hod/#abc')

@login_required(login_url='/myapp/login_get/')
def view_staff(request):
    data = Staff.objects.all()
    return render(request, 'admin/view_staff.html', {'data': data})


@login_required(login_url='/myapp/login_get/')
def edit_staff(request,id):
    data = Staff.objects.get(id=id)
    data1=Department.objects.all()
    return render(request, 'admin/edit staff.html',{'data': data,'data1':data1})

@login_required(login_url='/myapp/login_get/')
def edit_staff_post(request):
    name=request.POST['name']
    emailname=request.POST['email']
    phonename=request.POST['phonename']
    id=request.POST['id']
    department=request.POST['department']


    data = Staff.objects.get(id=id)
    if 'photoname' in request.FILES:
        photoname = request.FILES['photoname']
        if photoname !="":
            fs = FileSystemStorage()
            from datetime import datetime
            date = datetime.now().strftime("%Y%m%d-%H%M%S") + ".jpg"
            fs.save(date, photoname)
            path = fs.url(date)
            data.photo = path

    data.name = name
    data.email = emailname
    data.phone = phonename
    data.DEPARTMENT = Department.objects.get(id=department)
    data.save()
    return redirect('/myapp/view_staff/#abc')


@login_required(login_url='/myapp/login_get/')
def view_course(request):
    data=Course.objects.all()
    return render(request,'admin/view course.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def views_students(request):
    data=Student.objects.all()
    return render(request,'admin/view students.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def delete_student(request,id):
    Student.objects.filter(USER_id=id).delete()
    User.objects.filter(id=id).delete()
    return redirect('/myapp/views_students/#abc')

@login_required(login_url='/myapp/login_get/')
def delete_staff(request,id):
    Staff.objects.filter(USER_id=id).delete()
    User.objects.filter(id=id).delete()
    return redirect('/myapp/views_students/#abc')


@login_required(login_url='/myapp/login_get/')
def edit_student(request,id):
    data = Student.objects.get(id=id)
    data1=Course.objects.all()
    return render(request, 'admin/edit student.html',{'data': data,'data1':data1})

@login_required(login_url='/myapp/login_get/')
def edit_student_post(request):
    name=request.POST['name']
    emailname=request.POST['email']
    phonename=request.POST['phonename']
    Gendername=request.POST['gendername']
    id=request.POST['id']
    course=request.POST['course']


    data = Student.objects.get(id=id)
    if 'photoname' in request.FILES:
        photoname = request.FILES['photoname']
        if photoname !="":
            fs = FileSystemStorage()
            from datetime import datetime
            date = datetime.now().strftime("%Y%m%d-%H%M%S") + ".jpg"
            fs.save(date, photoname)
            path = fs.url(date)
            data.photo = path

    data.name = name
    data.email = emailname
    data.phone = phonename
    data.Gender=Gendername
    data.COURSE = Course.objects.get(id=course)
    data.save()
    return redirect('/myapp/views_students/#abc')

@login_required(login_url='/myapp/login_get/')
def Edit_course(request,id):
    data=Course.objects.get(id=id)
    data1=Department.objects.all()
    return render(request,'admin/Edit course.html',{'data':data,'data1':data1})

@login_required(login_url='/myapp/login_get/')
def Edit_course_post(request):
    coursename=request.POST['coursename']
    semestername=request.POST['semestername']
    departmentname=request.POST['departmentname']
    id=request.POST['id']
    data=Course.objects.get(id=id)
    data.course_name = coursename
    data.semester = semestername
    data.DEPARTMENT = Department.objects.get(id=departmentname)
    data.save()
    return redirect('/myapp/view_course/#abc')

@login_required(login_url='/myapp/login_get/')
def delete_course(request,id):
    Course.objects.filter(id=id).delete()
    return redirect('/myapp/view_course/#abc')

@login_required(login_url='/myapp/login_get/')
def view_hod(request):
    data=Hod.objects.all()
    return render(request,'admin/view hod.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def Edit_hod(request,id):
    data=Hod.objects.get(id=id)
    data1=Department.objects.all()
    return render(request,'admin/Edit hod.html',{'data':data,'data1':data1})

@login_required(login_url='/myapp/login_get/')
def Edit_hod_post(request):
    name=request.POST['name']
    emailname=request.POST['email']
    phonename = request.POST['phonename']
    id = request.POST['id']
    data=Hod.objects.get(id=id)

    if 'photoname' in request.FILES:
        photoname = request.FILES['photoname']
        fs=FileSystemStorage()
        from datetime import datetime
        date=datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
        fs.save(date,photoname)
        path=fs.url(date)
        data.photo = path
        data.save()


    data.name=name
    data.email=emailname
    data.phone=phonename
    data.save()
    messages.success(request,'Added successfully')
    return redirect('/myapp/view_hod/#abc')

@login_required(login_url='/myapp/login_get/')
def delete_hod(request,id):
    Hod.objects.filter(USER_id=id).delete()
    User.objects.filter(id=id).delete()
    return redirect('/myapp/view_hod/#abc')

from django.contrib.auth.decorators import login_required
from django.db import connection
from django.shortcuts import render
from myapp.models import Complaint

AES_KEY = "mysecretkey"  # Use environment variable in production

@login_required(login_url='/myapp/login_get/')
def view_anonymous_complaints(request):
    decrypted_complaints = []

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT 
                c.id,
                c.date,
                CAST(AES_DECRYPT(UNHEX(c.complaint), %s) AS CHAR) AS complaint_text,
                CAST(AES_DECRYPT(UNHEX(c.reply), %s) AS CHAR) AS aa,
                c.status,
                s.name AS student_name
            FROM myapp_complaint c
            JOIN myapp_student s ON c.STUDENT_id = s.id
            ORDER BY c.date DESC
        """, [AES_KEY,AES_KEY])

        rows = cursor.fetchall()
        for row in rows:
            decrypted_complaints.append({
                'id': row[0],
                'date': row[1].strftime('%Y-%m-%d'),
                'complaint': row[2],
                'reply': row[3] or "",
                'status': row[4],
                'student': row[5],
            })

    return render(
        request, 
        'admin/view anonymous complaints.html', 
        {'data': decrypted_complaints}
    )



@login_required(login_url='/myapp/login_get/')
def Send_Reply(request,id):
    return render(request,'admin/sendreply.html',{'id':id})
def Send_Reply_post(request):
    reply=request.POST['reply']
    id=request.POST['id']

    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT HEX(AES_ENCRYPT(%s, %s))",
            [reply, AES_KEY]
        )
        encreply = cursor.fetchone()[0]  # returns bytes

        Complaint.objects.filter(id=id).update(reply=encreply,status='replied')
    return redirect('/myapp/view_anonymous_complaints/#abc')




#============Hod========================

@login_required(login_url='/myapp/login_get/')
def hodchange_password(request):
    return render(request,'hod/Change Password.html')

@login_required(login_url='/myapp/login_get/')
def hodChange_Password_post(request):
    currentpassword=request.POST['CurrentPasswordname']
    newpasswordname=request.POST['newpasswordname']
    conformpasswordname=request.POST['conformpasswordname']
    user=request.user
    if not user.check_password(currentpassword):
        messages.error(request,'invalid error')
        return redirect('/myapp/Change Password/')
    elif newpasswordname==conformpasswordname:
        user.set_password(conformpasswordname)
        user.save()
        return redirect('/myapp/login_get/')
    else:
        messages.error(request,'invalid error')
        return redirect('/myapp/login_get/')

@login_required(login_url='/myapp/login_get/')
def hodviews_students(request):
    data = Student.objects.all()
    return render(request, 'Hod/view student.hod.html',{'data': data})

def addhome(request):
    # return render(request, 'hod/home_index.html')
    return render(request, 'hod/hod_home.html')

@login_required(login_url='/myapp/login_get/')
def hodview_profile(request):
    user = request.user
    data= Hod.objects.get(USER=user)
    return render(request, 'Hod/view profile.html',{'data': data})
# def hodview_profile_post(request):

@login_required(login_url='/myapp/login_get/')
def view_student(request):
    data=Student.objects.all()
    return render(request,'Hod/view student.hod.html',{'data':data})


from django.contrib.auth.decorators import login_required
from django.db import connection
from django.shortcuts import render
from myapp.models import Complaint

AES_KEY = "mysecretkey"  # use environment variable in production

@login_required(login_url='/myapp/login_get/')
def hod_viewcomplaint(request):
    decrypted_complaints = []

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT 
                c.id,
                c.date,
                CAST(AES_DECRYPT(UNHEX(c.complaint), %s) AS CHAR) AS complaint_text,
                CAST(AES_DECRYPT(UNHEX(c.reply), %s) AS CHAR) AS reply_text,
                c.status,
                s.name AS student_name
            FROM myapp_complaint c
            JOIN myapp_student s ON c.STUDENT_id = s.id
            ORDER BY c.date DESC
        """, [AES_KEY,AES_KEY])

        rows = cursor.fetchall()
        for row in rows:
            decrypted_complaints.append({
                'id': row[0],
                'date': row[1].strftime('%Y-%m-%d'),
                'complaint': row[2] or "",
                'reply': row[3] or "",
                'status': row[4],
                'student': row[5],
            })

    return render(request, 'Hod/view complaint.html', {'data': decrypted_complaints})


@login_required(login_url='/myapp/login_get/')
def sendreplyhod(request,id):
    return render(request,'Hod/send reply.html',{'id':id})

@login_required(login_url='/myapp/login_get/')
def sendreplyhod_post(request):
    reply=request.POST['replyname']
    id=request.POST['id']
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT HEX(AES_ENCRYPT(%s, %s))",
            [reply, AES_KEY]
        )
        encreply = cursor.fetchone()[0]  # returns bytes

        Complaint.objects.filter(id=id).update(reply=encreply,status='replied')
    return redirect('/myapp/hod_viewcomplaint/#abc')



#Staff----------------------------------

def staffhome(request):
    return render(request,'staff/staff_home.html')

@login_required(login_url='/myapp/login_get/')
def staffchange_password(request):
    return render(request,'staff/change password.html')

@login_required(login_url='/myapp/login_get/')
def staffChange_Password_post(request):
    currentpassword=request.POST['CurrentPasswordname']
    newpasswordname=request.POST['newpasswordname']
    conformpasswordname=request.POST['conformpasswordname']
    user=request.user
    if not user.check_password(currentpassword):
        messages.error(request,'invalid error')
        return redirect('/myapp/Change Password/#abc')
    elif newpasswordname==conformpasswordname:
        user.set_password(conformpasswordname)
        user.save()
        return redirect('/myapp/login_get/')
    else:
        messages.error(request,'invalid error')
        return redirect('/myapp/login_get/')

@login_required(login_url='/myapp/login_get/')
def Add_staff(request):
    data=Department.objects.all()
    return render(request,'admin/add staff.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def Add_staff_post(request):
    name=request.POST['name']
    departmentname=request.POST['department']
    emailname=request.POST['email']
    phonename=request.POST['phonename']
    photoname=request.FILES['photoname']

    fs=FileSystemStorage()
    from datetime import datetime
    date=datetime.now().strftime("%Y%m%d-%H%M%S")+".jpg"
    fs.save(date,photoname)
    path=fs.url(date)

    import random
    new_pass = random.randint(00000, 99999)
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login("leagaladvisorteam@gmail.com", " eugnxtyylwtqwlav")  # App Password
    to = emailname
    subject = "Test Email"
    body = "Your new password is " + str(new_pass)
    msg = f"Subject: {subject}\n\n{body}"
    server.sendmail("s@gmail.com", to, msg)  # Disconnect from the server
    server.quit()

    s=User.objects.create_user(username=emailname,password=str(new_pass))
    s.groups.add(Group.objects.get(name="staff"))
    s.save()

    data=Staff()
    data.name=name
    data.department_name=departmentname
    data.email=emailname
    data.phone=phonename
    data.DEPARTMENT=Department.objects.get(id=departmentname)
    data.photo=path
    data.USER=s
    data.save()
    messages.success(request,'Added successfully')
    return redirect('/myapp/view_staff/#abc')

@login_required(login_url='/myapp/login_get/')
def staff_view_profile(request):
    data =Staff.objects.get(USER_id=request.user.id)
    return render(request,'staff/view profile.html', {'data': data})


from django.contrib.auth.decorators import login_required
from django.db import connection
from django.shortcuts import render
from myapp.models import Complaint

AES_KEY = "mysecretkey"  # use environment variable in production

@login_required(login_url='/myapp/login_get/')
def staff_view_complaint(request):
    decrypted_complaints = []

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT 
                c.id,
                c.date,
                CAST(AES_DECRYPT(UNHEX(c.complaint), %s) AS CHAR) AS complaint_text,
                CAST(AES_DECRYPT(UNHEX(c.reply), %s) AS CHAR) AS reply_text,
                c.status,
                s.name AS student_name
            FROM myapp_complaint c
            JOIN myapp_student s ON c.STUDENT_id = s.id
            ORDER BY c.date DESC
        """, [AES_KEY, AES_KEY])

        rows = cursor.fetchall()
        for row in rows:
            decrypted_complaints.append({
                'id': row[0],
                'date': row[1].strftime('%Y-%m-%d'),
                'complaint': row[2] or "",
                'reply': row[3] or "",
                'status': row[4],
                'student': row[5],
            })

    return render(request, 'staff/view complaint.html', {'data': decrypted_complaints})



@login_required(login_url='/myapp/login_get/')
def sendreplystaff(request,id):
    return render(request,'staff/send reply.html',{'id':id})

@login_required(login_url='/myapp/login_get/')
def sendreplystaff_post(request):
    reply=request.POST['replyname']
    id=request.POST['id']
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT HEX(AES_ENCRYPT(%s, %s))",
            [reply, AES_KEY]
        )
        encreply = cursor.fetchone()[0]  # returns bytes

        Complaint.objects.filter(id=id).update(reply=encreply,status='replied')
    return redirect('/myapp/staff_view_complaint/#abc')




@login_required(login_url='/myapp/login_get/')
def staff_view_student(request):
    data =Student.objects.all()
    return render(request,'staff/view student.html', {'data': data})



#========User==================
@csrf_exempt
def andlogin_post(request):
    username=request.POST['Username']
    print(username)
    password=request.POST['Password']
    log=authenticate(request,username=username,password=password)
    if log is not None:
        login(request,log)
        if log.groups.filter(name='student'):
            return JsonResponse({"status":'ok','lid':str(log.id)})
        else:
            return JsonResponse({"status":'no'})
    else:
        return JsonResponse({"status":'no'})



@csrf_exempt
def andview_profile(request):
    lid = request.POST['lid']
    data= Student.objects.get(USER=lid)
    return JsonResponse({"status":'ok','name':data.name,'email':data.email,'gender':data.gender,'photo':data.photo,'phone':data.phone})


@csrf_exempt
def view_profile(request):
    lid = request.POST['lid']
    data= Student.objects.get(USER=lid)
    return JsonResponse({"status":'ok','name':data.name,'photo':data.photo})


@csrf_exempt
def andchange_password(request):
    currentpassword = request.POST['cpassword']
    newpasswordname = request.POST['Npassword']
    conformpasswordname = request.POST['Cpassword']
    lid=request.POST['lid']
    user=User.objects.get(id=lid)
    if not user.check_password(currentpassword):
        return JsonResponse({"status":'no'})
    elif newpasswordname == conformpasswordname:
        user.set_password(conformpasswordname)
        user.save()
        return JsonResponse({"status":'ok'})

    else:
        return JsonResponse({"status":'no'})



AES_KEY = "mysecretkey"  # store in env variable in production
@csrf_exempt
def andsend_complaint(request):
    lid = request.POST['lid']
    complaint_text = request.POST['complaint']

    student = Student.objects.get(USER_id=lid)
    
    # Encrypt complaint using MySQL AES_ENCRYPT
    # encrypted_complaint = None
    # with connection.cursor() as cursor:
    #     cursor.execute(
    #         "SELECT AES_ENCRYPT(%s, %s)",
    #         [complaint_text, AES_KEY]
    #     )
    #     encrypted_complaint = cursor.fetchone()[0]  # returns bytes

    # Save complaint
    c = Complaint()
    c.date = datetime.now().date()
    c.complaint = complaint_text
    c.reply = 'pending'
    c.status = 'pending'
    c.STUDENT = student
    c.save()

    return JsonResponse({"status": 'ok'})





from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import connection

AES_KEY = "mysecretkey"  # Replace with your actual AES key

@csrf_exempt
def andview_reply_status(request):
    lid = request.POST.get('lid')
    o=Student.objects.get(USER=lid)
    if not lid:
        return JsonResponse({"status": "error", "message": "lid not provided"})

    results = []

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT 
                id,
                date,
                CAST(AES_DECRYPT(UNHEX(complaint), %s) AS CHAR) AS complaint_text,
                CAST(AES_DECRYPT(UNHEX(reply), %s) AS CHAR) AS reply_text,
                status
            FROM myapp_complaint
            WHERE student_id = %s
            ORDER BY date DESC
        """, [AES_KEY,AES_KEY, o.id])

        rows = cursor.fetchall()
        print(rows)
        for row in rows:
            results.append({
                'id': row[0],
                'date': row[1].strftime('%Y-%m-%d'),
                'complaint': row[2],
                'reply': row[3] or "",
                'status': row[4],
            })
        print(results)

    return JsonResponse({"status": "ok", "data": results})



# user=User.objects.get(username="shifa1@gmail.com")
# user.set_password(1234)
# user.save()



def forget_password_get(request):
    return render(request,'forget password.html')

def forget_password_post(request):
    email = request.POST['email']

    if User.objects.filter(username=email).exists():

        import random
        new_pass = random.randint(00000, 99999)
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login("leagaladvisorteam@gmail.com", " eugnxtyylwtqwlav")  # App Password
        to = email
        subject = "Test Email"
        body = "Your new password is " + str(new_pass)
        msg = f"Subject: {subject}\n\n{body}"
        server.sendmail("s@gmail.com", to, msg)  # Disconnect from the server
        server.quit()

        user = User.objects.get(username=email)
        user.set_password(str(new_pass))
        user.save()

        return redirect('/myapp/login_get/')
    else:
        messages.warning(request, 'Email not  exists')
        return redirect('/myapp/forget_password_get/')


def android_forget_password_post(request):
    email = request.POST.get('email')
    if not email:
        return JsonResponse({'status': 'error', 'message': 'Email is required'})

    try:
        user = User.objects.get(username=email)
        print(email)

        # Generate new password
        new_pass = str(random.randint(1000, 9999))
        user.password = make_password(str(new_pass))
        user.save()

        # Email configuration
        smtp_server = "smtp.gmail.com"
        smtp_port = 587
        sender_email = "trainingstarted@gmail.com"
        app_password = "nlxasujxgazlbmgz"

        subject = "Your New Password"
        body = f"Your new password is: {new_pass}"
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = email
        message["Subject"] = subject
        message.attach(MIMEText(body, "plain"))

        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(message)
        server.quit()

        return JsonResponse({'status': 'ok', 'message': 'Password sent to your email'})

    except User.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'Email not found'})

    except Exception as e:
        return JsonResponse({'status': 'error', 'message': f'Email send error: {str(e)}'})
"""clarion URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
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

from myapp import views

urlpatterns = [
    path('login_get/',views.login_get),
    path('log_out/',views.log_out),

    path('add_department/',views.add_department),
    path('add_department_post/',views.add_department_post),
    path('view_department/',views.view_department),
    path('delete_department/<id>',views.delete_department),

    path('adminhome/',views.adminhome),
    path('login_post/',views.login_post),
    path('edit_department/<id>',views.edit_department),
    path('edit_department_post/',views.edit_department_post),
    path('addcourse/',views.addcourse),
    path('addcourse_post/',views.addcourse_post),
    path('Change_Password/',views.Change_Password),
    path('Change_Password_post/',views.Change_Password_post),
    path('Add_HOD/',views.Add_HOD),
    path('Add_HOD_post/',views.Add_HOD_post),
    path('view_course/',views. view_course),
    path('Edit_course_post/',views.Edit_course_post),
    path('delete_course/<id>',views.delete_course),
    path('views_students/',views.views_students),
    path('views_students_post/',views.views_students),
    path('delete_student/<id>',views.delete_student),
    path('edit_student_post/', views.edit_student_post),
    path('edit_student/<id>', views.edit_student),




    path('Edit_course/<id>',views.Edit_course),
    path('view_hod/',views.view_hod),
    path('delete_hod/<id>',views.delete_hod),

    path('Edit_hod/<id>',views.Edit_hod),
    path('Edit_hod_post/', views.Edit_hod_post),

    path('view_anonymous_complaints/',views.view_anonymous_complaints),
    path('sendreply/<id>',views.Send_Reply),
    path('Send_Reply_post/', views.Send_Reply_post),
    path('add_student/',views.add_student),
    path('add_student_post/',views.add_student_post),
    path('addhome/',views.addhome),

    path('hodChange_Password/', views.hodchange_password),
    path('hodChange_Password_post/', views.hodChange_Password_post),
    path('hodview_profile/',views.hodview_profile),
    path('view_student/',views.view_student),
    path('hod_viewcomplaint/',views.hod_viewcomplaint),
    path('sendreplyhod/<id>', views.sendreplyhod),
    path('sendreplyhod_post/', views.sendreplyhod_post),

    path('edit_staff/', views.edit_staff),
    path('edit_staff_post/', views.edit_staff_post),


    #############

    path('staffhome/', views.staffhome),
    path('staffchange_password/', views.staffchange_password),
    path('staffChange_Password_post/', views.staffChange_Password_post),

    path('Add_staff/', views.Add_staff),
    path('Add_staff_post/', views.Add_staff_post),
    path('view_staff/', views.view_staff),
    path('staff_view_profile/',views.staff_view_profile),
    # path('staff_view_profile_post/',views.staff_view_profile_post),
    path('staff_view_complaint/',views.staff_view_complaint),
    path('staff_view_student/',views.staff_view_student),
    path('sendreplystaff/<id>', views.sendreplystaff),
    path('sendreplystaff_post/',views.sendreplystaff_post),



    #==========student

    path('andview_profile/',views.andview_profile),
    path('view_profile/',views.view_profile),
    path('andchange_password/',views.andchange_password),
    path('andsend_complaint/',views.andsend_complaint),
    path('andview_reply_status/',views.andview_reply_status),
    path('andlogin_post/',views.andlogin_post),
    path('android_forget_password_post/',views.android_forget_password_post),

    path('forget_password_get/', views.forget_password_get),
    path('forget_password_post/', views.forget_password_post),

]

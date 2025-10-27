from django.db import models
from django.contrib.auth.models import User


class Department(models.Model):
    department_name=models.CharField(max_length=100)

class Hod(models.Model):
    name = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    phone = models.CharField(max_length=20)
    photo = models.CharField(max_length=500)
    USER = models.OneToOneField(User, on_delete=models.CASCADE)
    DEPARTMENT = models.ForeignKey(Department, on_delete=models.CASCADE)


class Course (models.Model):
    course_name=models.CharField(max_length=50)
    semester=models.CharField(max_length=50)
    DEPARTMENT = models.ForeignKey(Department, on_delete=models.CASCADE)


class Student (models.Model):
    name=models.CharField(max_length=50)
    email=models.CharField(max_length=50)
    gender=models.CharField(max_length=50)
    photo=models.CharField(max_length=50)
    phone=models.CharField(max_length=20 ,default='')
    USER = models.OneToOneField(User,on_delete=models.CASCADE)
    COURSE=models.ForeignKey(Course,on_delete=models.CASCADE)


# class Complaint (models.Model):
#     date=models.DateField()
#     complaint=models.CharField(max_length=1000)
#     reply=models.CharField(max_length=1000)
#     status=models.CharField(max_length=100)
#     STUDENT=models.ForeignKey(Student,on_delete=models.CASCADE)

class Staff (models.Model):
    name = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    phone = models.CharField(max_length=20)
    photo = models.CharField(max_length=500)
    USER = models.OneToOneField(User, on_delete=models.CASCADE)
    DEPARTMENT = models.ForeignKey(Department, on_delete=models.CASCADE)



from django.db import models
from django.db import connection
from .models import Student

AES_KEY = "mysecretkey" 

class Complaint(models.Model):
    date = models.DateField()
    complaint = models.TextField(max_length=1000)
    reply = models.TextField(max_length=1000, blank=True)
    status = models.CharField(max_length=100, default="Pending")
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)

    # Override save to encrypt complaint
    def save(self, *args, **kwargs):
        # Only encrypt if it's a new object or complaint changed
        if self.pk is None or Complaint.objects.filter(pk=self.pk, complaint=self.complaint).exists() is False:
            # Encrypt using raw SQL
            with connection.cursor() as cursor:
                cursor.execute(
                    "SET @encrypted = HEX(AES_ENCRYPT(%s, %s))",
                    
                    [self.complaint, AES_KEY]
                )
                cursor.execute(
                    "SELECT @encrypted"
                )
                row = cursor.fetchone()
                self.complaint = row[0]  # store as bytes
        super().save(*args, **kwargs)

    # Helper to decrypt complaint
    def get_decrypted_complaint(self):
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT AES_DECRYPT(UNHEX(%s),%s)",
                [ self.complaint,AES_KEY]
            )
            row = cursor.fetchone()
            return row[0] if row else None





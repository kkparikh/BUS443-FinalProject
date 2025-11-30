from django.db import models

# Create your models here.


class Studentdetails(models.Model):
    studentid = models.IntegerField(primary_key=True)
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    major = models.CharField(max_length=100)
    year = models.CharField(max_length=100)
    gpa = models.DecimalField(max_digits=3, decimal_places=2)
    

class Bookdetails(models.Model):
    bookid = models.IntegerField(primary_key=True)
    bookname = models.CharField(max_length=100)
    authorname = models.CharField(max_length=100)
    currentlycheckedout = models.CharField(max_length=3)
    numberoftimescheckedout = models.IntegerField()
    
class Reservation(models.Model):
    student = models.ForeignKey(Studentdetails, on_delete=models.CASCADE)
    book = models.ForeignKey(Bookdetails, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)

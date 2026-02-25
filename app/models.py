from django.db import models

# Create your models here.
class Dept(models.Model):
    Deptno = models.IntegerField(primary_key=True)
    Dname = models.CharField(max_length=100)
    Loc = models.CharField(max_length=100)
class Emp(models.Model):
    Deptno = models.ForeignKey(Dept,on_delete=models.CASCADE)
    Empno = models.IntegerField(primary_key=True)
    Ename = models.CharField()
    Job = models.CharField(max_length=70)
    Mgr = models.ForeignKey('self',on_delete=models.SET_NULL,null=True,blank=True)
    Hiredate = models.DateField()
    Sal = models.IntegerField()
    Comm = models.IntegerField()
    
class SalGrade(models.Model):
    Grade = models.IntegerField(primary_key=True)
    Losal = models.IntegerField()
    Hisal = models.IntegerField()
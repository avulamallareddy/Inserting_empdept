from django.shortcuts import render
from app.models import *
from django.db.models import *
from django.db.models.functions import Length
from django.http import HttpResponse
from app.forms import *

def EmpToDeptjoin(request):
    QLDO = Emp.objects.all()
    QLDO = Emp.objects.select_related('Deptno').all()
    QLDO = Emp.objects.select_related('Deptno').filter(Deptno__gte = 10,Sal__gt = 10000)
    QLDO = Emp.objects.select_related('Deptno').filter(Deptno__gte = 20,Sal__gt = 12000)
    QLDO = Emp.objects.select_related('Deptno').filter(Sal__gt = 10000)
    QLDO = Emp.objects.select_related('Deptno').filter(Sal__gt = 10000)
    QLDO = Emp.objects.select_related('Deptno').filter(Ename='Chinna')
    QLDO = Emp.objects.select_related('Deptno').filter(Ename='supriya')
    QLDO = Emp.objects.select_related('Deptno').filter(Mgr = 1001)
    QLDO = Emp.objects.select_related('Deptno').filter(Mgr = 1002)
    QLDO = Emp.objects.select_related('Deptno').filter(Mgr = 1001,Mgr__Ename='supriya')
    QLDO = Emp.objects.select_related('Deptno').filter(Mgr=1002,Mgr__Job='Developer')


    MSAD = Emp.objects.aggregate(Max('Sal'))
    print(MSAD['Sal__max'])

    
    DAVGSAL = Emp.objects.filter(Deptno = 10).aggregate(Avg('Sal'))
    AVGSAL = DAVGSAL['Sal__avg']
    QLDO=Emp.objects.filter(Sal__gt=AVGSAL)
    QLDO=Emp.objects.annotate(LE=Length('Ename')).filter(LE__gt=5)
    QLDO=Emp.objects.annotate(LE=Length('Ename')).filter(LE__gte=5)
    
    QLDO=Emp.objects.select_related('Mgr').filter(Sal__lt=F('Mgr__Sal'))
    QLDO=Emp.objects.select_related('Mgr').filter(Sal__gt=F('Mgr__Sal'))
    QLDO=Emp.objects.select_related('Mgr').filter(Comm__isnull=False,Comm__lt=F('Sal'))
    QLDO=Emp.objects.select_related('Mgr').filter(Comm__isnull=False,Comm__gt=F('Sal'))

    
    

    MNSE = Emp.objects.values('Deptno').annotate(mns=Min('Sal')).filter(Deptno=10)
    print(MNSE)

    QLDO=Emp.objects.annotate(LE=Length('Sal')).filter(LE__gt=5)
    QLDO=Emp.objects.annotate(LE=Length('Comm')).filter(Comm__isnull=False,LE=4)
    MNSE = Emp.objects.values('Deptno').annotate(mns=Min('Sal'))
    print(MNSE)
    QLDO = Emp.objects.all()


    d={'QLDO':QLDO}
    return render(request,'EmpToDeptjoin.html',d)
def EmpToMgrjoin(request):
    QLEMO = Emp.objects.select_related('Mgr').all()
    QLEMO = Emp.objects.select_related('Mgr').filter(Mgr__isnull=False)
    QLEMO = Emp.objects.select_related('Mgr').filter(Mgr__isnull=True)
    QLEMO = Emp.objects.select_related('Mgr').filter(Mgr__Sal__gt = 10000)
    QLEMO = Emp.objects.select_related('Mgr').filter(Ename='Chinna')
    QLEMO = Emp.objects.select_related('Mgr').filter(Empno__lte=1004)
    QLEMO = Emp.objects.select_related('Mgr').filter(Empno__gte=1001,Empno__lte=1003)
    QLEMO = Emp.objects.select_related('Mgr').filter(Mgr__Mgr__isnull=False)
    QLEMO = Emp.objects.select_related('Mgr').filter(Mgr__Mgr__isnull=True)
    QLEMO = Emp.objects.select_related('Mgr').filter(Ename='Chinna',Mgr__Ename='supriya',)
    QLEMO = Emp.objects.select_related('Mgr').filter(Ename='Chinna',Mgr__isnull=False)
    QLEMO = Emp.objects.select_related('Mgr').filter(Mgr__Empno=1002)
    D={'QLEMO':QLEMO}
    return render(request,'EmpToMgrjoin.html',D)

def EmpToDeptToMgrjoin(request):
    QSLEDMO = Emp.objects.select_related('Deptno','Mgr')
    d = {'QSLEDMO':QSLEDMO}
    return render(request,'EmpToDeptToMgrjoin.html',d)

def DeptToEmpPrefetch(request):
    QSLDEO=Dept.objects.prefetch_related('emp_set').all()
    QSLDEO=Dept.objects.prefetch_related('emp_set').filter(Dname='Sales')
    QSLDEO=Dept.objects.prefetch_related(Prefetch('emp_set',queryset=Emp.objects.filter(Sal__gte=25000)))
    d = {'QSLDEO':QSLDEO}
    return render(request,'DeptToEmpPrefetch.html',d)

def DisplayEmp(request):
    QLEO = Emp.objects.all()
    d = {'QLEO':QLEO}
    return render(request,'displayEmp.html',d)

def UpdateEmp(request):
    Emp.objects.filter(Ename='chinna',).update_or_create(Sal=27000)
    #Emp.objects.filter(Ename='Chinna').update(Sal='27000')
    #Emp.objects.filter(Sal=27000).update_or_create(Sal='26000')
    d = {'QLEO':Emp.objects.all()} 
    return render(request,'displayEmp.html',d)

def insert_dept(request):
    if request.method == 'POST':
        dno = request.POST['dt']
        dname = request.POST['dn']
        dloc = request.POST['dl']
        DO = Dept.objects.get_or_create(Deptno=dno,Dname=dname,Loc=dloc)
        if DO[1]:
            return HttpResponse('Object is created')
        else:
            return HttpResponse('Objectr is Present')
        
    return render(request,'insert_dept.html')

def Department(request):
    EDDO = Deptform()
    d = {'EDDO':EDDO}
    if request.method == "POST":
        DDO = Deptform(request.POST)
        if DDO.is_valid():
            dno = DDO.cleaned_data['Deptno']
            dna = DDO.cleaned_data['Dname']
            dl = DDO.cleaned_data['Loc']
            DO = Dept.objects.get_or_create(Deptno = dno,Dname=dna,Loc = dl)
            if DO[1]:
                return HttpResponse('Data Created')
            else:
                return HttpResponse('Data Is Present ')
        else:
            return HttpResponse('Invalid Data')
    return render(request,'Department.html',d)


def insert_Dept_byMF(request):
    EDMFO=DeptMobelForms()
    d = {'EDMFO':EDMFO}
    if request.method == "POST":
        DMFO = DeptMobelForms(request.POST)
        if DMFO.is_valid():
            DMFO.save()
            return HttpResponse('Created')
        else:
            return HttpResponse('Invalid')


    return render(request,'insert_Dept_byMF.html',d)

        














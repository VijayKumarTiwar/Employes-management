from django.shortcuts import render, HttpResponse
from .models import Employee, Role, Department, Attendance
from datetime import datetime
from django.db.models import Q
from django.utils import timezone

# Create your views here.
def index(request):
    return render(request, 'index.html')

def mark_attendance(request):
    if request.method == "POST":
        date_str = request.POST.get('date', str(timezone.now().date()))
        date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
        
        # Get all employees
        employees = Employee.objects.all()
        for emp in employees:
            status = request.POST.get(f'status_{emp.id}', 'Present')
            punch_in = request.POST.get(f'punch_in_{emp.id}', None)
            punch_out = request.POST.get(f'punch_out_{emp.id}', None)
            
            # Create or update record
            obj, created = Attendance.objects.update_or_create(
                employee=emp, 
                date=date_obj,
                defaults={
                    'status': status,
                    'punch_in': punch_in if punch_in else None,
                    'punch_out': punch_out if punch_out else None
                }
            )
        return HttpResponse('Attendance marked successfully for ' + date_str)
        
    elif request.method == "GET":
        employees = Employee.objects.all()
        today = timezone.now().date()
        context = {
            'employees': employees,
            'today': str(today)
        }
        return render(request, 'mark_attendance.html', context)

def attendance_logs(request):
    logs = Attendance.objects.all().order_by('-date', 'employee__first_name')
    
    # Simple filtering
    date_filter = request.GET.get('date')
    if date_filter:
        logs = logs.filter(date=date_filter)
        
    context = {
        'logs': logs,
        'date_filter': date_filter
    }
    return render(request, 'attendance_logs.html', context)


def all_emp(request):
    emps = Employee.objects.all()
    context = {
        'emps': emps
    }
    print(context)
    return render(request, 'view_all_emp.html', context)


def add_emp(request):
    if request.method == "POST":
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        salary = int(request.POST['salary'])
        bonus = int(request.POST['bonus'])
        phone = request.POST['phone']
        dept = int(request.POST['dept'])
        role = int(request.POST['role'])
        new_emp = Employee(first_name=first_name, last_name=last_name, salary=salary, bonus=bonus, phone=phone, dept_id=dept, role_id=role, hire_date=datetime.now())
        new_emp.save()
        return HttpResponse('Employee added Successfully')
    elif request.method=='GET':
        depts = Department.objects.all()
        roles = Role.objects.all()
        context = {
            'depts': depts,
            'roles': roles
        }
        return render(request, 'add_emp.html', context)
    else:
        return HttpResponse("An Exception Occured! Employee Has Not Been Added")


def remove_emp(request, emp_id = 0):
    if emp_id:
        try:
            emp_to_be_removed = Employee.objects.get(id=emp_id)
            emp_to_be_removed.delete()
            return HttpResponse("Employee Removed Successfully")
        except:
            return HttpResponse("Please Enter A Valid EMP ID")
    emps = Employee.objects.all()
    context = {
        'emps': emps
    }
    return render(request, 'remove_emp.html',context)


def filter_emp(request):
    if request.method == 'POST':
        name = request.POST['name']
        dept = request.POST['dept']
        role = request.POST['role']
        emps = Employee.objects.all()
        if name:
            emps = emps.filter(Q(first_name__icontains = name) | Q(last_name__icontains = name))
        if dept:
            emps = emps.filter(dept__name__icontains = dept)
        if role:
            emps = emps.filter(role__name__icontains = role)

        context = {
            'emps': emps
        }
        return render(request, 'view_all_emp.html', context)

    elif request.method == 'GET':
        return render(request, 'filter_emp.html')
    else:
        return HttpResponse('An Exception Occurred')

from django.shortcuts import render, redirect
from testapp.models import Employee

# Create your views here.

# select * from Employee; ---> SQL Query

# Fetching the Data
def retrive_view(request):
    # ORM Query
    emp_list = Employee.objects.all()
    # Send to HTML Templates
    return render(request, 'testapp/index.html', {'emp_list':emp_list})



# Create Object to the form to display on the Frontend
from testapp.forms import EmployeeForm

def insert_view(request):
    form = EmployeeForm

    # When records inserted by the User
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()

            return redirect('/')


    return render(request, 'testapp/insert.html', {'form':form})


def update_view(request, id):  # Update the Record
    employee = Employee.objects.get(id=id)
    form = EmployeeForm(instance=employee)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
        return redirect('/')
    return render(request, 'testapp/update.html', {'form':form})
   

def delete_view(request, id):  # Delete the Record
    employee = Employee.objects.get(id=id)
    employee.delete()
    return redirect('/')  # Redirect to the Home Page
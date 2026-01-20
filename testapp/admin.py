from django.contrib import admin
from testapp.models import Employee

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['id','emp_no', 'emp_name', 'emp_sal', 'emp_city']
    search_fields = ['emp_name', 'emp_sal', 'emp_city']

# Register your models here.
admin.site.register(Employee, EmployeeAdmin)
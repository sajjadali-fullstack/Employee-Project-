import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'crudProject.settings')

import django
django.setup()

# Where u wanna insert Fake data

from testapp.models import Employee

from faker import Faker
from random import *

fake = Faker()

def populate(n): # n --> no of records 
    for i in range(n):
        fake_no = randint(5,1999)
        fake_name = fake.name()
        fake_sal = randint(15000, 80000)
        fake_citys = fake.city()

        emp_records  = Employee.objects.get_or_create(
            emp_no = fake_no,
            emp_name = fake_name,
            emp_sal = fake_sal,
            emp_city = fake_citys
        )

n = int(input("Enter the number of employees to be inserted : "))
populate(n)

print(f'{n}, records inserted successfully...') 
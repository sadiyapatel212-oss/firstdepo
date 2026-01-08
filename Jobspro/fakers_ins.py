import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','Jobspro.settings')

import django
django.setup()

from faker import Faker
from jobsapp.models import Bangjobs,Punejobs,Biharjobs
fake=Faker()

from random import randint
def phoneno():
    num=randint(1000000000,9999999999)
    return num

def inserting(n):
    for i in range(n):
       fdate=fake.date()
       fcompany=fake.company()
       ftitle=fake.random_element(['Trainee','python developer','java developer'])
       faddress=fake.address()
       fsal=fake.random_int(min=20000,max=70000)
       femail=fake.email()
       fphone=phoneno()
       Bangjobs.objects.get_or_create(date=fdate,company=fcompany,title=ftitle,address=faddress,salary=fsal,email=femail,phone=fphone)
       Punejobs.objects.get_or_create(date=fdate, company=fcompany, title=ftitle,address=faddress, salary=fsal, email=femail, phone=fphone)
       print('Ended')
num=eval(input("enter the number of record"))
inserting(num)
print(f'{num} record successfully')


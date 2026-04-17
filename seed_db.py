import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'office_emp_proj.settings')
django.setup()

from emp_app.models import Department, Role

def seed_data():
    # Departments
    depts = [
        {'name': 'Human Resources', 'location': 'New York'},
        {'name': 'Technology', 'location': 'San Francisco'},
        {'name': 'Sales', 'location': 'London'},
        {'name': 'Marketing', 'location': 'Tokyo'},
    ]

    for d in depts:
        Department.objects.get_or_create(name=d['name'], location=d['location'])

    # Roles
    roles = ['Junior Associate', 'Senior Developer', 'Manager', 'Director', 'VP Engineering']

    for r in roles:
        Role.objects.get_or_create(name=r)

    print("Success: Database seeded with initial Departments and Roles.")

if __name__ == '__main__':
    seed_data()

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'OutlawAcademy.settings')
django.setup()

from courses.models import Course
count = Course.objects.all().delete()[0]
print(f"Deleted {count} courses")

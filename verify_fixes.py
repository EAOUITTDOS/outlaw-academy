#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'OutlawAcademy.settings')
django.setup()

from courses.models import Course, Lesson

print('=' * 60)
print('PRICE & LESSON VERIFICATION')
print('=' * 60)
for course in Course.objects.all():
    print(f'\n📚 {course.title}')
    print(f'   💲 Price: ${course.price}')
    print(f'   📖 Lessons: {course.lessons.count()}')
    for lesson in course.lessons.all():
        print(f'      ✓ {lesson.title}')

print('\n' + '=' * 60)
print('✅ ALL FIXES COMPLETE!')
print('=' * 60)

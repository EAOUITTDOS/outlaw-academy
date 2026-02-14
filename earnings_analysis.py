import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'OutlawAcademy.settings')
django.setup()

from courses.models import Course

courses = Course.objects.all()
print("=" * 60)
print("COURSES & EARNINGS ANALYSIS")
print("=" * 60)
print()

total_revenue = 0
for i, course in enumerate(courses, 1):
    print(f"{i}. {course.title}")
    print(f"   Price: ${course.price}")
    print(f"   Level: {course.level}")
    print(f"   Published: {course.published}")
    print()
    total_revenue += float(course.price)

print("=" * 60)
print(f"Total Courses: {courses.count()}")
print(f"Total Revenue Per Sale (all courses): ${total_revenue:.2f}")
print()
print("REVENUE PROJECTIONS:")
print("-" * 60)

scenarios = [
    ("10 customers/month", 10),
    ("25 customers/month", 25),
    ("50 customers/month", 50),
    ("100 customers/month", 100),
    ("250 customers/month", 250),
    ("500 customers/month", 500),
    ("1000 customers/month", 1000),
]

for scenario, count in scenarios:
    monthly = total_revenue * count
    yearly = monthly * 12
    print(f"{scenario:30} | Monthly: ${monthly:>10,.2f} | Yearly: ${yearly:>12,.2f}")

print()
print("DONATION POTENTIAL (via CashApp):")
print("-" * 60)
print("Average donation: $5-$20 per customer")
avg_donation_low = 5
avg_donation_high = 20

for scenario, count in scenarios:
    monthly_low = (total_revenue * count) + (avg_donation_low * count)
    monthly_high = (total_revenue * count) + (avg_donation_high * count)
    yearly_low = monthly_low * 12
    yearly_high = monthly_high * 12
    print(f"{scenario:30} | Monthly: ${monthly_low:>10,.2f} - ${monthly_high:>10,.2f} | Yearly: ${yearly_low:>12,.2f} - ${yearly_high:>12,.2f}")

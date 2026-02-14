from django.shortcuts import render, get_object_or_404
from .models import Course


def lesson(request):
	"""Render the Hands-On Kali/Python training room lesson."""
	return render(request, 'lesson.html')


def dashboard(request):
	"""Render the Outlaw Academy dashboard listing courses."""
	courses = Course.objects.filter(published=True)
	return render(request, 'courses/dashboard.html', {'courses': courses})


def course_detail(request, slug):
	"""Render detailed course view with lessons."""
	course = get_object_or_404(Course, slug=slug, published=True)
	return render(request, 'courses/course_detail.html', {'course': course})


def android_course_page(request):
	return render(request, 'courses/android_course.html')


def tripleboot_course_page(request):
	return render(request, 'courses/tripleboot_course.html')

def terminal_page(request):
    """Render the Xterm.js terminal interface."""
    return render(request, 'courses/terminal.html')
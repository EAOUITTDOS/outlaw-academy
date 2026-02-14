from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('lesson/', views.lesson, name='lesson'),
    path('terminal/', views.terminal_page, name='terminal'),
    path('course/<slug:slug>/', views.course_detail, name='course_detail'),
    path('course/android/', views.android_course_page, name='android_course'),
    path('course/tripleboot/', views.tripleboot_course_page, name='tripleboot_course'),
]

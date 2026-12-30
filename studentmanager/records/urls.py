from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('students/', views.students, name='students'),

    path('add-student/', views.add_student, name='add_student'),

    path('delete-student/<int:id>/', views.delete_student, name='delete_student'),

    path('courses/', views.courses, name='courses'),

    path('add-course/', views.add_course, name='add_course'),

    path('enroll/', views.enroll_student, name='enroll_student'),

]
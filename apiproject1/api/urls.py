from django.urls import path
from . import views

urlpatterns = [
    path('students/',views.Student_list,name="student_list")
]

from django.shortcuts import render
from rest_framework.decorators import api_view
from .models import Student
from .serializers import StudenSterializer
from rest_framework.response import Response

# Create your views here.
@api_view(['GET'])
def Student_list(request):
    students = Student.objects.all()
    serializer  = StudenSterializer(students,many=True)
    return Response(serializer.data)

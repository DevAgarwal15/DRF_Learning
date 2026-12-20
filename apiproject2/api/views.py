from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .serializers import StudentSerializer
from .models   import Student

# Create your views here.
@api_view(['GET'])
def get_students(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students , many=True)
    return Response(serializer.data)

@api_view(['POST'])
def add_students(request):
    serializer = StudentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.error,status=status.HTTP_400_BAD_REQUEST)
@api_view(['PUT','PATCH'])
def update_students(request,pk):
    try:
        student = Student.objects.get(id=pk)
    except Student.DoesNotExist:
        return Response({'error':'Student Not Found!'},status=status.HTTP_404_NOT_FOUND)
    if request.method == 'PATCH':
        serializer = StudentSerializer(student, request.data, partial=True)
    else:
        serializer = StudentSerializer(student,request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
    return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_students(request,pk):
    try:
        student = Student.objects.get(id=pk)
    except Student.DoesNotExist:
        return Response({'error':'Student Not Found!'},status=status.HTTP_404_NOT_FOUND)
    student.delete()
    return Response(
        {"id": pk, "success": "Student deleted successfully!"},
        status=status.HTTP_200_OK
    )
            

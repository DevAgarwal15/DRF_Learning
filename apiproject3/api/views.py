# from django.shortcuts import render
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# from .models import Student
# from .serializers import StudentSerializer

# # Create your views here.
# # crud operation using APIView

# class StudentAPI(APIView):
#     # read all or single record
#     def get(self,request,pk=None):
#         if pk:
#             try:
#                 student = Student.objects.get(id=pk)
#                 serializer = StudentSerializer(student)
#                 return Response(serializer.data,status=status.HTTP_200_OK)
#             except Student.DoesNotExist:
#                 return Response({"error":"Student Does Not Exists"},status=status.HTTP_404_NOT_FOUND)
#         else:
#             students = Student.objects.all() 
#             serializer = StudentSerializer(students,many=True)
#             return Response(serializer.data,status=status.HTTP_200_OK)
#     # create Data(POST)
#     def post(self,request):
#         serializer = StudentSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({"success":"Student Added Successfully!"},status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

#     # update data
#     def put(self,request,pk):
#         try:
#             student = Student.objects.get(id=pk)
#         except Student.DoesNotExist:
#             return Response({"error":"Student Not Found"},status=status.HTTP_404_NOT_FOUND)
#         serializer=StudentSerializer(student,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_200_OK)
#         else:
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

#     # delete data
#     def delete(self,request,pk):
#         try:
#             student = Student.objects.get(id=pk)
#             student.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)

#         except Student.DoesNotExist:
#             return Response({"error":"Student Not Found"},status=status.HTTP_400_BAD_REQUEST)


# from rest_framework import generics , mixins
# from .models import Student
# from .serializers import StudentSerializer

# class StudentListCreateAPI(
#     generics.GenericAPIView,
#     mixins.ListModelMixin,
#     mixins.CreateModelMixin
# ):
#     queryset=Student.objects.all()
#     serializer_class=StudentSerializer

#     # read all data
#     def get(self,request,*args, **kwargs):
#         return self.list(request,*args,**kwargs)
#     # create data
#     def post(self,request,*args,**kwargs):
#         return self.create(request,*args,**kwargs)
# class StudentRetriveUpdateDelete(
#     generics.GenericAPIView,
#     mixins.RetrieveModelMixin,
#     mixins.UpdateModelMixin,
#     mixins.DestroyModelMixin
# ):
#     queryset=Student.objects.all()
#     serializer_class=StudentSerializer

#     # read single record
#     def get(self,request,*args,**kwargs):
#         return self.retrieve(request,*args,**kwargs)
#     # update data
#     def put(self,request,*args,**kwargs):
#         return self.update(request,*args,**kwargs)
#     # delete data
#     def delete(self,request,*args,**kwargs):
#         return self.destroy(request,*args,**kwargs)

from rest_framework import viewsets
from .models import Student
from .serializers import StudentSerializer

# full crud opration using viewsets
class StudentViewSet(viewsets.ModelViewSet):
    queryset=Student.objects.all()
    serializer_class=StudentSerializer
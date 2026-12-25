# from rest_framework.decorators import api_view,permission_classes
# from rest_framework.permissions import IsAuthenticated,AllowAny
# from rest_framework.response import Response

# # public view accessible without authentication 
# @api_view(['GET'])
# @permission_classes([AllowAny]) 
# def public_view(request):
#     return Response({"message":"This is a public view ,accessible to anyone!"})

# # private view accessible only to authenticated users 
# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def private_view(request):
#     return Response({"message":f"Hello,{request.user.username}.This is a private view acessable only to authenticated usres only!"})

from rest_framework.decorators import api_view,permission_classes
# from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework.response import Response
from .serializers import BlogSerializers
from .models import Blog
from rest_framework import status

@api_view(['GET','POST'])
def blog_list(request):
    if request.method == 'GET':
        blogs = Blog.objects.all()
        serializers = BlogSerializers(blogs,many=True)
        return Response(serializers.data)
    elif request.method == 'POST':
        serializers = BlogSerializers(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data,status=status.HTTP_201_CREATED)
        return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)
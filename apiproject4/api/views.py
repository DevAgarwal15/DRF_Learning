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

# from rest_framework.decorators import api_view,permission_classes
# # from rest_framework.permissions import IsAuthenticated,AllowAny
# from rest_framework.response import Response
# from .serializers import BlogSerializers
# from .models import Blog
# from rest_framework import status

# @api_view(['GET','POST'])
# def blog_list(request):
#     if request.method == 'GET':
#         blogs = Blog.objects.all()
#         serializers = BlogSerializers(blogs,many=True)
#         return Response(serializers.data)
#     elif request.method == 'POST':
#         serializers = BlogSerializers(data=request.data)
#         if serializers.is_valid():
#             serializers.save()
#             return Response(serializers.data,status=status.HTTP_201_CREATED)
#         return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)


from rest_framework.decorators import api_view,authentication_classes,permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated,IsAdminUser
from rest_framework.authentication import TokenAuthentication
from rest_framework.authtoken.models import Token 

@api_view(['GET'])
@authentication_classes(['TokenAuthentication'])
@permission_classes(['IsAuthenticated'])
def user_profile(request):
    user=request.user
    return Response({
        "username":"user.username",
        "email":"user.email",
        "is_staff":user.is_staff,
        })  

# api only for admin user
@api_view(['GET'])
@authentication_classes(['TokenAuthentication'])
@permission_classes(['IsAdminUser'])
def admin_panel(request):
    return Response({
        "message":f"Welcome To The Admin Panel,{request.user.username}."
    })
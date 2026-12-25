from django.urls import path
# from .views import StudentAPI

# urlpatterns = [
#     path('students/',StudentAPI.as_view()),#for get(all) and post 
#     path('students/<int:pk>/',StudentAPI.as_view()) #for get(pk),put and delete
# ]

from .views import StudentListCreateAPI,StudentRetriveUpdateDelete

urlpatterns=[
    path('student/',StudentListCreateAPI.as_view()),#for get and post request
    path('student/<int:pk>/',StudentRetriveUpdateDelete.as_view())#for retrivel of single data,put and delete
    
]

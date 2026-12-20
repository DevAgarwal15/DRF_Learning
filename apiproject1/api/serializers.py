from rest_framework import serializers
from .models import Student

class StudenSterializer(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields = '__all__'  #this includes id and remaining all fields
        
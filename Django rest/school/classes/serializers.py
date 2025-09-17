from rest_framework import serializers
from .models import Classroom

class ClassroomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classroom
        fields = '__all__'

    def validate_capacity(self , capacity):
        if not capacity >= 5:
            raise serializers.ValidationError("Error!")
        return capacity
    
    def validate_area(self , area):
        if not area >= 0:
            raise serializers.ValidationError("area should positive!")
        return area
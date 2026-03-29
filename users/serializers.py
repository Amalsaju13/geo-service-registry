from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

    def validate(self, data):
        if not (-90 <= data['latitude'] <= 90):
            raise serializers.ValidationError("Invalid latitude")

        if not (-180 <= data['longitude'] <= 180):
            raise serializers.ValidationError("Invalid longitude")

        if data['service_radius'] <= 0:
            raise serializers.ValidationError("Radius must be positive")

        return data
from rest_framework import serializers

from .models import Trainee


class TraineeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trainee
        fields = ["id", "name", "age", "email", "image", "created_at"]

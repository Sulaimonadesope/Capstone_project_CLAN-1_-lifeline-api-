from rest_framework import serializers
from .models import Alert

class AlertSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = Alert
        fields = "__all__"
from rest_framework import serializers

from apps.events.models import Event


class EventPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = ("id", "name", "event_date", "capacity")
        read_only_fields = ("id",)

    def validate_name(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError("Event name cannot be blank.")
        return value

    def validate_capacity(self, value):
        if value <= 0:
            raise serializers.ValidationError("Capacity must be greater than zero.")
        return value
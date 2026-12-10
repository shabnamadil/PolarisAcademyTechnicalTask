from rest_framework import serializers

from apps.events.models import Event, Registration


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


class RegistrationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Registration
        fields = ("id", "name", "email")
        read_only_fields = ("id",)

    def validate_name(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError("Name cannot be blank.")
        return value

    def validate_email(self, value):
        return value.strip().lower()


class EventDetailSerializer(serializers.ModelSerializer):
    registrations_count = serializers.IntegerField(read_only=True)
    remaining_capacity = serializers.SerializerMethodField()

    class Meta:
        model = Event
        fields = (
            "id", "name", "event_date", "capacity",
            "registrations_count", "remaining_capacity",
        )

    def get_remaining_capacity(self, obj):
        return obj.capacity - obj.registrations_count

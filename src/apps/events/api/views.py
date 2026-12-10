from rest_framework.generics import CreateAPIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from django.db import IntegrityError, transaction
from django.db.models import Count
from django.shortcuts import get_object_or_404

from .serializers import (
    EventPostSerializer, 
    RegistrationCreateSerializer,
    EventDetailSerializer
)
from .exceptions import EventFull, DuplicateRegistration
from ..models import Event, Registration


class EventCreateAPIView(CreateAPIView):
    serializer_class = EventPostSerializer


class RegistrationCreateView(APIView):
    def post(self, request, event_id):
        serializer = RegistrationCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            event = get_object_or_404(
                Event.objects.select_for_update(), pk=event_id
            )
            email = serializer.validated_data["email"]

            if Registration.objects.filter(event=event, email=email).exists():
                raise DuplicateRegistration()

            current_count = Registration.objects.filter(event=event).count()
            if current_count >= event.capacity:
                raise EventFull()

            try:
                registration = Registration.objects.create(
                    event=event,
                    name=serializer.validated_data["name"],
                    email=email,
                )
            except IntegrityError:
                raise DuplicateRegistration()

        return Response(
            RegistrationCreateSerializer(registration).data,
            status=status.HTTP_201_CREATED,
        )


class EventDetailView(APIView):
    def get(self, request, event_id):
        event = get_object_or_404(
            Event.objects.annotate(registrations_count=Count("registrations")),
            pk=event_id,
        )
        return Response(EventDetailSerializer(event).data)
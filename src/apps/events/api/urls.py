from django.urls import path
from .views import (
    EventCreateAPIView, 
    RegistrationCreateView,
    EventDetailView
)

urlpatterns = [
    path("events", EventCreateAPIView.as_view(), name="event-create"),
    path("events/<int:event_id>/registrations", RegistrationCreateView.as_view(), name="registration-create"),
    path("events/<int:event_id>", EventDetailView.as_view(), name="event-detail"),
]
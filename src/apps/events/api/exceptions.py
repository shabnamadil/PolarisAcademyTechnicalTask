from rest_framework import status
from rest_framework.exceptions import APIException


class EventFull(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "Event is full. No seats are available."
    default_code = "event_full"


class DuplicateRegistration(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "This email is already registered for this event."
    default_code = "duplicate_registration"
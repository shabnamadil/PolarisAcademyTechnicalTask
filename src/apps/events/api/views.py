from rest_framework.generics import CreateAPIView
from .serializers import EventPostSerializer

class EventCreateAPIView(CreateAPIView):
    serializer_class = EventPostSerializer
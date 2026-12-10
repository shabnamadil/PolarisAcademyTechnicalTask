from django.db import models
from utils.models.base_model import BaseModel


class Event(BaseModel):
    name = models.CharField(
        "Name",
        max_length=100,
        help_text="The content length is a maximum of 100.",
    )
    event_date = models.DateField(
        "Event date"
    )
    capacity = models.IntegerField(
        "Capacity"
    )



    class Meta:
        ordering = ["-created_at"]
        indexes = [models.Index(fields=["-created_at"])]
        unique_together = ("name", "event_date")
        verbose_name = "Event"
        verbose_name_plural = "Events"

    def __str__(self) -> str:
        return self.name
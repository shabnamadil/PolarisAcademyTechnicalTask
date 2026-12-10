from django.db import models
from utils.models.base_model import BaseModel
from .event import Event


class Registration(BaseModel):
    event = models.ForeignKey(
        Event, on_delete=models.CASCADE, related_name="registrations"
    )
    name = models.CharField(
        "Name"
    )
    email = models.EmailField()


    class Meta:
        ordering = ["-created_at"]
        unique_together = ("event", "email")

    def save(self, *args, **kwargs):
        self.email = self.email.strip().lower()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.email}) - {self.event.name}"
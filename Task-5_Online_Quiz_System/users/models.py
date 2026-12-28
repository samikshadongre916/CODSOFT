from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    ADMIN = 'admin'
    PARTICIPANT = 'participant'

    ROLE_CHOICES = [
        (ADMIN, 'Admin'),
        (PARTICIPANT, 'Participant'),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=PARTICIPANT
    )

    def __str__(self):
        return self.username
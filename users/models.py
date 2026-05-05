from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # AbstractUser already gives us: username, email, password, first_name, last_name
    
    # We add a role field to know if the user is a veteran, employer or school
    VETERAN = 'veteran'
    EMPLOYER = 'employer'
    SCHOOL = 'school'

    ROLE_CHOICES = [
        (VETERAN, 'Veteran'),
        (EMPLOYER, 'Employer'),
        (SCHOOL, 'School'),
    ]

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default=VETERAN
    )

    def __str__(self):
        return f"{self.username} ({self.role})"
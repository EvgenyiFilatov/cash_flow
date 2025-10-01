from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    """В будущем можно переопределить поля или задать новые."""
    pass

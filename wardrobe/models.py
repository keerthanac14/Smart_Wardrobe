from django.db import models
from django.contrib.auth.models import User

class Clothing(models.Model):

    name = models.CharField(max_length=100)

    category = models.CharField(max_length=50)

    color = models.CharField(max_length=30)

    occasion = models.CharField(max_length=50)

    image_url = models.URLField(blank=True)

    def __str__(self):
        return self.name

class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    profile_image = models.ImageField(
        upload_to='profile_images/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.user.username


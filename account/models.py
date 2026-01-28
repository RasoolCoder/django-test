from django.db import models

from django.contrib.auth.models import User



class UserSpecifications(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    favorites = models.CharField(max_length=50)
    age = models.IntegerField()
    profile_img = models.ImageField(upload_to='profile_image/', height_field=None, width_field=None, max_length=None)

    def __str__(self):
        return self.user.username
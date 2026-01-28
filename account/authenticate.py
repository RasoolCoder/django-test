from django.contrib.auth.models import User

from django.core.exceptions import ValidationError


class EmailAuthenticate:
    def authenticate(self, request, username = None, password = None):
        try:
            user = User.objects.get(email = username)
            if user.check_password(password):
                return user
            else:
                raise ValidationError('Email and password does not match!')
        except User.DoesNotExist:
            raise ValidationError('Email or Username does not exist!')
        
    
    def get_user(self, user_id):
        try:
            return User.objects.get(pk = user_id)
        except:
            return None
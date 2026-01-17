from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
# Create your models here.
postal_validator=RegexValidator(regex=r"^\d{6}$",message="Kindly enter 6 digits only")
contact_validator=RegexValidator(regex=r"^\d{10}$",message="Kindly enter 10 digits only ")

class UserRegistration(AbstractUser):
    city=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    postal_code=models.CharField(validators=[postal_validator])
    contact=models.CharField(validators=[contact_validator])

    def __str__(self):
        return self.username
    
    def save(self,*args,**kwargs):
        self.full_clean()
        super().save(*args,**kwargs)
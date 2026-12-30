from time import timezone
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
class User(AbstractUser):
    pass
class Speciality(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Speciality'
        verbose_name_plural = 'Specialities'

    def __str__(self):
        return self.name
class Doctor(User):
    license_number = models.CharField(max_length=6, unique=True, validators=[MinLengthValidator(6), RegexValidator(r'^\d{6}$', 'License number must be exactly 6 digits.')])
    phone = models.CharField(max_length=8)
    specialties = models.ManyToManyField(Speciality, related_name='doctors')
    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'
    def __str__(self):
        return self.get_full_name() or self.username
class Patient(User):
    national_id = models.CharField(max_length=8, unique=True, validators=[MinLengthValidator(8), RegexValidator(r'^\d{8}$', 'National ID must be exactly 8 digits.')])
    phone = models.CharField(max_length=8)
    def validate_past_date(value):
        if value >= timezone.localdate():
            raise ValidationError("Date invalide")  
    birth_date = models.DateField(validators=[validate_past_date])
    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'
    def __str__(self):
        return self.get_full_name() or self.username    

from django import forms
from .models import Appointment
class PrendreRdvForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['doctor', 'appointment_date', 'reason']
        widgets = {
            'appointment_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
        }
class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['appointment_date', 'reason']
        labels = {
            'appointment_date': 'Date du rdv',
            'reason': 'Raison/Motif'
        }
        widgets = {
'appointment_date': forms.DateInput(
attrs={'type': 'date'}, format='%Y-%m-%d'),
'reason': forms.Textarea(attrs={'rows': 3})}
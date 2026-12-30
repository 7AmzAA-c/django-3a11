from unicodedata import name

from django.shortcuts import render
from django.shortcuts import get_object_or_404  
from AccountApp.form import InscriptionPatientForm, SpecialityForm, SpecialityForm
from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointment
from django.http import Http404, HttpResponse
from django.urls import reverse, reverse_lazy
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from AccountApp.models import Patient, Speciality
from django.views.generic.edit import DeleteView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
def Home(request,name):
    
    return HttpResponse(f'Hello, {name}!')

def ListSpecialties(request):
    specialties = Speciality.objects.all()
    return render(request, 'accounts/list_specialty.html',{'specialties': specialties}
)
class ListSpecialtyView(ListView,LoginRequiredMixin):
    model = Speciality
    template_name = 'accounts/list_specialty.html'
    context_object_name = 'specialties'

class AddSpecialtyView(CreateView,LoginRequiredMixin): 
    model = Speciality
    template_name = 'accounts/form.html'
    fields = ['name']
    success_url = reverse_lazy('list_specialties')

def DetailsSpecialty(request, id):
    try:
        specialty = Speciality.objects.get(pk=id)
    except Speciality.DoesNotExist:
        raise Http404('Spécialité inexistante')
    return render(request, 'accounts/details_specialty.html', {'specialty': specialty})
class UpdateSpecialityView(UpdateView,LoginRequiredMixin):
    model = Speciality
    #fields = ['name']
    form_class = SpecialityForm
    template_name = 'accounts/form.html'
    success_url = reverse_lazy('list_specialties')
class DeleteSpecialityView(DeleteView,LoginRequiredMixin):
    model = Speciality
    template_name = 'accounts/confirm_delete.html'
    success_url = reverse_lazy('list_specialties')
class ListPatient(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'accounts/liste_patient.html'
    context_object_name = 'patients'
class MesRdvs(ListView,LoginRequiredMixin):
    context_object_name = 'listerendezvous'
    template_name = 'accounts/RendezVousbyPatient.html'
    def get_queryset(self):
        self.patient = get_object_or_404(
            Patient, pk=self.kwargs['user_id'])
        return Appointment.objects.filter(
        patient=self.patient)


class UpdateRdvView(UpdateView,LoginRequiredMixin):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'accounts/rdv_patient_form.html'
    def get_success_url(self):
        return reverse('listeRendezVousByPatient',
args=[self.object.patient_id])    

class DeleteAppointement(DeleteView,LoginRequiredMixin):
    model = Appointment
    template_name = 'accounts/confirm_rdv.html'
    def get_success_url(self):
        return reverse('listeRendezVousByPatient',args=[self.object.patient_id])
    #.select_related('doctor')
#les classes lezm nrodhom functions
class PatientCreationView(CreateView):
    model = Patient
    form_class = InscriptionPatientForm
    template_name = "accounts/patient_form.html"
    success_url = reverse_lazy("login")

from unicodedata import name

from django.shortcuts import render
from django.shortcuts import get_object_or_404  
from AppointmentApp.models import Appointment
from django.http import Http404, HttpResponse
from django.urls import reverse_lazy
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from AccountApp.models import Patient, Specialty
from django.views.generic.edit import DeleteView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
def Home(request,name):
    
    return HttpResponse(f'Hello, {name}!')

def ListSpecialties(request):
    specialties = Specialty.objects.all()
    return render(request, 'accounts/list_specialty.html',{'specialties': specialties}
)
class ListSpecialtyView(ListView):
    model = Specialty
    template_name = 'accounts/list_specialty.html'
    context_object_name = 'specialties'

class AddSpecialtyView(CreateView): 
    model = Specialty
    template_name = 'accounts/form.html'
    fields = ['name']
    success_url = reverse_lazy('list_specialties')

def DetailsSpecialty(request, id):
    try:
        specialty = Specialty.objects.get(pk=id)
    except Specialty.DoesNotExist:
        raise Http404('Spécialité inexistante')
    return render(request, 'accounts/details_specialty.html', {'specialty': specialty})
class UpdateSpecialityView(UpdateView):
    model = Specialty
    fields = ['name']
    template_name = 'accounts/form.html'
    success_url = reverse_lazy('list_specialties')
class DeleteSpecialityView(DeleteView):
    model = Specialty
    template_name = 'accounts/confirm_delete.html'
    success_url = reverse_lazy('list_specialties')
class ListPatient(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'accounts/liste_patient.html'
    context_object_name = 'patients'
class MesRdvs(ListView):
    context_object_name = 'listerendezvous'
    template_name = 'accounts/RendezVousbyPatient.html'
    def get_queryset(self):
        self.patient = get_object_or_404(
            Patient, pk=self.kwargs['user_id'])
        return Appointment.objects.filter(
        patient=self.patient)
    #.select_related('doctor')
#les classes lezm nrodhom functions

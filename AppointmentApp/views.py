from AppointmentApp.forms import AppointmentForm, PrendreRdvForm
from django.urls import reverse
from django.views.generic import UpdateView
from AccountApp.models import Patient
from AppointmentApp.models import Appointment
from django.http import Http404
from django.shortcuts import render, redirect, get_object_or_404

class UpdateRdvView(UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'accounts/rdv_patient_form.html'
    def get_success_url(self):
        return reverse('listeRendezVousByPatient',args=[self.object.patient_id])

def ListRdvParStatut(request, status):
    statuts = {
        'en-attente': 'PENDING',
        'confirme': 'CONFIRMED',
        'annule': 'CANCELLED',
    }
    if status not in statuts:
        raise Http404("Ce statut n'existe pas")
    rdvs = Appointment.objects.filter(status=statuts[status])
    return render(request, 'appointments/list_rdv.html', {'rdvs': rdvs})


def DetailRdv(request, patient_id, rdv_id):
    try:
        rdv = Appointment.objects.get(pk=rdv_id, patient_id=patient_id)
    except Appointment.DoesNotExist:
        raise Http404("Ce rendez-vous n'existe pas pour ce patient")
    return render(request, 'appointments/detail_rdv.html', {'rdv': rdv})

def AnnulerRdv(request, pk):
    rdv = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        rdv.status = 'CANCELLED'
        rdv.save()
    return redirect('listeRendezVousByPatient', rdv.patient_id)
def DeleteRdv(request, pk):
    rdv = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        rdv.delete()
        return redirect('listepatients')
    return render(request, 'appointments/delete_rdv.html', {'object': rdv})

def ListRdv(request):
    rdvs = Appointment.objects.all()
    return render(request, 'appointments/list_rdv.html', {'rdvs': rdvs}) 

def DetailRdvById(request, pk):
    rdv = get_object_or_404(Appointment, pk=pk)
    return render(request, 'appointments/detail_rdv.html', {'rdv': rdv})

def PrendreRdv(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id)
    if request.method == 'POST':
        form = PrendreRdvForm(request.POST)
        if form.is_valid():
            rdv = form.save(commit=False)
            rdv.patient = patient
            rdv.save()
            return redirect('listeRendezVousByPatient', patient.pk)
    else:
        form = PrendreRdvForm()
    return render(request, 'appointments/prendre_rdv.html', {'form': form})
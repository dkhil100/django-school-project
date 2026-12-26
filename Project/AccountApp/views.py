from django.http import Http404, HttpResponse, request
from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, ListView, UpdateView, DeleteView
from AccountApp.models import Speciality, Patient
from AppointmentApp.models import Appointment
from AppointmentApp.forms import AppointmentForm
from django.contrib.auth.mixins import LoginRequiredMixin
# Create your views here.
def Home(request):
    return HttpResponse("Hello, welcome to the Appointment App!")

#def ListSpecialties(request):
    specialties = Speciality.objects.all()
    return render(request, 'accounts/list_specialty.html',{'specialties': specialties})

def DetailsSpecialty(request, id):
    try:
        specialty = Speciality.objects.get(pk=id)
    except Speciality.DoesNotExist:
        raise Http404('Spécialité inexistante')
    return render(request,'accounts/details_specialty.html',{'specialty': specialty})

class ListSpecialtyView(ListView):
    model = Speciality
    template_name = 'accounts/list_specialty.html'
    context_object_name = 'specialties'
class AddSpecialtyView(CreateView):
    model = Speciality
    template_name = 'accounts/form.html'
    fields = ['name']
    success_url = reverse_lazy('listSpecialties')
class UpdateSpecialityView(UpdateView):
    model = Speciality
    fields = ['name']
    template_name = 'accounts/form.html'
    success_url = reverse_lazy('listSpecialties')
class DeleteSpecialityView(DeleteView):
    model = Speciality
    template_name = 'accounts/confirm_delete.html'
    success_url = reverse_lazy('listSpecialties')
class MesRdvs(ListView):
    context_object_name = 'listerendezvous'
    template_name = 'accounts/RendezVousbyPatient.html'
    def get_queryset(self):
        self.patient = get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return Appointment.objects.filter(patient=self.patient).select_related('doctor')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context
class UpdateRdvView(UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'accounts/rdv_patient_form.html'
    def get_success_url(self):
        return reverse('listeRendezVousByPatient',args=[self.object.patient_id])
class DeleteAppointment(DeleteView):
    model = Appointment
    template_name = 'accounts/confirm_rdv.html'
    def get_success_url(self):
        return reverse('listeRendezVousByPatient',args=[self.object.patient_id])
class ListPatient(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'accounts/liste_patient.html'
    context_object_name = 'patients'


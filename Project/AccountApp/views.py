from django.http import Http404, HttpResponse, request
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from AccountApp.models import Speciality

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
from django.urls import path
from django.contrib.auth.views import (LoginView, LogoutView)
from .views import DeleteAppointment, UpdateRdvView, AddSpecialtyView, DetailsSpecialty, Home, ListSpecialtyView, UpdateSpecialityView, DeleteSpecialityView, ListPatient, MesRdvs
#from .views import ListSpecialties


urlpatterns = [
    path('home/', Home, name='home'),
    #path('specialties/', ListSpecialties, name='listSpecialties'),
    path('specialties/<int:id>/', DetailsSpecialty,name='detailsSpecialty'),
    path('specialties/', ListSpecialtyView.as_view(),name='listSpecialties'),
    path('specialties/create/',AddSpecialtyView.as_view(),name='createSpecialty'),
    path('specialities/<int:pk>/update/',UpdateSpecialityView.as_view(),name='updateSpeciality'),
    path('specialities/<int:pk>/delete/',DeleteSpecialityView.as_view(),name='deleteSpeciality'),
    path('patients/', ListPatient.as_view(),name='listepatients'),
    path('patients/<int:user_id>/rendezvous',MesRdvs.as_view(),name='listeRendezVousByPatient'),
    path('patients/<int:pk>/rendezvous/update',UpdateRdvView.as_view(),name='updateRDVByPatient'),
    path('patients/<int:pk>/rendezvous/delete',DeleteAppointment.as_view(),name='deleteRDVByPatient'),
    path('login/', LoginView.as_view(template_name='accounts/login_form.html'),name='login'),
    path('logout/', LogoutView.as_view(),name='logout'),


]

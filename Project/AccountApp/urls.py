

from django.urls import path
from .views import AddSpecialtyView, DetailsSpecialty, Home, ListSpecialtyView
#from .views import ListSpecialties


urlpatterns = [
    path('home/', Home, name='home'),
    #path('specialties/', ListSpecialties, name='listSpecialties'),
    path('specialties/<int:id>/', DetailsSpecialty,name='detailsSpecialty'),
    path('specialties/', ListSpecialtyView.as_view(),name='listSpecialties'),
    path('specialties/create/',AddSpecialtyView.as_view(),name='createSpecialty'),
]

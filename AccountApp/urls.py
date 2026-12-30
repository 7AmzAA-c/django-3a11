from django.urls import include, path
from django.contrib.auth.views import (LoginView, LogoutView)
from AccountApp.views import AddSpecialtyView, DeleteAppointement, DeleteSpecialityView, DetailsSpecialty, Home, ListPatient, ListSpecialties, ListSpecialtyView, MesRdvs, PatientCreationView, UpdateRdvView, UpdateSpecialityView
from AccountApp.views_api import SpecialityViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("specialities", SpecialityViewSet)


urlpatterns = [
    path("api/", include(router.urls)),
    path('home/<str:name>/', Home, name='home'),
    path('specialties/', ListSpecialtyView.as_view(), name='list_specialties'),
    path('specialties/<int:id>/', DetailsSpecialty, name='details_specialty'),
    path('specialties/add/',AddSpecialtyView.as_view(),name='add_specialty'),
    path('specialties/<int:pk>/update/',UpdateSpecialityView.as_view(),name='updateSpeciality'),
    path('specialties/<int:pk>/delete/',DeleteSpecialityView.as_view(),name='deleteSpeciality'),
    path('patients/', ListPatient.as_view(),name='listepatients'),
    path('patients/<int:user_id>/rendezvous',MesRdvs.as_view(),name='listeRendezVousByPatient'),
    path('login/', LoginView.as_view(template_name='accounts/login_form.html'),name='login'),
    path('logout/', LogoutView.as_view(),name='logout'),
    path('patients/<int:pk>/rendezvous/update',UpdateRdvView.as_view(),name='updateRDVByPatient'),
    path('patients/<int:pk>/rendezvous/delete',DeleteAppointement.as_view(),name='deleteRDVByPatient'),
    path("patients/register/",PatientCreationView.as_view(),name="createpatient"),
] 
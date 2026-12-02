from django.urls import path
from AccountApp.views import AddSpecialtyView, DetailsSpecialty, Home, ListSpecialties, ListSpecialtyView
urlpatterns = [
    path('home/<str:name>/', Home, name='home'),
    path('specialties/', ListSpecialtyView.as_view(), name='list_specialties'),
    path('specialties/<int:id>/', DetailsSpecialty, name='details_specialty'),
    path('specialties/add/',AddSpecialtyView.as_view(),name='add_specialty'),
]
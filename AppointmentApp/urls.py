from django.urls import path, re_path
from . import views


urlpatterns = [
    path('', views.ListRdv, name='list_rdv'),
    path('statut/<str:status>/', views.ListRdvParStatut, name='list_rdv_par_statut'),
    path('detail/<int:patient_id>/<int:rdv_id>/', views.DetailRdv, name='detail_rdv'),
    path('annuler/<int:pk>/', views.AnnulerRdv, name='annuler_rdv'),
    path('supprimer/<int:pk>/', views.DeleteRdv, name='delete_rdv'),
    path('detail/<int:pk>/', views.DetailRdvById, name='detail_rdv_by_id'),
    path('prendre/<int:patient_id>/', views.PrendreRdv, name='prendre_rdv'),
    ]
from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_users, name='secret_santa-create-users'),
    path('details/', views.party_details, name='secret_santa-party-details'),
    path('results/', views.results, name='secret_santa-results')
]
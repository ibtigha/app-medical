from django.urls import path
from . import views

urlpatterns = [
    path('', views.appointments_list, name='list_appointments'),
    path('create/', views.create_appointment, name='create_appointment'),
    path('<str:appointment_id>/', views.appointment_detail, name='appointment_detail'),
    # ou tes autres routes spécifiques...
]

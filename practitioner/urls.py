from django.urls import path
from .views import PractitionerListView, PractitionerDetailView

urlpatterns = [
    path('', PractitionerListView.as_view(), name='practitioner_list'),
    path('<str:practitioner_id>/', PractitionerDetailView.as_view(), name='practitioner_detail'),
]

from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json
from .fhir_client import (
    get_patients, get_patient, create_patient, update_patient, delete_patient
)

# Liste et création de patients
@method_decorator(csrf_exempt, name='dispatch')
class PatientListView(View):
    def get(self, request):
        data = get_patients()
        return JsonResponse(data, safe=False)

    def post(self, request):
        body = json.loads(request.body)
        patient_json = {
            "resourceType": "Patient",
            "name": [{
                "family": body.get("family"),
                "given": [body.get("given")]
            }],
            "gender": body.get("gender"),
            "birthDate": body.get("birthDate")
        }
        created = create_patient(patient_json)
        return JsonResponse(created, status=201)


# Lire, mettre à jour, supprimer un patient
@method_decorator(csrf_exempt, name='dispatch')
class PatientDetailView(View):
    def get(self, request, patient_id):
        data = get_patient(patient_id)
        return JsonResponse(data, safe=False)

    def put(self, request, patient_id):
        body = json.loads(request.body)
        patient_json = {
            "resourceType": "Patient",
            "name": [{
                "family": body.get("family"),
                "given": [body.get("given")]
            }],
            "gender": body.get("gender"),
            "birthDate": body.get("birthDate")
        }
        updated = update_patient(patient_id, patient_json)
        return JsonResponse(updated)

    def delete(self, request, patient_id):
        success = delete_patient(patient_id)
        return JsonResponse({"deleted": success})

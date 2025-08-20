from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponse
from .fhir_client import (
    create_appointment,
    get_appointments,
    get_appointment,
    update_appointment,
    delete_appointment
)
import json

def parse_fhir_response(response):
    """Parse la réponse FHIR en JSON de manière sécurisée"""
    try:
        return response.json()
    except ValueError:
        return {"error": "Invalid JSON from FHIR server"}

@csrf_exempt
def appointments_list(request):
    if request.method == 'GET':
        response = get_appointments()
        return JsonResponse(parse_fhir_response(response), safe=False, status=response.status_code)

    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON in request body"}, status=400)

        response = create_appointment(data)
        return JsonResponse(parse_fhir_response(response), safe=False, status=response.status_code)

    return HttpResponse(status=405)  # Méthode non autorisée


@csrf_exempt
def appointment_detail(request, appointment_id):
    if request.method == 'GET':
        response = get_appointment(appointment_id)
        return JsonResponse(parse_fhir_response(response), safe=False, status=response.status_code)

    elif request.method == 'PUT':
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON in request body"}, status=400)

        response = update_appointment(appointment_id, data)
        return JsonResponse(parse_fhir_response(response), safe=False, status=response.status_code)

    elif request.method == 'DELETE':
        response = delete_appointment(appointment_id)
        return HttpResponse(status=response.status_code)

    return HttpResponse(status=405)

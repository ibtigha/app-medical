# practitioner/views.py
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json

# ✅ Importez depuis le bon fhir_client
from .fhir_client import (
    get_practitioners,
    get_practitioner,
    create_practitioner,
    update_practitioner,
    delete_practitioner,
)

def parse_fhir_response(response):
    """Parse la réponse FHIR en JSON de manière sécurisée"""
    try:
        return response.json()
    except json.JSONDecodeError:
        # Si le corps n’est pas du JSON, retourne une erreur lisible
        return {
            "error": "Invalid JSON from FHIR server",
            "status_code": response.status_code,
            "body": response.text
        }
    except Exception as e:
        return {
            "error": "Failed to parse FHIR response",
            "exception": str(e)
        }

@method_decorator(csrf_exempt, name='dispatch')
class PractitionerListView(View):
    def get(self, request):
        try:
            response = get_practitioners()
            data = parse_fhir_response(response)
            return JsonResponse(data, safe=False, status=response.status_code)
        except Exception as e:
            # ✅ Log côté serveur
            print("❌ Erreur dans PractitionerListView.get:", e)
            return JsonResponse({"error": "Internal Server Error"}, status=500)

    def post(self, request):
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON in request body"}, status=400)

        # ✅ Supprimez l'ID si présent (FHIR le génère)
        if 'id' in data:
            del data['id']

        try:
            response = create_practitioner(data)
            data = parse_fhir_response(response)
            return JsonResponse(data, status=response.status_code)
        except Exception as e:
            print("❌ Erreur lors de la création du praticien:", e)
            return JsonResponse({"error": "Failed to create practitioner"}, status=500)


@method_decorator(csrf_exempt, name='dispatch')
class PractitionerDetailView(View):
    def get(self, request, practitioner_id):
        try:
            response = get_practitioner(practitioner_id)
            data = parse_fhir_response(response)
            return JsonResponse(data, safe=False, status=response.status_code)
        except Exception as e:
            print("❌ Erreur dans PractitionerDetailView.get:", e)
            return JsonResponse({"error": "Internal Server Error"}, status=500)

    def put(self, request, practitioner_id):
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON in request body"}, status=400)

        # ✅ Supprimez l'ID du corps (le ID est dans l'URL)
        if 'id' in data:
            del data['id']

        try:
            response = update_practitioner(practitioner_id, data)
            data = parse_fhir_response(response)
            return JsonResponse(data, status=response.status_code)
        except Exception as e:
            print("❌ Erreur lors de la mise à jour:", e)
            return JsonResponse({"error": "Failed to update practitioner"}, status=500)

    def delete(self, request, practitioner_id):
        try:
            response = delete_practitioner(practitioner_id)
            success = response.status_code == 204  # 204 = No Content → suppression réussie
            return JsonResponse({"deleted": success}, status=response.status_code)
        except Exception as e:
            print("❌ Erreur lors de la suppression:", e)
            return JsonResponse({"deleted": False, "error": str(e)}, status=500)
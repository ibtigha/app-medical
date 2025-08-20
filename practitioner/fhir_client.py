# practitioner/fhir_client.py
import requests

FHIR_SERVER_URL = "http://localhost:8080/fhir"

HEADERS = {
    "Content-Type": "application/fhir+json",
    "Accept": "application/fhir+json"
}

def get_practitioners():
    url = f"{FHIR_SERVER_URL}/Practitioner"
    response = requests.get(url, headers=HEADERS)
    return response

def create_practitioner(practitioner_json):
    url = f"{FHIR_SERVER_URL}/Practitioner"
    response = requests.post(url, json=practitioner_json, headers=HEADERS)
    return response

def get_practitioner(practitioner_id):
    url = f"{FHIR_SERVER_URL}/Practitioner/{practitioner_id}"
    response = requests.get(url, headers=HEADERS)
    return response

def update_practitioner(practitioner_id, practitioner_json):
    url = f"{FHIR_SERVER_URL}/Practitioner/{practitioner_id}"
    response = requests.put(url, json=practitioner_json, headers=HEADERS)
    return response

def delete_practitioner(practitioner_id):
    url = f"{FHIR_SERVER_URL}/Practitioner/{practitioner_id}"
    response = requests.delete(url, headers=HEADERS)
    return response
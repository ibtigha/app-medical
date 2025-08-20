import requests

FHIR_SERVER_URL = "http://localhost:8080/fhir"  # adapte selon ton serveur

HEADERS = {
    "Content-Type": "application/fhir+json",
    "Accept": "application/fhir+json"
}

def get_patients():
    url = f"{FHIR_SERVER_URL}/Patient"
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    return response.json()

def get_patient(patient_id):
    url = f"{FHIR_SERVER_URL}/Patient/{patient_id}"
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    return response.json()

def create_patient(patient_json):
    url = f"{FHIR_SERVER_URL}/Patient"
    response = requests.post(url, json=patient_json, headers=HEADERS)
    response.raise_for_status()
    return response.json()

def update_patient(patient_id, patient_json):
    url = f"{FHIR_SERVER_URL}/Patient/{patient_id}"
    response = requests.put(url, json=patient_json, headers=HEADERS)
    response.raise_for_status()
    return response.json()

def delete_patient(patient_id):
    url = f"{FHIR_SERVER_URL}/Patient/{patient_id}"
    response = requests.delete(url, headers=HEADERS)
    response.raise_for_status()
    return response.status_code == 204

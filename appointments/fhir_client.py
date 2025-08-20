import requests

# ✅ URL correcte trouvée via /metadata
FHIR_SERVER_URL = "http://localhost:8080/fhir"

HEADERS = {
    "Content-Type": "application/fhir+json",
    "Accept": "application/fhir+json"
}

def create_appointment(appointment_json):
    url = f"{FHIR_SERVER_URL}/Appointment"
    return requests.post(url, json=appointment_json, headers=HEADERS)

def get_appointments():
    url = f"{FHIR_SERVER_URL}/Appointment"
    return requests.get(url, headers=HEADERS)

def get_appointment(appointment_id):
    url = f"{FHIR_SERVER_URL}/Appointment/{appointment_id}"
    return requests.get(url, headers=HEADERS)

def update_appointment(appointment_id, appointment_json):
    url = f"{FHIR_SERVER_URL}/Appointment/{appointment_id}"
    return requests.put(url, json=appointment_json, headers=HEADERS)

def delete_appointment(appointment_id):
    url = f"{FHIR_SERVER_URL}/Appointment/{appointment_id}"
    return requests.delete(url, headers=HEADERS)

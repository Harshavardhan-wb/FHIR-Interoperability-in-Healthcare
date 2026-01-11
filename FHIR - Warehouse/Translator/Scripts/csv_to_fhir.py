import csv
import json
import uuid

bundle = {
    "resourceType": "Bundle",
    "type": "transaction",
    "entry": []
}

with open("../data/rmhc_sample.csv", newline="") as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        patient_uuid = str(uuid.uuid4())

        gender_map = {
            "M": "male",
            "F": "female"
        }

        patient = {
            "resourceType": "Patient",
            "id": patient_uuid,
            "identifier": [{
                "system": "http://example.org/rmhc/patient-id",
                "value": row["patient_id"]
            }],
            "gender": gender_map.get(row["gender"], "unknown"),
            "birthDate": row["birth_date"],
            "active": True
        }

        observation = {
            "resourceType": "Observation",
            "status": "final",
            "code": {
                "text": "Body Weight"
            },
            "subject": {
                "reference": f"urn:uuid:{patient_uuid}"
            },
            "valueQuantity": {
                "value": float(row["weight"]),
                "unit": "kg",
                "system": "http://unitsofmeasure.org"
            }
        }

        bundle["entry"].append({
            "fullUrl": f"urn:uuid:{patient_uuid}",
            "resource": patient,
            "request": {
                "method": "POST",
                "url": "Patient"
            }
        })

        bundle["entry"].append({
            "resource": observation,
            "request": {
                "method": "POST",
                "url": "Observation"
            }
        })

with open("../output/transaction_bundle.json", "w") as f:
    json.dump(bundle, f, indent=2)

print("Transaction bundle created for multiple patients")

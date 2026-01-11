Profile: RMHCPatient
Parent: Patient
Id: rmhc-patient
Title: "RMHC Patient Profile"
Description: "Custom Patient profile derived from RMHC legacy system to standardize demographic data during migration."

* identifier 1..*
* identifier.system 1..1
* identifier.value 1..1

* gender 1..1
* gender from http://hl7.org/fhir/ValueSet/administrative-gender (required)

* birthDate 1..1

* active 1..1
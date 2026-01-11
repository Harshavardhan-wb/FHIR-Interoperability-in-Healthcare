# Source to Target Mapping (STM)

This document defines the logical mapping between legacy RMHC CSV data
and FHIR R4 resources used in the Translator module.

The STM serves as a paper exercise to validate semantic correctness
before executing the data migration.

## Legacy CSV to FHIR Mapping

| Legacy CSV Column | Description | FHIR Resource | FHIR Element | Transformation / Notes |
|------------------|------------|---------------|--------------|------------------------|
| patient_id | Legacy patient identifier | Patient | Patient.identifier.value | Preserved as hospital MRN |
| patient_id | Legacy patient identifier | Patient | Patient.identifier.system | http://example.org/rmhc/patient-id |
| gender | Gender stored as M/F | Patient | Patient.gender | Normalized using ConceptMap (M→male, F→female) |
| birth_date | Date of birth | Patient | Patient.birthDate | Direct mapping |
| patient_id | Legacy patient identifier | Observation | Observation.subject.reference | Linked using UUID reference |
| weight | Patient body weight | Observation | Observation.valueQuantity.value | Numeric conversion |
| weight | Unit of measurement | Observation | Observation.valueQuantity.unit | kg |
| weight | Measurement system | Observation | Observation.valueQuantity.system | UCUM (http://unitsofmeasure.org) |
| obs_code | Type of observation | Observation | Observation.code.text | Derived as "Body Weight" |
| obs_date | Observation recorded date | Observation | Observation.effectiveDateTime | Mapped to effectiveDateTime |
| status | Observation status | Observation | Observation.status | Fixed value: final |

## Translator Logic

The legacy CSV contains flat records where patient demographics
and clinical measurements are stored in a single row.

During translation:
- Each CSV row is converted into a Patient resource.
- A corresponding Observation resource is created for the clinical measurement.
- UUIDs are generated to establish references between Patient and Observation.
- All resources are bundled into a single FHIR Transaction Bundle.

This approach ensures atomic ingestion and prevents orphaned clinical data.


## Semantic Normalization

Legacy gender values stored as "M" and "F" are normalized to
FHIR-compliant values ("male", "female").

This semantic normalization aligns with the ConceptMap
defined in the Rulebook, ensuring interoperability and
terminology consistency across the FHIR warehouse.

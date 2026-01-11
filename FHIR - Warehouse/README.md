

# FHIR Warehouse Migration Project

## Overview

This project demonstrates the migration of legacy healthcare data into a **FHIR R4–based warehouse architecture**.
The goal was not limited to data conversion, but to design a **stateful, validated, and reproducible system** that reflects real-world Health IT practices.

The project is structured around four core layers:

* **Infrastructure** – Runtime environment for FHIR
* **Rulebook** – Semantic governance using FHIR Shorthand
* **Translator** – Legacy data transformation pipeline
* **Documentation** – Design-time validation and mapping

---

## Infrastructure (The Runtime Foundation)

A **HAPI FHIR JPA server** was deployed using **Docker** to eliminate dependency inconsistencies across systems (“dependency hell”).

Containerization abstracted the FHIR runtime from the underlying hardware, ensuring that the server behaved identically across different machines.
Port mapping was used to expose the container’s internal port to the host system, enabling local access to the FHIR REST API.

This approach ensured:

* Reproducibility
* Environment consistency
* Reliable validation of FHIR resources

---

## Rulebook (Semantic Governance)

FHIR is intentionally permissive by design.
Clinical safety and data consistency emerge not from the base standard alone, but from **local constraints and profiles**.

In this project, a Rulebook was authored using **FHIR Shorthand (FSH)** and compiled with **SUSHI** to generate FHIR-compliant JSON artifacts.

The Rulebook includes:

* A custom **Patient profile**
* A custom **Observation profile**
* A **ConceptMap** to normalize legacy gender values

This layer enforces semantic integrity, ensures interoperability, and prevents ambiguous or unsafe data representations.

---

## Translator (Legacy Data Migration)

Legacy RMHC data was available in a **flat CSV format**, combining patient demographics and clinical measurements in a single structure.

A **Python-based Translator** was implemented to:

* Convert each CSV row into a Patient resource
* Create corresponding Observation resources
* Establish relationships using UUID-based references
* Bundle all resources into a single **FHIR Transaction Bundle**

Transaction Bundles ensured **atomic ingestion**, guaranteeing that related resources were created together and preventing orphaned clinical data.

---

## Documentation (Source-to-Target Mapping)

A **Source-to-Target Mapping (STM)** document was prepared as a paper exercise prior to migration.

The STM defines:

* How each legacy CSV column maps to FHIR resources and elements
* Required transformations and fixed values
* Semantic normalization rules
* Referential integrity logic

This documentation served as a design validation step before implementing the Translator logic.

---

## Architectural Outcomes

This project reflects a shift from **data modelling** to **systems architecture**, emphasizing:

* Runtime behavior over static files
* Semantic governance over loose data exchange
* Atomic transactions over script-based ingestion
* Interoperability and safety over simple format conversion

---

## Conclusion

By combining containerized infrastructure, semantic rule authoring, atomic data ingestion, and formal documentation, this project demonstrates a scalable and standards-compliant approach to building a **FHIR-based healthcare data warehouse**.

---

## Acknowledgment

Sincere thanks to **Akash Sir** for his guidance and mentorship throughout this project.
His emphasis on system-level thinking and architectural clarity played a key role in shaping this work.

---

## Repository Structure

```
FHIR_Project
├── Infrastructure
├── Rulebook
├── Translator
├── Documentation
└── README.md
```

---

## Technologies Used

* HL7 FHIR R4
* HAPI FHIR Server
* Docker
* FHIR Shorthand (FSH)
* SUSHI Compiler
* Python
* JSON / CSV


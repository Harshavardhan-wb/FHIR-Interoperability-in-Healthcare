Profile: RMHCObservation
Parent: Observation
Id: rmhc-observation
Title: "RMHC Observation Profile"
Description: "Observation profile for clinical measurements migrated from RMHC legacy data."

* status 1..1
* status = #final

* subject 1..1
* subject only Reference(Patient)

* code 1..1
* code.text 1..1

* effective[x] 1..1
* effective[x] only dateTime

* value[x] 1..1
* value[x] only Quantity

* valueQuantity.unit 1..1
* valueQuantity.system = "http://unitsofmeasure.org"
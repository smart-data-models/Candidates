<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VehicleRegistrationCheck
================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-evr)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Vehicle Registration Compliance Check (era:VehicleRegistrationCheck's own definition, verbatim, in the source ontology): A verification result as executed by a competent body on a section of a legal reference. The check can be optional, positive or negative, and in the latter case, a restriction is expected. This Class is used to improve the link between verification outcomes and the verified scope of that process, and support its structured documentation. It must be used in the context of the Vehicle Registration process. Inherits attributes from era:Compliance (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VehicleRegistrationCheck'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `additionalOtherVehicleConditions[string]`: Identification of other applicable bilateral or multilateral agreements other than RIV, RIC, TEN, TEN-CW, TEN-GE, ….
- `hasNationalRegistrationProperty[uri]`: Links a vehicle registration case to a national-level registration property defined by a member state. Each member state may define its own set of such properties, identified by a national property identifier string. This avoids creating individual era: predicates for each member-state-specific registration field.
- `registeredCodedConditions[string]`: The coded conditions as stated during the Registration.
- `registeredManufacturingSerialNumber[string]`: The manufacturing serial or series number as stated during the Registration. May differ from the `era:manufacturingSerialNumber` of the Vehicle itself.
- `registeredManufacturingYear[integer]`: The manufacturing year as stated during the Registration. May differ from the `era:manufacturingYear` of the Vehicle itself. (xsd:gYear)
- `checkResult[uri]`: For a Compliance check, a structured expression of the result. Can detail and should be consistent with the boolean result under `isCompliant`. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `checkedRequirement[uri]`: For a Compliance check, the Requirement which was (globally or in part) checked by the Appropriate Body. Target type (Requirement) is not published as its own SDM model yet.
- `checkedSection[uri]`: For a Compliance check, the section of the Requirement which was individually checked by the Appropriate Body. The sections in scope of the verification are registered under each Requirement itself. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `complianceResult[uri]`: The outcome of a compliance check, expressed as a SKOS concept. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Compliance Check Result' SKOS concept scheme (http://data.europa.eu/949/concepts/compliance-check-result/ComplianceCheckResult), 7 concepts, enumerated below from era-skos.
- `isCompliant[boolean]`: For the verified section of a Requirement: true when fully compliant, false in other cases (in which a clarifying Restriction is possible)
- `isOptional[boolean]`: Indicates whether a compliance check concerns an optional function or optional requirement.
- `statement[string]`: Any statement on the Compliance, like e.g. those typically filled in on checklists, annexed to the Permission
- `withRestriction[uri]`: when taken into account in the final act to be permitted, can be accepted if the conditions of the Restriction are fully answered to Target type (Restriction) is not published as its own SDM model yet.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `type`
<!-- /35-RequiredProperties -->

<!-- 40-NotesYaml -->
<!-- /40-NotesYaml -->

<!-- 50-DataModelHeader -->
## Data Model description of properties

Sorted alphabetically (click for details)
<!-- /50-DataModelHeader -->

<!-- 60-ModelYaml -->
<details><summary><strong>full yaml details</strong></summary>

```yaml
VehicleRegistrationCheck:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - VehicleRegistrationCheck
      description: NGSI-LD Entity type. It must be equal to 'VehicleRegistrationCheck'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    source:
      type: string
      description: A sequence of characters giving the source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    additionalOtherVehicleConditions:
      type: string
      description: Identification of other applicable bilateral or multilateral agreements other than RIV, RIC, TEN, TEN-CW, TEN-GE, ….
      x-ngsi:
        type: Property
    hasNationalRegistrationProperty:
      type: string
      format: uri
      description: 'Links a vehicle registration case to a national-level registration property defined by a member state. Each member state may define its own set of such properties, identified by a national property identifier string. This avoids creating individual era: predicates for each member-state-specific registration field.'
      x-ngsi:
        type: Relationship
    registeredCodedConditions:
      type: string
      description: The coded conditions as stated during the Registration.
      x-ngsi:
        type: Property
    registeredManufacturingSerialNumber:
      type: string
      description: The manufacturing serial or series number as stated during the Registration. May differ from the `era:manufacturingSerialNumber` of the Vehicle itself.
      x-ngsi:
        type: Property
    registeredManufacturingYear:
      type: integer
      description: The manufacturing year as stated during the Registration. May differ from the `era:manufacturingYear` of the Vehicle itself. (xsd:gYear)
      x-ngsi:
        type: Property
    checkResult:
      type: string
      format: uri
      description: 'For a Compliance check, a structured expression of the result. Can detail and should be consistent with the boolean result under `isCompliant`. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    checkedRequirement:
      type: string
      format: uri
      description: For a Compliance check, the Requirement which was (globally or in part) checked by the Appropriate Body. Target type (Requirement) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    checkedSection:
      type: string
      format: uri
      description: 'For a Compliance check, the section of the Requirement which was individually checked by the Appropriate Body. The sections in scope of the verification are registered under each Requirement itself. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    complianceResult:
      type: string
      format: uri
      description: 'The outcome of a compliance check, expressed as a SKOS concept. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Compliance Check Result'' SKOS concept scheme (http://data.europa.eu/949/concepts/compliance-check-result/ComplianceCheckResult), 7 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/compliance-check-result/FullyCompliant
      - http://data.europa.eu/949/concepts/compliance-check-result/NotCompliant_Derogation_Art7a
      - http://data.europa.eu/949/concepts/compliance-check-result/NotCompliant_Derogation_Art7b
      - http://data.europa.eu/949/concepts/compliance-check-result/NotCompliant_Derogation_Art7c
      - http://data.europa.eu/949/concepts/compliance-check-result/NotCompliant_Derogation_Art7d
      - http://data.europa.eu/949/concepts/compliance-check-result/NotCompliant_Derogation_Art7e
      - http://data.europa.eu/949/concepts/compliance-check-result/PartiallyCompliant
    isCompliant:
      type: boolean
      description: 'For the verified section of a Requirement: true when fully compliant, false in other cases (in which a clarifying Restriction is possible)'
      x-ngsi:
        type: Property
    isOptional:
      type: boolean
      description: Indicates whether a compliance check concerns an optional function or optional requirement.
      x-ngsi:
        type: Property
    statement:
      type: string
      description: Any statement on the Compliance, like e.g. those typically filled in on checklists, annexed to the Permission
      x-ngsi:
        type: Property
    withRestriction:
      type: string
      format: uri
      description: when taken into account in the final act to be permitted, can be accepted if the conditions of the Restriction are fully answered to Target type (Restriction) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
  type: object
  description: |-
    Vehicle Registration Compliance Check (era:VehicleRegistrationCheck's own definition, verbatim, in the source ontology): A verification result as executed by a competent body on a section of a legal reference. The check can be optional, positive or negative, and in the latter case, a restriction is expected.

    This Class is used to improve the link between verification outcomes and the verified scope of that process, and support its structured documentation.

    It must be used in the context of the Vehicle Registration process. Inherits attributes from era:Compliance (inlined here rather than via schema $ref, per this repo's convention).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,EVR,Railway,VehicleRegister
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/VehicleRegistrationCheck/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-evr
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### VehicleRegistrationCheck NGSI-v2 key-values Example

Here is an example of a VehicleRegistrationCheck in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleRegistrationCheck:vrch1",
  "type": "VehicleRegistrationCheck",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "additionalOtherVehicleConditions": "None beyond those listed in the registration.",
  "hasNationalRegistrationProperty": "urn:ngsi-ld:NationalRegistrationProperty:nrp1",
  "registeredCodedConditions": "None",
  "registeredManufacturingSerialNumber": "FR-2026-X40-0001",
  "registeredManufacturingYear": 2026,
  "checkResult": "http://data.europa.eu/949/concepts/check-result/1",
  "checkedRequirement": "urn:ngsi-ld:Requirement:ref1",
  "checkedSection": "http://data.europa.eu/949/concepts/checked-section/1",
  "complianceResult": "http://data.europa.eu/949/concepts/compliance-check-result/FullyCompliant",
  "isCompliant": true,
  "isOptional": true,
  "statement": "Statement",
  "withRestriction": "urn:ngsi-ld:Restriction:restriction1"
}
```

</details>

#### VehicleRegistrationCheck NGSI-v2 normalized Example

Here is an example of a VehicleRegistrationCheck in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleRegistrationCheck:vrch1",
  "type": "VehicleRegistrationCheck",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "European Union Agency for Railways (ERA)"
  },
  "additionalOtherVehicleConditions": {
    "type": "Text",
    "value": "None beyond those listed in the registration."
  },
  "hasNationalRegistrationProperty": {
    "type": "URL",
    "value": "urn:ngsi-ld:NationalRegistrationProperty:nrp1"
  },
  "registeredCodedConditions": {
    "type": "Text",
    "value": "None"
  },
  "registeredManufacturingSerialNumber": {
    "type": "Text",
    "value": "FR-2026-X40-0001"
  },
  "registeredManufacturingYear": {
    "type": "Number",
    "value": 2026
  },
  "checkResult": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/check-result/1"
  },
  "checkedRequirement": {
    "type": "URL",
    "value": "urn:ngsi-ld:Requirement:ref1"
  },
  "checkedSection": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/checked-section/1"
  },
  "complianceResult": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/compliance-check-result/FullyCompliant"
  },
  "isCompliant": {
    "type": "Boolean",
    "value": true
  },
  "isOptional": {
    "type": "Boolean",
    "value": true
  },
  "statement": {
    "type": "Text",
    "value": "Statement"
  },
  "withRestriction": {
    "type": "URL",
    "value": "urn:ngsi-ld:Restriction:restriction1"
  }
}
```

</details>

#### VehicleRegistrationCheck NGSI-LD key-values Example

Here is an example of a VehicleRegistrationCheck in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleRegistrationCheck:vrch1",
  "type": "VehicleRegistrationCheck",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "additionalOtherVehicleConditions": "None beyond those listed in the registration.",
  "hasNationalRegistrationProperty": "urn:ngsi-ld:NationalRegistrationProperty:nrp1",
  "registeredCodedConditions": "None",
  "registeredManufacturingSerialNumber": "FR-2026-X40-0001",
  "registeredManufacturingYear": 2026,
  "checkResult": "http://data.europa.eu/949/concepts/check-result/1",
  "checkedRequirement": "urn:ngsi-ld:Requirement:ref1",
  "checkedSection": "http://data.europa.eu/949/concepts/checked-section/1",
  "complianceResult": "http://data.europa.eu/949/concepts/compliance-check-result/FullyCompliant",
  "isCompliant": true,
  "isOptional": true,
  "statement": "Statement",
  "withRestriction": "urn:ngsi-ld:Restriction:restriction1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/VehicleRegistrationCheck/context.jsonld"
  ]
}
```

</details>

#### VehicleRegistrationCheck NGSI-LD normalized Example

Here is an example of a VehicleRegistrationCheck in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleRegistrationCheck:vrch1",
  "type": "VehicleRegistrationCheck",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "European Union Agency for Railways (ERA)"
  },
  "additionalOtherVehicleConditions": {
    "type": "Property",
    "value": "None beyond those listed in the registration."
  },
  "hasNationalRegistrationProperty": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NationalRegistrationProperty:nrp1"
  },
  "registeredCodedConditions": {
    "type": "Property",
    "value": "None"
  },
  "registeredManufacturingSerialNumber": {
    "type": "Property",
    "value": "FR-2026-X40-0001"
  },
  "registeredManufacturingYear": {
    "type": "Property",
    "value": 2026
  },
  "checkResult": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/check-result/1"
  },
  "checkedRequirement": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Requirement:ref1"
  },
  "checkedSection": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/checked-section/1"
  },
  "complianceResult": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/compliance-check-result/FullyCompliant"
  },
  "isCompliant": {
    "type": "Property",
    "value": true
  },
  "isOptional": {
    "type": "Property",
    "value": true
  },
  "statement": {
    "type": "Property",
    "value": "Statement"
  },
  "withRestriction": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Restriction:restriction1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/VehicleRegistrationCheck/context.jsonld"
  ]
}
```

</details>
<!-- /80-Examples -->

<!-- 90-FooterNotes -->
<!-- /90-FooterNotes -->

<!-- 95-Units -->
See [FAQ 10](https://smartdatamodels.org/index.php/faqs/) to get an answer on how to deal with magnitude units
<!-- /95-Units -->

<!-- 97-LastFooter -->
---
[Smart Data Models](https://smartdatamodels.org) +++ [Contribution Manual](https://bit.ly/contribution_manual) +++ [About](https://bit.ly/Introduction_SDM)
<!-- /97-LastFooter -->

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VehicleRegistrationCase
===============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-evr)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Vehicle Registration Case (era:VehicleRegistrationCase's own definition, verbatim, in the source ontology): Vehicle Registrations can be created and modified using a specific Registration Case as listed in `3.2.2. Registration cases` of the EVR Decision. Each registration case will have as its scope: - a set of vehicles of which the registration needs creating/updating. - if present, the authorisation delivered for these vehicles and/or vehicle type to which they belong. Inherits attributes from era:Case (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VehicleRegistrationCase'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `additionalVehicleConditions[uri]`: Identification of applicable bilateral or multilateral agreements such as RIV, RIC, TEN, TEN-CW, TEN-GE, …. Other conditions can be added elsewhere. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'International Vehicle Agreements' SKOS concept scheme (http://data.europa.eu/949/concepts/international-vehicle-agreements/InternationalVehicleAgreements), 5 concepts, enumerated below from era-skos.
- `hasNationalRegistrationProperty[uri]`: Links a vehicle registration case to a national-level registration property defined by a member state. Each member state may define its own set of such properties, identified by a national property identifier string. This avoids creating individual era: predicates for each member-state-specific registration field.
- `registeringMemberState[uri]`: Indicates the member state where a vehicle type has been registered. Not to be confused with Area Of Use of the registration (deduced from the authorisation). Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `registrationCaseType[uri]`: Type of registration case according to Annex 2 - 3.2.2 Registration Cases (e.g., new registration, modification, change of ECM). Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Vehicle authorisation cases' SKOS concept scheme (http://data.europa.eu/949/concepts/vr-regcases/VehicleRegistrationCase), 18 concepts, enumerated below from era-skos.
- `vehicleDependentCondition[uri]`: Conditions for use of the vehicle and other restrictions on how the vehicle may be used
- `verificationCCS[string]`: Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250.
- `verificationRSTWAG[string]`: Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250.
- `concerns[uri]`: holds as material content, constitutes, embodies the material components of the Scope. Target type (Scope) is not published as its own SDM model yet.
- `constitutes[uri]`: forms a complete, independent, possibly sole part of a request Target type (Request) is not published as its own SDM model yet.
- `permissionType[uri]`: the detailed process which constitutes this Case's permission conditions Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `status[uri]`: the status of the Request, or constituting Case(s), as it is being treated by the PermittingBody Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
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
VehicleRegistrationCase:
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
      - VehicleRegistrationCase
      description: NGSI-LD Entity type. It must be equal to 'VehicleRegistrationCase'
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
    additionalVehicleConditions:
      type: string
      format: uri
      description: 'Identification of applicable bilateral or multilateral agreements such as RIV, RIC, TEN, TEN-CW, TEN-GE, …. Other conditions can be added elsewhere. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''International Vehicle Agreements'' SKOS concept scheme (http://data.europa.eu/949/concepts/international-vehicle-agreements/InternationalVehicleAgreements), 5 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/international-vehicle-agreements/RIC
      - http://data.europa.eu/949/concepts/international-vehicle-agreements/RIV
      - http://data.europa.eu/949/concepts/international-vehicle-agreements/TEN
      - http://data.europa.eu/949/concepts/international-vehicle-agreements/TEN-CW
      - http://data.europa.eu/949/concepts/international-vehicle-agreements/TEN-GE
    hasNationalRegistrationProperty:
      type: string
      format: uri
      description: 'Links a vehicle registration case to a national-level registration property defined by a member state. Each member state may define its own set of such properties, identified by a national property identifier string. This avoids creating individual era: predicates for each member-state-specific registration field.'
      x-ngsi:
        type: Relationship
    registeringMemberState:
      type: string
      format: uri
      description: 'Indicates the member state where a vehicle type has been registered. Not to be confused with Area Of Use of the registration (deduced from the authorisation). Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    registrationCaseType:
      type: string
      format: uri
      description: 'Type of registration case according to Annex 2 - 3.2.2 Registration Cases (e.g., new registration, modification, change of ECM). Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Vehicle authorisation cases'' SKOS concept scheme (http://data.europa.eu/949/concepts/vr-regcases/VehicleRegistrationCase), 18 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/vr-regcases/CHANGE_ECM
      - http://data.europa.eu/949/concepts/vr-regcases/CHANGE_EVN_EXT
      - http://data.europa.eu/949/concepts/vr-regcases/CHANGE_EVN_TECHNICAL_CHANGE
      - http://data.europa.eu/949/concepts/vr-regcases/CHANGE_KEEPER
      - http://data.europa.eu/949/concepts/vr-regcases/CHANGE_OWNER
      - http://data.europa.eu/949/concepts/vr-regcases/CORRECT_AMEND
      - http://data.europa.eu/949/concepts/vr-regcases/LEGACY_SYSTEM
      - http://data.europa.eu/949/concepts/vr-regcases/LEGACY_UPDATE_ORG
      - http://data.europa.eu/949/concepts/vr-regcases/NEW
      - http://data.europa.eu/949/concepts/vr-regcases/NEW-8
      - http://data.europa.eu/949/concepts/vr-regcases/NEW_FOREIGN
      - http://data.europa.eu/949/concepts/vr-regcases/NEW_IMPORT
      - http://data.europa.eu/949/concepts/vr-regcases/PRERESERVE
      - http://data.europa.eu/949/concepts/vr-regcases/REACTIVATION
      - http://data.europa.eu/949/concepts/vr-regcases/SUSPENSION
      - http://data.europa.eu/949/concepts/vr-regcases/UPDATE
      - http://data.europa.eu/949/concepts/vr-regcases/UPDATE_FOREIGN
      - http://data.europa.eu/949/concepts/vr-regcases/WITHDRAWAL
    vehicleDependentCondition:
      type: string
      format: uri
      description: Conditions for use of the vehicle and other restrictions on how the vehicle may be used
      x-ngsi:
        type: Relationship
    verificationCCS:
      type: string
      description: Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250.
      x-ngsi:
        type: Property
    verificationRSTWAG:
      type: string
      description: Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250.
      x-ngsi:
        type: Property
    concerns:
      type: string
      format: uri
      description: holds as material content, constitutes, embodies the material components of the Scope. Target type (Scope) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    constitutes:
      type: string
      format: uri
      description: forms a complete, independent, possibly sole part of a request Target type (Request) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    permissionType:
      type: string
      format: uri
      description: 'the detailed process which constitutes this Case''s permission conditions Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    status:
      type: string
      format: uri
      description: 'the status of the Request, or constituting Case(s), as it is being treated by the PermittingBody Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
  type: object
  description: |-
    Vehicle Registration Case (era:VehicleRegistrationCase's own definition, verbatim, in the source ontology): Vehicle Registrations can be created and modified using a specific Registration Case as listed in `3.2.2.   Registration cases` of the EVR Decision.

    Each registration case will have as its scope:
    - a set of vehicles of which the registration needs creating/updating.
    - if present, the authorisation delivered for these vehicles and/or vehicle type to which they belong. Inherits attributes from era:Case (inlined here rather than via schema $ref, per this repo's convention).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,EVR,Railway,VehicleRegister
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/VehicleRegistrationCase/schema.json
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

#### VehicleRegistrationCase NGSI-v2 key-values Example

Here is an example of a VehicleRegistrationCase in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleRegistrationCase:vrc1",
  "type": "VehicleRegistrationCase",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "additionalVehicleConditions": "http://data.europa.eu/949/concepts/international-vehicle-agreements/RIC",
  "hasNationalRegistrationProperty": "urn:ngsi-ld:NationalRegistrationProperty:nrp1",
  "registeringMemberState": "http://data.europa.eu/949/concepts/registering-member-state/FR",
  "registrationCaseType": "http://data.europa.eu/949/concepts/vr-regcases/CHANGE_ECM",
  "vehicleDependentCondition": "urn:ngsi-ld:VehicleRegistrationCheck:vrch1",
  "verificationCCS": "Verification C C S",
  "verificationRSTWAG": "Verification R S T W A G",
  "concerns": "urn:ngsi-ld:Scope:ref1",
  "constitutes": "urn:ngsi-ld:Request:req1",
  "permissionType": "http://data.europa.eu/949/concepts/permission-type/1",
  "status": "http://data.europa.eu/949/concepts/status/1"
}
```

</details>

#### VehicleRegistrationCase NGSI-v2 normalized Example

Here is an example of a VehicleRegistrationCase in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleRegistrationCase:vrc1",
  "type": "VehicleRegistrationCase",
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
  "additionalVehicleConditions": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/international-vehicle-agreements/RIC"
  },
  "hasNationalRegistrationProperty": {
    "type": "URL",
    "value": "urn:ngsi-ld:NationalRegistrationProperty:nrp1"
  },
  "registeringMemberState": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/registering-member-state/FR"
  },
  "registrationCaseType": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/vr-regcases/CHANGE_ECM"
  },
  "vehicleDependentCondition": {
    "type": "URL",
    "value": "urn:ngsi-ld:VehicleRegistrationCheck:vrch1"
  },
  "verificationCCS": {
    "type": "Text",
    "value": "Verification C C S"
  },
  "verificationRSTWAG": {
    "type": "Text",
    "value": "Verification R S T W A G"
  },
  "concerns": {
    "type": "URL",
    "value": "urn:ngsi-ld:Scope:ref1"
  },
  "constitutes": {
    "type": "URL",
    "value": "urn:ngsi-ld:Request:req1"
  },
  "permissionType": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/permission-type/1"
  },
  "status": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/status/1"
  }
}
```

</details>

#### VehicleRegistrationCase NGSI-LD key-values Example

Here is an example of a VehicleRegistrationCase in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleRegistrationCase:vrc1",
  "type": "VehicleRegistrationCase",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "additionalVehicleConditions": "http://data.europa.eu/949/concepts/international-vehicle-agreements/RIC",
  "hasNationalRegistrationProperty": "urn:ngsi-ld:NationalRegistrationProperty:nrp1",
  "registeringMemberState": "http://data.europa.eu/949/concepts/registering-member-state/FR",
  "registrationCaseType": "http://data.europa.eu/949/concepts/vr-regcases/CHANGE_ECM",
  "vehicleDependentCondition": "urn:ngsi-ld:VehicleRegistrationCheck:vrch1",
  "verificationCCS": "Verification C C S",
  "verificationRSTWAG": "Verification R S T W A G",
  "concerns": "urn:ngsi-ld:Scope:ref1",
  "constitutes": "urn:ngsi-ld:Request:req1",
  "permissionType": "http://data.europa.eu/949/concepts/permission-type/1",
  "status": "http://data.europa.eu/949/concepts/status/1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/VehicleRegistrationCase/context.jsonld"
  ]
}
```

</details>

#### VehicleRegistrationCase NGSI-LD normalized Example

Here is an example of a VehicleRegistrationCase in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleRegistrationCase:vrc1",
  "type": "VehicleRegistrationCase",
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
  "additionalVehicleConditions": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/international-vehicle-agreements/RIC"
  },
  "hasNationalRegistrationProperty": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NationalRegistrationProperty:nrp1"
  },
  "registeringMemberState": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/registering-member-state/FR"
  },
  "registrationCaseType": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/vr-regcases/CHANGE_ECM"
  },
  "vehicleDependentCondition": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:VehicleRegistrationCheck:vrch1"
  },
  "verificationCCS": {
    "type": "Property",
    "value": "Verification C C S"
  },
  "verificationRSTWAG": {
    "type": "Property",
    "value": "Verification R S T W A G"
  },
  "concerns": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Scope:ref1"
  },
  "constitutes": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Request:req1"
  },
  "permissionType": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/permission-type/1"
  },
  "status": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/status/1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/VehicleRegistrationCase/context.jsonld"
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

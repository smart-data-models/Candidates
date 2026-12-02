<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VehicleRegistration
===========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-evr)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Vehicle Registration (era:VehicleRegistration's own definition, verbatim, in the source ontology): Vehicle Registration serves to ensure traceability of vehicles and their history: vehicles should be registered under a European vehicle number in a vehicle register. Each member state designated a registration entity responsible for the registering of vehicles and the processing and update of information in relation to vehicles that entity has registered in the European Vehicle Register. A vehicle registration groups the information for a (set of) vehicle(s) as in Appendix 4 of Commission Implementing Decision (EU) 2018/1614 of 25 October 2018. Inherits attributes from era:Permission (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VehicleRegistration'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `permissionStatus[uri]`: the status of the Permission, from a controlled Vocabulary, expressing how it evolves from being drafted to being valid and eventually possibly revoked/withdrawn. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `permits[uri]`: the process, activity, role or other scope which the Permission allows to the Requesting Body to execute or hold Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `requestedIn[uri]`: aiming to be enabled to act as covered by the Permission and its conditions, by issuing Target type (Request) is not published as its own SDM model yet.
- `submittedIn[uri]`: The submission of a permission or evidence to a case Target type (Case) is not published as its own SDM model yet.
- `valid[uri]`: valid during a certain time Target type (Interval) is not published as its own SDM model yet.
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
VehicleRegistration:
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
      - VehicleRegistration
      description: NGSI-LD Entity type. It must be equal to 'VehicleRegistration'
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
    permissionStatus:
      type: string
      format: uri
      description: 'the status of the Permission, from a controlled Vocabulary, expressing how it evolves from being drafted to being valid and eventually possibly revoked/withdrawn. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    permits:
      type: string
      format: uri
      description: 'the process, activity, role or other scope which the Permission allows to the Requesting Body to execute or hold Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    requestedIn:
      type: string
      format: uri
      description: aiming to be enabled to act as covered by the Permission and its conditions, by issuing Target type (Request) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    submittedIn:
      type: string
      format: uri
      description: The submission of a permission or evidence to a case Target type (Case) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    valid:
      type: string
      format: uri
      description: valid during a certain time Target type (Interval) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
  type: object
  description: |-
    Vehicle Registration (era:VehicleRegistration's own definition, verbatim, in the source ontology): Vehicle Registration serves to ensure traceability of vehicles and their history: vehicles should be registered under a European vehicle number in a vehicle register. Each
    member state designated a registration entity responsible for the registering of vehicles and the processing and update of information in relation to vehicles that entity has registered in the European Vehicle Register.

    A vehicle registration groups the information for a (set of) vehicle(s) as in Appendix 4 of Commission Implementing Decision (EU) 2018/1614 of 25 October 2018. Inherits attributes from era:Permission (inlined here rather than via schema $ref, per this repo's convention).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,EVR,Railway,VehicleRegister
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/VehicleRegistration/schema.json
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

#### VehicleRegistration NGSI-v2 key-values Example

Here is an example of a VehicleRegistration in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleRegistration:vr1",
  "type": "VehicleRegistration",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "permissionStatus": "http://data.europa.eu/949/concepts/permission-status/Granted",
  "permits": "http://data.europa.eu/949/concepts/permits/PlaceOnMarket",
  "requestedIn": "urn:ngsi-ld:Request:req1",
  "submittedIn": "urn:ngsi-ld:Case:case1",
  "valid": "urn:ngsi-ld:Interval:ref1"
}
```

</details>

#### VehicleRegistration NGSI-v2 normalized Example

Here is an example of a VehicleRegistration in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleRegistration:vr1",
  "type": "VehicleRegistration",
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
  "permissionStatus": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/permission-status/Granted"
  },
  "permits": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/permits/PlaceOnMarket"
  },
  "requestedIn": {
    "type": "URL",
    "value": "urn:ngsi-ld:Request:req1"
  },
  "submittedIn": {
    "type": "URL",
    "value": "urn:ngsi-ld:Case:case1"
  },
  "valid": {
    "type": "URL",
    "value": "urn:ngsi-ld:Interval:ref1"
  }
}
```

</details>

#### VehicleRegistration NGSI-LD key-values Example

Here is an example of a VehicleRegistration in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleRegistration:vr1",
  "type": "VehicleRegistration",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "permissionStatus": "http://data.europa.eu/949/concepts/permission-status/Granted",
  "permits": "http://data.europa.eu/949/concepts/permits/PlaceOnMarket",
  "requestedIn": "urn:ngsi-ld:Request:req1",
  "submittedIn": "urn:ngsi-ld:Case:case1",
  "valid": "urn:ngsi-ld:Interval:ref1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/VehicleRegistration/context.jsonld"
  ]
}
```

</details>

#### VehicleRegistration NGSI-LD normalized Example

Here is an example of a VehicleRegistration in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleRegistration:vr1",
  "type": "VehicleRegistration",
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
  "permissionStatus": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/permission-status/Granted"
  },
  "permits": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/permits/PlaceOnMarket"
  },
  "requestedIn": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Request:req1"
  },
  "submittedIn": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Case:case1"
  },
  "valid": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Interval:ref1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/VehicleRegistration/context.jsonld"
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

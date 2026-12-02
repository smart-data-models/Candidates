<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VehicleTypeAuthorisation
================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-eratv)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Vehicle Type Authorisation (era:VehicleTypeAuthorisation's own definition, verbatim, in the source ontology): (16) the decision issued by the authorising entity based on reasonable assurance that the applicant and the entities involved in the design, manufacture, verification and validation of the vehicle type have fulfilled their obligations and responsibilities in order to ensure conformity with the essential requirements of the applicable legislation enabling that a vehicle manufactured according to this design may be placed on the market and may be used safely in the area of use of the vehicle type according to the conditions for use of the vehicle and other restrictions, when applicable, specified in the vehicle type authorisation and to be applied to all vehicle authorised in conformity to this type; Inherits attributes from era:Permission (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VehicleTypeAuthorisation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `vehicleTypeAuthorisationHolder[uri]`: Indicates the vehicle type authorisation holder. Target type (OrganisationRole) is published under the era-rinf standard.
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
VehicleTypeAuthorisation:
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
      - VehicleTypeAuthorisation
      description: NGSI-LD Entity type. It must be equal to 'VehicleTypeAuthorisation'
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
    vehicleTypeAuthorisationHolder:
      type: string
      format: uri
      description: Indicates the vehicle type authorisation holder. Target type (OrganisationRole) is published under the era-rinf standard.
      x-ngsi:
        type: Relationship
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
    Vehicle Type Authorisation (era:VehicleTypeAuthorisation's own definition, verbatim, in the source ontology): (16) the decision issued by the authorising entity based on reasonable assurance that the applicant and the entities involved in the design,
    manufacture, verification and validation of the vehicle type have fulfilled their obligations and responsibilities in order to ensure conformity with the essential
    requirements of the applicable legislation enabling that a vehicle manufactured according to this design may be placed on the market and may be used safely in the
    area of use of the vehicle type according to the conditions for use of the vehicle and other restrictions, when applicable, specified in the vehicle type authorisation
    and to be applied to all vehicle authorised in conformity to this type; Inherits attributes from era:Permission (inlined here rather than via schema $ref, per this repo's convention).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,ERATV,Railway,VehicleType
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeAuthorisation/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-eratv
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### VehicleTypeAuthorisation NGSI-v2 key-values Example

Here is an example of a VehicleTypeAuthorisation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisation:vta1",
  "type": "VehicleTypeAuthorisation",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "vehicleTypeAuthorisationHolder": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "permissionStatus": "http://data.europa.eu/949/concepts/permission-status/1",
  "permits": "http://data.europa.eu/949/concepts/permits/1",
  "requestedIn": "urn:ngsi-ld:Request:ref1",
  "submittedIn": "urn:ngsi-ld:Case:ref1",
  "valid": "urn:ngsi-ld:Interval:ref1"
}
```

</details>

#### VehicleTypeAuthorisation NGSI-v2 normalized Example

Here is an example of a VehicleTypeAuthorisation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisation:vta1",
  "type": "VehicleTypeAuthorisation",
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
  "vehicleTypeAuthorisationHolder": {
    "type": "URL",
    "value": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "permissionStatus": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/permission-status/1"
  },
  "permits": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/permits/1"
  },
  "requestedIn": {
    "type": "URL",
    "value": "urn:ngsi-ld:Request:ref1"
  },
  "submittedIn": {
    "type": "URL",
    "value": "urn:ngsi-ld:Case:ref1"
  },
  "valid": {
    "type": "URL",
    "value": "urn:ngsi-ld:Interval:ref1"
  }
}
```

</details>

#### VehicleTypeAuthorisation NGSI-LD key-values Example

Here is an example of a VehicleTypeAuthorisation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisation:vta1",
  "type": "VehicleTypeAuthorisation",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "vehicleTypeAuthorisationHolder": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "permissionStatus": "http://data.europa.eu/949/concepts/permission-status/1",
  "permits": "http://data.europa.eu/949/concepts/permits/1",
  "requestedIn": "urn:ngsi-ld:Request:ref1",
  "submittedIn": "urn:ngsi-ld:Case:ref1",
  "valid": "urn:ngsi-ld:Interval:ref1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeAuthorisation/context.jsonld"
  ]
}
```

</details>

#### VehicleTypeAuthorisation NGSI-LD normalized Example

Here is an example of a VehicleTypeAuthorisation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisation:vta1",
  "type": "VehicleTypeAuthorisation",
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
  "vehicleTypeAuthorisationHolder": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "permissionStatus": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/permission-status/1"
  },
  "permits": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/permits/1"
  },
  "requestedIn": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Request:ref1"
  },
  "submittedIn": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Case:ref1"
  },
  "valid": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Interval:ref1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeAuthorisation/context.jsonld"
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

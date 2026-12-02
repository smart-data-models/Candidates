<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VehicleTypeAuthorisationApplication
===========================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-eratv)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Vehicle Type Authorisation Case (era:VehicleTypeAuthorisationApplication's own definition, verbatim, in the source ontology): The request, as submitted by the Applicant in line with (EU)2018/545, to allow the vehicle type authorisation and/or the vehicle authorisation for placing on the market. The application consists of one or more authorisation cases as described in Art. 14 of (EU)2018/545, and for authorisations before the Fourth Railway Package, a HistoricalAuthorisationCase must be used. The outcome of the application process is a `era:VehicleAuthorisation` or `era:VehicleTypeAuthorisation`. Inherits attributes from era:Request (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VehicleTypeAuthorisationApplication'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `isPreEngagementApplication[boolean]`: Determines if the Application for Vehicle (Type) Authorisation is determining a preEngagementBaseline, and not yet the authorisation itself.
- `preEngagementBaseline[uri]`: Denotes the opinion on the approach proposed by the applicant in the pre-engagement application, including a determination of the version of the TSIs and national rules that are to be applied for the subsequent application for authorisation Target type (Document) is published under the era-rinf standard.
- `constitutedBy[uri]`: holds as a complete, independent, possibly sole part, embodies as one element of potentially more Target type (Case) is not published as its own SDM model yet.
- `requestFor[uri]`: aiming to be enabled to act as covered by the Permission and its conditions, by receiving Target type (Permission) is not published as its own SDM model yet.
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
VehicleTypeAuthorisationApplication:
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
      - VehicleTypeAuthorisationApplication
      description: NGSI-LD Entity type. It must be equal to 'VehicleTypeAuthorisationApplication'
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
    isPreEngagementApplication:
      type: boolean
      description: Determines if the Application for Vehicle (Type) Authorisation is determining a preEngagementBaseline, and not yet the authorisation itself.
      x-ngsi:
        type: Property
    preEngagementBaseline:
      type: string
      format: uri
      description: Denotes the opinion on the approach proposed by the applicant in the pre-engagement application, including a determination of the version of the TSIs and national rules that are to be applied for the subsequent application for authorisation Target type (Document) is published under the era-rinf standard.
      x-ngsi:
        type: Relationship
    constitutedBy:
      type: string
      format: uri
      description: holds as a complete, independent, possibly sole part, embodies as one element of potentially more Target type (Case) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    requestFor:
      type: string
      format: uri
      description: aiming to be enabled to act as covered by the Permission and its conditions, by receiving Target type (Permission) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    status:
      type: string
      format: uri
      description: 'the status of the Request, or constituting Case(s), as it is being treated by the PermittingBody Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
  type: object
  description: |-
    Vehicle Type Authorisation Case (era:VehicleTypeAuthorisationApplication's own definition, verbatim, in the source ontology): The request, as submitted by the Applicant in line with (EU)2018/545, to allow the vehicle type authorisation and/or the vehicle authorisation for placing on the market.
    The application consists of one or more authorisation cases as described in Art. 14 of (EU)2018/545, and for authorisations before the Fourth Railway Package, a HistoricalAuthorisationCase must be used.

    The outcome of the application process is a `era:VehicleAuthorisation` or `era:VehicleTypeAuthorisation`. Inherits attributes from era:Request (inlined here rather than via schema $ref, per this repo's convention).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,ERATV,Railway,VehicleType
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeAuthorisationApplication/schema.json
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

#### VehicleTypeAuthorisationApplication NGSI-v2 key-values Example

Here is an example of a VehicleTypeAuthorisationApplication in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisationApplication:vtaa1",
  "type": "VehicleTypeAuthorisationApplication",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "isPreEngagementApplication": true,
  "preEngagementBaseline": "urn:ngsi-ld:Document:doc1",
  "constitutedBy": "urn:ngsi-ld:Case:ref1",
  "requestFor": "urn:ngsi-ld:Permission:ref1",
  "status": "http://data.europa.eu/949/concepts/status/1"
}
```

</details>

#### VehicleTypeAuthorisationApplication NGSI-v2 normalized Example

Here is an example of a VehicleTypeAuthorisationApplication in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisationApplication:vtaa1",
  "type": "VehicleTypeAuthorisationApplication",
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
  "isPreEngagementApplication": {
    "type": "Boolean",
    "value": true
  },
  "preEngagementBaseline": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "constitutedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:Case:ref1"
  },
  "requestFor": {
    "type": "URL",
    "value": "urn:ngsi-ld:Permission:ref1"
  },
  "status": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/status/1"
  }
}
```

</details>

#### VehicleTypeAuthorisationApplication NGSI-LD key-values Example

Here is an example of a VehicleTypeAuthorisationApplication in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisationApplication:vtaa1",
  "type": "VehicleTypeAuthorisationApplication",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "isPreEngagementApplication": true,
  "preEngagementBaseline": "urn:ngsi-ld:Document:doc1",
  "constitutedBy": "urn:ngsi-ld:Case:ref1",
  "requestFor": "urn:ngsi-ld:Permission:ref1",
  "status": "http://data.europa.eu/949/concepts/status/1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeAuthorisationApplication/context.jsonld"
  ]
}
```

</details>

#### VehicleTypeAuthorisationApplication NGSI-LD normalized Example

Here is an example of a VehicleTypeAuthorisationApplication in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisationApplication:vtaa1",
  "type": "VehicleTypeAuthorisationApplication",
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
  "isPreEngagementApplication": {
    "type": "Property",
    "value": true
  },
  "preEngagementBaseline": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "constitutedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Case:ref1"
  },
  "requestFor": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Permission:ref1"
  },
  "status": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/status/1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeAuthorisationApplication/context.jsonld"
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

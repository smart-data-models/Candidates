<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PublicService
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4city)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4city/PublicService. A service which is provided by government either directly (through the public sector) or by financing provision of services (definition taken from Wikipedia, https://en.wikipedia.org/wiki/Public_service). Subclass and specialization of cpsv:PublicService (http://purl.org/vocab/cpsv#PublicService, from the ISA2 Core Public Service Vocabulary), restricted so that cpsv:physicallyAvailableAt only ever points to a s4city:AdministrativeArea and s4city:involvesFacility only ever points to a s4city:Facility.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PublicService'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasName[string]`: Name of the public service. Model: [https://saref.etsi.org/saref4city/hasName](https://saref.etsi.org/saref4city/hasName)
- `hasDescription[string]`: Natural-language description of the public service. Model: [https://saref.etsi.org/saref4city/hasDescription](https://saref.etsi.org/saref4city/hasDescription)
- `isAvailableInLanguage[array]`: The dc:LinguisticSystem(s) (language resource URIs, e.g. from the Lexvo linguistic-system vocabulary) the service is available in. Model: [https://saref.etsi.org/saref4city/isAvailableInLanguage](https://saref.etsi.org/saref4city/isAvailableInLanguage)
- `involvesFacility[array]`: The Facility(-ies) the service is provided at. Model: [https://saref.etsi.org/saref4city/involvesFacility](https://saref.etsi.org/saref4city/involvesFacility)
- `physicallyAvailableAt[uri]`: The AdministrativeArea in which the service is physically available. Model: [http://purl.org/vocab/cpsv#physicallyAvailableAt](http://purl.org/vocab/cpsv#physicallyAvailableAt)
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
PublicService:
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
      - PublicService
      description: NGSI-LD Entity type. It must be equal to 'PublicService'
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
    hasName:
      type: string
      description: Name of the public service.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4city/hasName
    hasDescription:
      type: string
      description: Natural-language description of the public service.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4city/hasDescription
    isAvailableInLanguage:
      type: array
      items:
        type: string
        format: uri
      description: The dc:LinguisticSystem(s) (language resource URIs, e.g. from the Lexvo linguistic-system vocabulary) the service is available in.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/isAvailableInLanguage
    involvesFacility:
      type: array
      items:
        type: string
        format: uri
      description: The Facility(-ies) the service is provided at.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/involvesFacility
    physicallyAvailableAt:
      type: string
      format: uri
      description: The AdministrativeArea in which the service is physically available.
      x-ngsi:
        type: Relationship
        model: http://purl.org/vocab/cpsv#physicallyAvailableAt
  type: object
  description: https://saref.etsi.org/saref4city/PublicService. A service which is provided by government either directly (through the public sector) or by financing provision of services (definition taken from Wikipedia, https://en.wikipedia.org/wiki/Public_service). Subclass and specialization of cpsv:PublicService (http://purl.org/vocab/cpsv#PublicService, from the ISA2 Core Public Service Vocabulary), restricted so that cpsv:physicallyAvailableAt only ever points to a s4city:AdministrativeArea and s4city:involvesFacility only ever points to a s4city:Facility.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4CITY,SmartCity,PublicService
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/PublicService/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4city
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### PublicService NGSI-v2 key-values Example

Here is an example of a PublicService in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PublicService:HealthService123",
  "type": "PublicService",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-01-10T09:00:00Z",
  "source": "https://datos.madrid.es",
  "dataProvider": "Ayuntamiento de Madrid",
  "hasName": "Centro de Salud Comunitario Pacífico",
  "hasDescription": "Community health service providing primary care and nursing support to residents of the Pacífico neighbourhood.",
  "isAvailableInLanguage": [
    "http://lexvo.org/id/iso639-3/spa"
  ],
  "involvesFacility": [
    "urn:ngsi-ld:Facility:CentroDeSaludPacifico"
  ],
  "physicallyAvailableAt": "urn:ngsi-ld:Neighbourhood:Pacifico"
}
```

</details>

#### PublicService NGSI-v2 normalized Example

Here is an example of a PublicService in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PublicService:HealthService123",
  "type": "PublicService",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://datos.madrid.es"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Ayuntamiento de Madrid"
  },
  "hasName": {
    "type": "Text",
    "value": "Centro de Salud Comunitario Pacífico"
  },
  "hasDescription": {
    "type": "Text",
    "value": "Community health service providing primary care and nursing support to residents of the Pacífico neighbourhood."
  },
  "isAvailableInLanguage": {
    "type": "URL",
    "value": [
      "http://lexvo.org/id/iso639-3/spa"
    ]
  },
  "involvesFacility": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Facility:CentroDeSaludPacifico"
    ]
  },
  "physicallyAvailableAt": {
    "type": "URL",
    "value": "urn:ngsi-ld:Neighbourhood:Pacifico"
  }
}
```

</details>

#### PublicService NGSI-LD key-values Example

Here is an example of a PublicService in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PublicService:HealthService123",
  "type": "PublicService",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-01-10T09:00:00Z",
  "source": "https://datos.madrid.es",
  "dataProvider": "Ayuntamiento de Madrid",
  "hasName": "Centro de Salud Comunitario Pacífico",
  "hasDescription": "Community health service providing primary care and nursing support to residents of the Pacífico neighbourhood.",
  "isAvailableInLanguage": [
    "http://lexvo.org/id/iso639-3/spa"
  ],
  "involvesFacility": [
    "urn:ngsi-ld:Facility:CentroDeSaludPacifico"
  ],
  "physicallyAvailableAt": "urn:ngsi-ld:Neighbourhood:Pacifico",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/PublicService/context.jsonld"
  ]
}
```

</details>

#### PublicService NGSI-LD normalized Example

Here is an example of a PublicService in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PublicService:HealthService123",
  "type": "PublicService",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://datos.madrid.es"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Ayuntamiento de Madrid"
  },
  "hasName": {
    "type": "Property",
    "value": "Centro de Salud Comunitario Pacífico"
  },
  "hasDescription": {
    "type": "Property",
    "value": "Community health service providing primary care and nursing support to residents of the Pacífico neighbourhood."
  },
  "isAvailableInLanguage": {
    "type": "Relationship",
    "object": [
      "http://lexvo.org/id/iso639-3/spa"
    ]
  },
  "involvesFacility": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Facility:CentroDeSaludPacifico"
    ]
  },
  "physicallyAvailableAt": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Neighbourhood:Pacifico"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/PublicService/context.jsonld"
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

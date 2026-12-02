<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CargoHandlingService
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-businessservice)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A service for the handling of cargo, e.g. moving cargo from a truck to a train, or from a truck to a deposit in a freight terminal (simple-bs:CargoHandlingService, SIMPLE extension to the FEDeRATED Business Service ontology, subclass of LogisticsService).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CargoHandlingService'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Human-readable label (rdfs:label in the source). Model: [https://schema.org/name](https://schema.org/name)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `serviceName[string]`: businessService:serviceName (inherited from LogisticsService). Each type of logistics service can be described using a name.
- `hasLocation[uri]`: businessService:hasLocation (inherited from LogisticsService). Location of the logistics service. Range: schema:Place (out of scope of this candidate).
- `usedTransportMeans[array]`: businessService:usedTransportMeans (inherited from LogisticsService). Transport means involved with the logistics service. Range: DigitalTwin:TransportMeans (out of scope of this candidate).
- `usedPackagedProducts[array]`: businessService:usedPackagedProducts (inherited from LogisticsService). Packaged products that are part of the logistics service. Range unspecified in the source ontology; modeled generically as a URI relationship.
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
CargoHandlingService:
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
      - CargoHandlingService
      description: NGSI-LD Entity type. It must be equal to 'CargoHandlingService'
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
    name:
      type: string
      description: Human-readable label (rdfs:label in the source).
      x-ngsi:
        type: Property
        model: https://schema.org/name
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
    serviceName:
      type: string
      description: businessService:serviceName (inherited from LogisticsService). Each type of logistics service can be described using a name.
      x-ngsi:
        type: Property
    hasLocation:
      type: string
      format: uri
      description: 'businessService:hasLocation (inherited from LogisticsService). Location of the logistics service. Range: schema:Place (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
    usedTransportMeans:
      type: array
      items:
        type: string
        format: uri
      description: 'businessService:usedTransportMeans (inherited from LogisticsService). Transport means involved with the logistics service. Range: DigitalTwin:TransportMeans (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
    usedPackagedProducts:
      type: array
      items:
        type: string
        format: uri
      description: businessService:usedPackagedProducts (inherited from LogisticsService). Packaged products that are part of the logistics service. Range unspecified in the source ontology; modeled generically as a URI relationship.
      x-ngsi:
        type: Relationship
  type: object
  description: A service for the handling of cargo, e.g. moving cargo from a truck to a train, or from a truck to a deposit in a freight terminal (simple-bs:CargoHandlingService, SIMPLE extension to the FEDeRATED Business Service ontology, subclass of LogisticsService).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: FEDeRATED,SIMPLE,Logistics,BusinessService
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/CargoHandlingService/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-businessservice
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### CargoHandlingService NGSI-v2 key-values Example

Here is an example of a CargoHandlingService in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CargoHandlingService:chs-001",
  "type": "CargoHandlingService",
  "name": "Truck-to-rail transshipment, Madrid rail terminal",
  "dateCreated": "2026-09-01T08:00:00Z",
  "serviceName": "Truck-to-rail transshipment",
  "hasLocation": "urn:ngsi-ld:PhysicalObject:terminal-madrid",
  "usedTransportMeans": [
    "urn:ngsi-ld:TransportMeans:truck-8891",
    "urn:ngsi-ld:TransportMeans:train-4471"
  ]
}
```

</details>

#### CargoHandlingService NGSI-v2 normalized Example

Here is an example of a CargoHandlingService in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CargoHandlingService:chs-001",
  "type": "CargoHandlingService",
  "name": {
    "type": "Text",
    "value": "Truck-to-rail transshipment, Madrid rail terminal"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-09-01T08:00:00Z"
  },
  "serviceName": {
    "type": "Text",
    "value": "Truck-to-rail transshipment"
  },
  "hasLocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:PhysicalObject:terminal-madrid"
  },
  "usedTransportMeans": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:TransportMeans:truck-8891",
      "urn:ngsi-ld:TransportMeans:train-4471"
    ]
  }
}
```

</details>

#### CargoHandlingService NGSI-LD key-values Example

Here is an example of a CargoHandlingService in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CargoHandlingService:chs-001",
  "type": "CargoHandlingService",
  "name": "Truck-to-rail transshipment, Madrid rail terminal",
  "dateCreated": "2026-09-01T08:00:00Z",
  "serviceName": "Truck-to-rail transshipment",
  "hasLocation": "urn:ngsi-ld:PhysicalObject:terminal-madrid",
  "usedTransportMeans": [
    "urn:ngsi-ld:TransportMeans:truck-8891",
    "urn:ngsi-ld:TransportMeans:train-4471"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/CargoHandlingService/context.jsonld"
  ]
}
```

</details>

#### CargoHandlingService NGSI-LD normalized Example

Here is an example of a CargoHandlingService in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CargoHandlingService:chs-001",
  "type": "CargoHandlingService",
  "name": {
    "type": "Property",
    "value": "Truck-to-rail transshipment, Madrid rail terminal"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-09-01T08:00:00Z"
  },
  "serviceName": {
    "type": "Property",
    "value": "Truck-to-rail transshipment"
  },
  "hasLocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PhysicalObject:terminal-madrid"
  },
  "usedTransportMeans": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:TransportMeans:truck-8891",
      "urn:ngsi-ld:TransportMeans:train-4471"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/CargoHandlingService/context.jsonld"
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

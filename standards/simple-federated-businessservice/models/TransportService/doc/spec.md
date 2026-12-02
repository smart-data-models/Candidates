<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: TransportService
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-businessservice)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A service provided by a logistics or transport service provider for the transport of cargo (businessService:TransportService, FEDeRATED Business Service ontology, subclass of LogisticsService), extended by the SIMPLE project with arrival/departure location and driver relationships.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'TransportService'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Human-readable label (rdfs:label in the source). Model: [https://schema.org/name](https://schema.org/name)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `serviceName[string]`: businessService:serviceName (inherited from LogisticsService). Each type of logistics service can be described using a name.
- `deviationDuration[number]`: businessService:deviationDuration. Deviation on the duration of the transport service.
- `transportServiceDurationAverage[number]`: businessService:transportServiceDurationAverage. Average duration of completion for this transport service.
- `hasLocation[uri]`: businessService:hasLocation (inherited from LogisticsService). Location of the logistics service. Range: schema:Place (out of scope of this candidate).
- `usedTransportMeans[array]`: businessService:usedTransportMeans (inherited from LogisticsService). Transport means involved with the logistics service. Range: DigitalTwin:TransportMeans (out of scope of this candidate).
- `usedPackagedProducts[array]`: businessService:usedPackagedProducts (inherited from LogisticsService). Packaged products that are part of the logistics service. Range unspecified in the source ontology; modeled generically as a URI relationship.
- `usedTransportModality[uri]`: businessService:usedTransportModality. Describes the transport modality of this transport service. Range: Classifications:TransportModality (out of scope of this candidate).
- `hasArrivalLocation[uri]`: simple-bs:hasArrivalLocation (SIMPLE extension, subPropertyOf businessService:hasLocation). Arrival location of this transport service. Range: DigitalTwin:PhysicalObject, per the SIMPLE ontology's own asserted range (out of scope of this candidate).
- `hasDepartureLocation[uri]`: simple-bs:hasDepartureLocation (SIMPLE extension, subPropertyOf businessService:hasLocation). Departure location of this transport service. Range: DigitalTwin:PhysicalObject (out of scope of this candidate).
- `involvedDriver[uri]`: simple-bs:involvedDriver (SIMPLE extension, subPropertyOf businessService:involvedLogisticsActor). The driver involved in this transport service. Range: LogisticRoles:Driver (out of scope of this candidate).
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
TransportService:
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
      - TransportService
      description: NGSI-LD Entity type. It must be equal to 'TransportService'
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
    deviationDuration:
      type: number
      description: businessService:deviationDuration. Deviation on the duration of the transport service.
      x-ngsi:
        type: Property
    transportServiceDurationAverage:
      type: number
      description: businessService:transportServiceDurationAverage. Average duration of completion for this transport service.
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
    usedTransportModality:
      type: string
      format: uri
      description: 'businessService:usedTransportModality. Describes the transport modality of this transport service. Range: Classifications:TransportModality (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
    hasArrivalLocation:
      type: string
      format: uri
      description: 'simple-bs:hasArrivalLocation (SIMPLE extension, subPropertyOf businessService:hasLocation). Arrival location of this transport service. Range: DigitalTwin:PhysicalObject, per the SIMPLE ontology''s own asserted range (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
    hasDepartureLocation:
      type: string
      format: uri
      description: 'simple-bs:hasDepartureLocation (SIMPLE extension, subPropertyOf businessService:hasLocation). Departure location of this transport service. Range: DigitalTwin:PhysicalObject (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
    involvedDriver:
      type: string
      format: uri
      description: 'simple-bs:involvedDriver (SIMPLE extension, subPropertyOf businessService:involvedLogisticsActor). The driver involved in this transport service. Range: LogisticRoles:Driver (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
  type: object
  description: A service provided by a logistics or transport service provider for the transport of cargo (businessService:TransportService, FEDeRATED Business Service ontology, subclass of LogisticsService), extended by the SIMPLE project with arrival/departure location and driver relationships.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: FEDeRATED,SIMPLE,Logistics,BusinessService
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/TransportService/schema.json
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

#### TransportService NGSI-v2 key-values Example

Here is an example of a TransportService in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TransportService:ts-rail-001",
  "type": "TransportService",
  "name": "Rail haulage Algeciras-Madrid",
  "dateCreated": "2026-09-01T08:00:00Z",
  "serviceName": "Rail haulage Algeciras-Madrid",
  "deviationDuration": 1.5,
  "transportServiceDurationAverage": 18.0,
  "hasLocation": "urn:ngsi-ld:PhysicalObject:terminal-madrid",
  "usedTransportMeans": [
    "urn:ngsi-ld:TransportMeans:train-4471"
  ],
  "usedTransportModality": "urn:ngsi-ld:TransportModality:rail",
  "hasArrivalLocation": "urn:ngsi-ld:PhysicalObject:terminal-madrid",
  "hasDepartureLocation": "urn:ngsi-ld:PhysicalObject:terminal-algeciras",
  "involvedDriver": "urn:ngsi-ld:Driver:driver-0234"
}
```

</details>

#### TransportService NGSI-v2 normalized Example

Here is an example of a TransportService in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TransportService:ts-rail-001",
  "type": "TransportService",
  "name": {
    "type": "Text",
    "value": "Rail haulage Algeciras-Madrid"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-09-01T08:00:00Z"
  },
  "serviceName": {
    "type": "Text",
    "value": "Rail haulage Algeciras-Madrid"
  },
  "deviationDuration": {
    "type": "Number",
    "value": 1.5
  },
  "transportServiceDurationAverage": {
    "type": "Number",
    "value": 18.0
  },
  "hasLocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:PhysicalObject:terminal-madrid"
  },
  "usedTransportMeans": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:TransportMeans:train-4471"
    ]
  },
  "usedTransportModality": {
    "type": "URL",
    "value": "urn:ngsi-ld:TransportModality:rail"
  },
  "hasArrivalLocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:PhysicalObject:terminal-madrid"
  },
  "hasDepartureLocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:PhysicalObject:terminal-algeciras"
  },
  "involvedDriver": {
    "type": "URL",
    "value": "urn:ngsi-ld:Driver:driver-0234"
  }
}
```

</details>

#### TransportService NGSI-LD key-values Example

Here is an example of a TransportService in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TransportService:ts-rail-001",
  "type": "TransportService",
  "name": "Rail haulage Algeciras-Madrid",
  "dateCreated": "2026-09-01T08:00:00Z",
  "serviceName": "Rail haulage Algeciras-Madrid",
  "deviationDuration": 1.5,
  "transportServiceDurationAverage": 18.0,
  "hasLocation": "urn:ngsi-ld:PhysicalObject:terminal-madrid",
  "usedTransportMeans": [
    "urn:ngsi-ld:TransportMeans:train-4471"
  ],
  "usedTransportModality": "urn:ngsi-ld:TransportModality:rail",
  "hasArrivalLocation": "urn:ngsi-ld:PhysicalObject:terminal-madrid",
  "hasDepartureLocation": "urn:ngsi-ld:PhysicalObject:terminal-algeciras",
  "involvedDriver": "urn:ngsi-ld:Driver:driver-0234",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/TransportService/context.jsonld"
  ]
}
```

</details>

#### TransportService NGSI-LD normalized Example

Here is an example of a TransportService in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TransportService:ts-rail-001",
  "type": "TransportService",
  "name": {
    "type": "Property",
    "value": "Rail haulage Algeciras-Madrid"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-09-01T08:00:00Z"
  },
  "serviceName": {
    "type": "Property",
    "value": "Rail haulage Algeciras-Madrid"
  },
  "deviationDuration": {
    "type": "Property",
    "value": 1.5
  },
  "transportServiceDurationAverage": {
    "type": "Property",
    "value": 18.0
  },
  "hasLocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PhysicalObject:terminal-madrid"
  },
  "usedTransportMeans": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:TransportMeans:train-4471"
    ]
  },
  "usedTransportModality": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TransportModality:rail"
  },
  "hasArrivalLocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PhysicalObject:terminal-madrid"
  },
  "hasDepartureLocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PhysicalObject:terminal-algeciras"
  },
  "involvedDriver": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Driver:driver-0234"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/TransportService/context.jsonld"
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

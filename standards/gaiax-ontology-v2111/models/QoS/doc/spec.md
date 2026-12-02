<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: QoS
===========
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/QoS. Service offering performance values: contractual performance metrics established in Service Level Agreements.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'QoS'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `throughput[uri]`: QoS metric for throughput. Links to a Throughput entity.
- `iops[uri]`: QoS metric for Input/Output operations per second. Links to an IOPS entity.
- `bandWidth[uri]`: Contractual bandwidth specifications within SLA terms. Links to a BandWidth entity.
- `roundTripTime[uri]`: Contractual round-trip time defined in the SLA. Links to a RoundTripTime entity.
- `availability[uri]`: Contractual availability of connection defined in the SLA agreement. Links to an Availability entity.
- `packetLoss[uri]`: Contractual packet loss metrics per SLA agreement terms. Links to a PacketLoss entity.
- `jitter[uri]`: Contractual jitter defined in the SLA. Links to a Jitter entity.
- `latency[uri]`: Contractual latency defined in the SLA. Links to a Latency entity.
- `targetPercentile[uri]`: Contractual SLA percentile values for metric guarantees. Links to a TargetPercentile entity.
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
QoS:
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
      - QoS
      description: NGSI-LD Entity type. It must be equal to 'QoS'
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
    throughput:
      type: string
      format: uri
      description: QoS metric for throughput. Links to a Throughput entity.
      x-ngsi:
        type: Relationship
    iops:
      type: string
      format: uri
      description: QoS metric for Input/Output operations per second. Links to an IOPS entity.
      x-ngsi:
        type: Relationship
    bandWidth:
      type: string
      format: uri
      description: Contractual bandwidth specifications within SLA terms. Links to a BandWidth entity.
      x-ngsi:
        type: Relationship
    roundTripTime:
      type: string
      format: uri
      description: Contractual round-trip time defined in the SLA. Links to a RoundTripTime entity.
      x-ngsi:
        type: Relationship
    availability:
      type: string
      format: uri
      description: Contractual availability of connection defined in the SLA agreement. Links to an Availability entity.
      x-ngsi:
        type: Relationship
    packetLoss:
      type: string
      format: uri
      description: Contractual packet loss metrics per SLA agreement terms. Links to a PacketLoss entity.
      x-ngsi:
        type: Relationship
    jitter:
      type: string
      format: uri
      description: Contractual jitter defined in the SLA. Links to a Jitter entity.
      x-ngsi:
        type: Relationship
    latency:
      type: string
      format: uri
      description: Contractual latency defined in the SLA. Links to a Latency entity.
      x-ngsi:
        type: Relationship
    targetPercentile:
      type: string
      format: uri
      description: Contractual SLA percentile values for metric guarantees. Links to a TargetPercentile entity.
      x-ngsi:
        type: Relationship
  type: object
  description: 'https://w3id.org/gaia-x/2.1.11#class/QoS. Service offering performance values: contractual performance metrics established in Service Level Agreements.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Network,QoS
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/QoS/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### QoS NGSI-v2 key-values Example

Here is an example of a QoS in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QoS:001",
  "type": "QoS",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/QoS/",
  "dataProvider": "Gaia-X AISBL",
  "throughput": "urn:ngsi-ld:Throughput:001",
  "iops": "urn:ngsi-ld:IOPS:001",
  "bandWidth": "urn:ngsi-ld:BandWidth:001",
  "roundTripTime": "urn:ngsi-ld:RoundTripTime:001",
  "availability": "urn:ngsi-ld:Availability:001",
  "packetLoss": "urn:ngsi-ld:PacketLoss:001",
  "jitter": "urn:ngsi-ld:Jitter:001",
  "latency": "urn:ngsi-ld:Latency:001",
  "targetPercentile": "urn:ngsi-ld:TargetPercentile:001"
}
```

</details>

#### QoS NGSI-v2 normalized Example

Here is an example of a QoS in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QoS:001",
  "type": "QoS",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-08-20T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-08-20T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/QoS/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "throughput": {
    "type": "URL",
    "value": "urn:ngsi-ld:Throughput:001"
  },
  "iops": {
    "type": "URL",
    "value": "urn:ngsi-ld:IOPS:001"
  },
  "bandWidth": {
    "type": "URL",
    "value": "urn:ngsi-ld:BandWidth:001"
  },
  "roundTripTime": {
    "type": "URL",
    "value": "urn:ngsi-ld:RoundTripTime:001"
  },
  "availability": {
    "type": "URL",
    "value": "urn:ngsi-ld:Availability:001"
  },
  "packetLoss": {
    "type": "URL",
    "value": "urn:ngsi-ld:PacketLoss:001"
  },
  "jitter": {
    "type": "URL",
    "value": "urn:ngsi-ld:Jitter:001"
  },
  "latency": {
    "type": "URL",
    "value": "urn:ngsi-ld:Latency:001"
  },
  "targetPercentile": {
    "type": "URL",
    "value": "urn:ngsi-ld:TargetPercentile:001"
  }
}
```

</details>

#### QoS NGSI-LD key-values Example

Here is an example of a QoS in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QoS:001",
  "type": "QoS",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/QoS/",
  "dataProvider": "Gaia-X AISBL",
  "throughput": "urn:ngsi-ld:Throughput:001",
  "iops": "urn:ngsi-ld:IOPS:001",
  "bandWidth": "urn:ngsi-ld:BandWidth:001",
  "roundTripTime": "urn:ngsi-ld:RoundTripTime:001",
  "availability": "urn:ngsi-ld:Availability:001",
  "packetLoss": "urn:ngsi-ld:PacketLoss:001",
  "jitter": "urn:ngsi-ld:Jitter:001",
  "latency": "urn:ngsi-ld:Latency:001",
  "targetPercentile": "urn:ngsi-ld:TargetPercentile:001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/QoS/context.jsonld"
  ]
}
```

</details>

#### QoS NGSI-LD normalized Example

Here is an example of a QoS in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QoS:001",
  "type": "QoS",
  "dateCreated": {
    "type": "Property",
    "value": "2026-08-20T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-08-20T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/QoS/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "throughput": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Throughput:001"
  },
  "iops": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:IOPS:001"
  },
  "bandWidth": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:BandWidth:001"
  },
  "roundTripTime": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:RoundTripTime:001"
  },
  "availability": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Availability:001"
  },
  "packetLoss": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PacketLoss:001"
  },
  "jitter": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Jitter:001"
  },
  "latency": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Latency:001"
  },
  "targetPercentile": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TargetPercentile:001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/QoS/context.jsonld"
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

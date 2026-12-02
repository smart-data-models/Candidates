<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Shipment
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-businessservice)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A business transaction with a carrier for the transport of goods or containers from one location to another, where all goods and containers have to arrive in a given time period (businessService:Shipment, FEDeRATED Business Service ontology). Similar to a Consignment, but always with a carrier acting as service provider. Extended by the SIMPLE project with delivery time windows, arrival/departure location, a relationship to its constituent Consignments, and an eFTI UID for EU-Gate interoperability. NOTE: unlike Consignment, the base ontology asserts Shipment as a direct subclass of owl:Thing, not of BusinessTransaction -- it therefore carries none of BusinessTransaction's properties.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Shipment'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Human-readable label. Model: [https://schema.org/name](https://schema.org/name)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `eftiUid[string]`: simple-bs:eftiUid (SIMPLE extension, added in v0.3.1). Unique identifier (UUID) of the eFTI (electronic Freight Transport Information) dataset associated to this Shipment, used for interoperability with the EU eFTI platform / EU-Gate.
- `earliestDeliveryTime[date-time]`: simple-bs:earliestDeliveryTime (SIMPLE extension). Earliest time at which this shipment can be delivered to the final destination.
- `expectedDeliveryTime[date-time]`: simple-bs:expectedDeliveryTime (SIMPLE extension). Expected delivery time for this shipment.
- `latestDeliveryTime[date-time]`: simple-bs:latestDeliveryTime (SIMPLE extension). Latest time by which this shipment should be delivered to the final destination.
- `containsBusinessTransaction[array]`: simple-bs:containsBusinessTransaction (SIMPLE extension). Relates this Shipment to the one or several Consignments it is divided into. Range: this candidate's own Consignment entity.
- `hasArrivalLocation[uri]`: simple-bs:hasArrivalLocation (SIMPLE extension, subPropertyOf businessService:hasLocation). Arrival location of this shipment. Range: DigitalTwin:PhysicalObject, per the SIMPLE ontology's own asserted range (out of scope of this candidate).
- `hasDepartureLocation[uri]`: simple-bs:hasDepartureLocation (SIMPLE extension, subPropertyOf businessService:hasLocation). Departure location of this shipment. Range: DigitalTwin:PhysicalObject (out of scope of this candidate).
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
Shipment:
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
      - Shipment
      description: NGSI-LD Entity type. It must be equal to 'Shipment'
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
      description: Human-readable label.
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
    eftiUid:
      type: string
      description: simple-bs:eftiUid (SIMPLE extension, added in v0.3.1). Unique identifier (UUID) of the eFTI (electronic Freight Transport Information) dataset associated to this Shipment, used for interoperability with the EU eFTI platform / EU-Gate.
      x-ngsi:
        type: Property
    earliestDeliveryTime:
      type: string
      format: date-time
      description: simple-bs:earliestDeliveryTime (SIMPLE extension). Earliest time at which this shipment can be delivered to the final destination.
      x-ngsi:
        type: Property
    expectedDeliveryTime:
      type: string
      format: date-time
      description: simple-bs:expectedDeliveryTime (SIMPLE extension). Expected delivery time for this shipment.
      x-ngsi:
        type: Property
    latestDeliveryTime:
      type: string
      format: date-time
      description: simple-bs:latestDeliveryTime (SIMPLE extension). Latest time by which this shipment should be delivered to the final destination.
      x-ngsi:
        type: Property
    containsBusinessTransaction:
      type: array
      items:
        type: string
        format: uri
      description: 'simple-bs:containsBusinessTransaction (SIMPLE extension). Relates this Shipment to the one or several Consignments it is divided into. Range: this candidate''s own Consignment entity.'
      x-ngsi:
        type: Relationship
    hasArrivalLocation:
      type: string
      format: uri
      description: 'simple-bs:hasArrivalLocation (SIMPLE extension, subPropertyOf businessService:hasLocation). Arrival location of this shipment. Range: DigitalTwin:PhysicalObject, per the SIMPLE ontology''s own asserted range (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
    hasDepartureLocation:
      type: string
      format: uri
      description: 'simple-bs:hasDepartureLocation (SIMPLE extension, subPropertyOf businessService:hasLocation). Departure location of this shipment. Range: DigitalTwin:PhysicalObject (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
  type: object
  description: 'A business transaction with a carrier for the transport of goods or containers from one location to another, where all goods and containers have to arrive in a given time period (businessService:Shipment, FEDeRATED Business Service ontology). Similar to a Consignment, but always with a carrier acting as service provider. Extended by the SIMPLE project with delivery time windows, arrival/departure location, a relationship to its constituent Consignments, and an eFTI UID for EU-Gate interoperability. NOTE: unlike Consignment, the base ontology asserts Shipment as a direct subclass of owl:Thing, not of BusinessTransaction -- it therefore carries none of BusinessTransaction''s properties.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: FEDeRATED,SIMPLE,Logistics,BusinessService
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/Shipment/schema.json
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

#### Shipment NGSI-v2 key-values Example

Here is an example of a Shipment in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Shipment:ship-2026-004471",
  "type": "Shipment",
  "name": "Shipment 2026-004471, Algeciras to Madrid",
  "dateCreated": "2026-08-30T09:00:00Z",
  "eftiUid": "b3f2c1a0-6e4d-4b7a-9c8e-1a2b3c4d5e6f",
  "earliestDeliveryTime": "2026-09-03T06:00:00Z",
  "expectedDeliveryTime": "2026-09-03T14:00:00Z",
  "latestDeliveryTime": "2026-09-04T18:00:00Z",
  "containsBusinessTransaction": [
    "urn:ngsi-ld:Consignment:cons-2026-004471"
  ],
  "hasArrivalLocation": "urn:ngsi-ld:PhysicalObject:terminal-madrid",
  "hasDepartureLocation": "urn:ngsi-ld:PhysicalObject:terminal-algeciras"
}
```

</details>

#### Shipment NGSI-v2 normalized Example

Here is an example of a Shipment in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Shipment:ship-2026-004471",
  "type": "Shipment",
  "name": {
    "type": "Text",
    "value": "Shipment 2026-004471, Algeciras to Madrid"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-08-30T09:00:00Z"
  },
  "eftiUid": {
    "type": "Text",
    "value": "b3f2c1a0-6e4d-4b7a-9c8e-1a2b3c4d5e6f"
  },
  "earliestDeliveryTime": {
    "type": "DateTime",
    "value": "2026-09-03T06:00:00Z"
  },
  "expectedDeliveryTime": {
    "type": "DateTime",
    "value": "2026-09-03T14:00:00Z"
  },
  "latestDeliveryTime": {
    "type": "DateTime",
    "value": "2026-09-04T18:00:00Z"
  },
  "containsBusinessTransaction": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Consignment:cons-2026-004471"
    ]
  },
  "hasArrivalLocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:PhysicalObject:terminal-madrid"
  },
  "hasDepartureLocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:PhysicalObject:terminal-algeciras"
  }
}
```

</details>

#### Shipment NGSI-LD key-values Example

Here is an example of a Shipment in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Shipment:ship-2026-004471",
  "type": "Shipment",
  "name": "Shipment 2026-004471, Algeciras to Madrid",
  "dateCreated": "2026-08-30T09:00:00Z",
  "eftiUid": "b3f2c1a0-6e4d-4b7a-9c8e-1a2b3c4d5e6f",
  "earliestDeliveryTime": "2026-09-03T06:00:00Z",
  "expectedDeliveryTime": "2026-09-03T14:00:00Z",
  "latestDeliveryTime": "2026-09-04T18:00:00Z",
  "containsBusinessTransaction": [
    "urn:ngsi-ld:Consignment:cons-2026-004471"
  ],
  "hasArrivalLocation": "urn:ngsi-ld:PhysicalObject:terminal-madrid",
  "hasDepartureLocation": "urn:ngsi-ld:PhysicalObject:terminal-algeciras",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/Shipment/context.jsonld"
  ]
}
```

</details>

#### Shipment NGSI-LD normalized Example

Here is an example of a Shipment in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Shipment:ship-2026-004471",
  "type": "Shipment",
  "name": {
    "type": "Property",
    "value": "Shipment 2026-004471, Algeciras to Madrid"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-08-30T09:00:00Z"
  },
  "eftiUid": {
    "type": "Property",
    "value": "b3f2c1a0-6e4d-4b7a-9c8e-1a2b3c4d5e6f"
  },
  "earliestDeliveryTime": {
    "type": "Property",
    "value": "2026-09-03T06:00:00Z"
  },
  "expectedDeliveryTime": {
    "type": "Property",
    "value": "2026-09-03T14:00:00Z"
  },
  "latestDeliveryTime": {
    "type": "Property",
    "value": "2026-09-04T18:00:00Z"
  },
  "containsBusinessTransaction": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Consignment:cons-2026-004471"
    ]
  },
  "hasArrivalLocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PhysicalObject:terminal-madrid"
  },
  "hasDepartureLocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PhysicalObject:terminal-algeciras"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/Shipment/context.jsonld"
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

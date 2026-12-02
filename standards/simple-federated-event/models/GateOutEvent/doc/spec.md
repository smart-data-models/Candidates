<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: GateOutEvent
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-event)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A Gate-Out Event is used to record the departure of a TransportMeans from a terminal (e.g., a truck goes out of a train terminal where it has delivered or has loaded a container). (simple-ev:GateOutEvent, SIMPLE extension to the FEDeRATED Event ontology, subclass of Event:DepartureEvent (an association between a TransportMeans and a location, milestone End), itself a subclass of Event:AtomicEvent and Event:Event).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'GateOutEvent'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Human-readable label. Model: [https://schema.org/name](https://schema.org/name)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasTimestamp[date-time]`: Event:hasTimestamp (inherited from Event). The timestamp associated with this event. A timestamp modifier is given via hasDateTimeType.
- `hasDateTimeType[string]`: Event:hasDateTimeType (inherited from Event). Whether hasTimestamp is an actual, estimated, expected, planned or requested date-time. Modeled as an enum: the base ontology declares exactly these five named individuals of Event:DateTimeType.
- `hasMilestone[string]`: Event:hasMilestone (inherited from Event). Whether this event marks the Start or End of the activity it represents. Modeled as an enum: the base ontology declares exactly these two named individuals of Event:Milestone.
- `hasSubmissionTimestamp[date-time]`: Event:hasSubmissionTimestamp (inherited from Event). The date-time at which this event was submitted.
- `involves[uri]`: Event:involves (inherited from Event). Generic association between this event and a digital twin, business transaction, location or logistics actor; the source ontology's own subproperties (involvesBusinessTransaction, involvesDigitalTwin, involvesPhysicalInfrastructure, below) give the specific meaning -- this generic property is documented for completeness but not expected to be used directly. Range: owl:Thing.
- `involvesBusinessTransaction[uri]`: Event:involvesBusinessTransaction (inherited from Event, subPropertyOf involves). The business transaction this event is associated with. Range: businessService:BusinessTransaction -- modeled as CargoHandlingOrder / DischargeOrder / GateInOrder / GateOutOrder / ShuntingOrder / Consignment / Shipment / TransportService / CargoHandlingService in the sibling simple-federated-businessservice candidate (out of scope of this candidate).
- `involvesDigitalTwin[uri]`: Event:involvesDigitalTwin (inherited from Event, subPropertyOf involves). The digital twin (e.g. a TransportMeans, Equipment or Goods instance) this event is associated with. Range: DigitalTwin:PhysicalObject -- out of scope of this candidate, see the sibling simple-federated-digitaltwin candidate.
- `involvesPhysicalInfrastructure[uri]`: Event:involvesPhysicalInfrastructure (inherited from Event, subPropertyOf involves). The location/physical infrastructure this event is associated with. Range: geo:SpatialThing -- out of scope of this candidate, see the sibling simple-federated-physicalinfrastructure candidate.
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
GateOutEvent:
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
      - GateOutEvent
      description: NGSI-LD Entity type. It must be equal to 'GateOutEvent'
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
    hasTimestamp:
      type: string
      format: date-time
      description: Event:hasTimestamp (inherited from Event). The timestamp associated with this event. A timestamp modifier is given via hasDateTimeType.
      x-ngsi:
        type: Property
    hasDateTimeType:
      type: string
      enum:
      - Actual
      - Estimated
      - Expected
      - Planned
      - Requested
      description: 'Event:hasDateTimeType (inherited from Event). Whether hasTimestamp is an actual, estimated, expected, planned or requested date-time. Modeled as an enum: the base ontology declares exactly these five named individuals of Event:DateTimeType.'
      x-ngsi:
        type: Property
    hasMilestone:
      type: string
      enum:
      - Start
      - End
      description: 'Event:hasMilestone (inherited from Event). Whether this event marks the Start or End of the activity it represents. Modeled as an enum: the base ontology declares exactly these two named individuals of Event:Milestone.'
      x-ngsi:
        type: Property
    hasSubmissionTimestamp:
      type: string
      format: date-time
      description: Event:hasSubmissionTimestamp (inherited from Event). The date-time at which this event was submitted.
      x-ngsi:
        type: Property
    involves:
      type: string
      format: uri
      description: 'Event:involves (inherited from Event). Generic association between this event and a digital twin, business transaction, location or logistics actor; the source ontology''s own subproperties (involvesBusinessTransaction, involvesDigitalTwin, involvesPhysicalInfrastructure, below) give the specific meaning -- this generic property is documented for completeness but not expected to be used directly. Range: owl:Thing.'
      x-ngsi:
        type: Relationship
    involvesBusinessTransaction:
      type: string
      format: uri
      description: 'Event:involvesBusinessTransaction (inherited from Event, subPropertyOf involves). The business transaction this event is associated with. Range: businessService:BusinessTransaction -- modeled as CargoHandlingOrder / DischargeOrder / GateInOrder / GateOutOrder / ShuntingOrder / Consignment / Shipment / TransportService / CargoHandlingService in the sibling simple-federated-businessservice candidate (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
    involvesDigitalTwin:
      type: string
      format: uri
      description: 'Event:involvesDigitalTwin (inherited from Event, subPropertyOf involves). The digital twin (e.g. a TransportMeans, Equipment or Goods instance) this event is associated with. Range: DigitalTwin:PhysicalObject -- out of scope of this candidate, see the sibling simple-federated-digitaltwin candidate.'
      x-ngsi:
        type: Relationship
    involvesPhysicalInfrastructure:
      type: string
      format: uri
      description: 'Event:involvesPhysicalInfrastructure (inherited from Event, subPropertyOf involves). The location/physical infrastructure this event is associated with. Range: geo:SpatialThing -- out of scope of this candidate, see the sibling simple-federated-physicalinfrastructure candidate.'
      x-ngsi:
        type: Relationship
  type: object
  description: A Gate-Out Event is used to record the departure of a TransportMeans from a terminal (e.g., a truck goes out of a train terminal where it has delivered or has loaded a container). (simple-ev:GateOutEvent, SIMPLE extension to the FEDeRATED Event ontology, subclass of Event:DepartureEvent (an association between a TransportMeans and a location, milestone End), itself a subclass of Event:AtomicEvent and Event:Event).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: FEDeRATED,SIMPLE,Logistics,Event
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-event/models/GateOutEvent/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-event
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### GateOutEvent NGSI-v2 key-values Example

Here is an example of a GateOutEvent in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GateOutEvent:gateoutevent-2026-0001",
  "type": "GateOutEvent",
  "name": "Gate-Out, truck 8891 from Madrid rail terminal",
  "dateCreated": "2026-09-03T15:10:00Z",
  "hasTimestamp": "2026-09-03T15:10:00Z",
  "hasDateTimeType": "Actual",
  "hasMilestone": "End",
  "involvesBusinessTransaction": "urn:ngsi-ld:GateOutOrder:gateout-2026-00987",
  "involvesDigitalTwin": "urn:ngsi-ld:TransportMeans:truck-8891",
  "involvesPhysicalInfrastructure": "urn:ngsi-ld:PhysicalObject:terminal-madrid"
}
```

</details>

#### GateOutEvent NGSI-v2 normalized Example

Here is an example of a GateOutEvent in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GateOutEvent:gateoutevent-2026-0001",
  "type": "GateOutEvent",
  "name": {
    "type": "Text",
    "value": "Gate-Out, truck 8891 from Madrid rail terminal"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-09-03T15:10:00Z"
  },
  "hasTimestamp": {
    "type": "DateTime",
    "value": "2026-09-03T15:10:00Z"
  },
  "hasDateTimeType": {
    "type": "Text",
    "value": "Actual"
  },
  "hasMilestone": {
    "type": "Text",
    "value": "End"
  },
  "involvesBusinessTransaction": {
    "type": "URL",
    "value": "urn:ngsi-ld:GateOutOrder:gateout-2026-00987"
  },
  "involvesDigitalTwin": {
    "type": "URL",
    "value": "urn:ngsi-ld:TransportMeans:truck-8891"
  },
  "involvesPhysicalInfrastructure": {
    "type": "URL",
    "value": "urn:ngsi-ld:PhysicalObject:terminal-madrid"
  }
}
```

</details>

#### GateOutEvent NGSI-LD key-values Example

Here is an example of a GateOutEvent in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GateOutEvent:gateoutevent-2026-0001",
  "type": "GateOutEvent",
  "name": "Gate-Out, truck 8891 from Madrid rail terminal",
  "dateCreated": "2026-09-03T15:10:00Z",
  "hasTimestamp": "2026-09-03T15:10:00Z",
  "hasDateTimeType": "Actual",
  "hasMilestone": "End",
  "involvesBusinessTransaction": "urn:ngsi-ld:GateOutOrder:gateout-2026-00987",
  "involvesDigitalTwin": "urn:ngsi-ld:TransportMeans:truck-8891",
  "involvesPhysicalInfrastructure": "urn:ngsi-ld:PhysicalObject:terminal-madrid",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-event/models/GateOutEvent/context.jsonld"
  ]
}
```

</details>

#### GateOutEvent NGSI-LD normalized Example

Here is an example of a GateOutEvent in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GateOutEvent:gateoutevent-2026-0001",
  "type": "GateOutEvent",
  "name": {
    "type": "Property",
    "value": "Gate-Out, truck 8891 from Madrid rail terminal"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-09-03T15:10:00Z"
  },
  "hasTimestamp": {
    "type": "Property",
    "value": "2026-09-03T15:10:00Z"
  },
  "hasDateTimeType": {
    "type": "Property",
    "value": "Actual"
  },
  "hasMilestone": {
    "type": "Property",
    "value": "End"
  },
  "involvesBusinessTransaction": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:GateOutOrder:gateout-2026-00987"
  },
  "involvesDigitalTwin": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TransportMeans:truck-8891"
  },
  "involvesPhysicalInfrastructure": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PhysicalObject:terminal-madrid"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-event/models/GateOutEvent/context.jsonld"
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

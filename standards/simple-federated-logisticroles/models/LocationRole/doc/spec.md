<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: LocationRole
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-logisticroles)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A location such as a hub or port can have different roles depending on the context (LogisticRoles:LocationRoles, FEDeRATED Logistic Roles ontology, republished inline in the SIMPLE LogisticRoles document). Modeled generically -- see the roleType property -- rather than as 17 separate entity types, since every concrete subclass (PlaceOfLoading, PortOfCall, PlaceOfDelivery, etc.) shares the exact same three required relationships and adds no property of its own beyond a differentiating label/comment.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'LocationRole'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Human-readable label. Model: [https://schema.org/name](https://schema.org/name)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `roleType[uri]`: The specific LocationRoles subclass this location plays in this context (rdf:type in the source ontology, same treatment as brickClass in this repository's brick-schema candidate). PlaceOfDischarge is owl:equivalentClass to PlaceOfUnloading in the source -- both kept as distinct enum values since the source asserts both names. LocationRoles itself is included as the generic/unspecified role.
- `involvesLocation[uri]`: LogisticRoles:involves / simple-lr:involves (source uses one shared 'involves' predicate for all three related object types; split here into three separately-named relationships for validability). The physical location playing this role. Range: PhysicalInfrastructure:Location (out of scope of this candidate). Required: the source ontology asserts a minimum-cardinality-1 restriction on 'involves' targeting PhysicalInfrastructure:Location for LocationRoles.
- `involvesTransportMeans[uri]`: LogisticRoles:involves / simple-lr:involves (see involvesLocation note on the shared source predicate). The transport means this location-role occurrence relates to. Range: DigitalTwin:TransportMeans (out of scope of this candidate). Required: the source ontology asserts a minimum-cardinality-1 restriction on 'involves' targeting DigitalTwin:TransportMeans for LocationRoles.
- `involvesEvent[uri]`: LogisticRoles:involves / simple-lr:involves (see involvesLocation note on the shared source predicate). The logistics event this location-role occurrence relates to. Range: Event:Event (out of scope of this candidate). Required: the source ontology asserts a minimum-cardinality-1 restriction on 'involves' targeting Event:Event for LocationRoles.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `involvesEvent`
- `involvesLocation`
- `involvesTransportMeans`
- `roleType`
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
LocationRole:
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
      - LocationRole
      description: NGSI-LD Entity type. It must be equal to 'LocationRole'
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
    roleType:
      type: string
      format: uri
      enum:
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#LocationRoles
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PlaceOfAcceptance
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PlaceOfArrival
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PlaceOfBorderCrossing
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PlaceOfCall
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PlaceOfDelivery
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PlaceOfDeparture
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PlaceOfDischarge
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PlaceOfLoading
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PlaceOfReceipt
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PlaceOfStripping
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PlaceOfStuffing
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PlaceOfUnloading
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#DropOffLocation
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PickupLocation
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PortOfCall
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PortOfDischarge
      - https://ontology.tno.nl/logistics/federated/LogisticRoles#PortOfLoading
      description: The specific LocationRoles subclass this location plays in this context (rdf:type in the source ontology, same treatment as brickClass in this repository's brick-schema candidate). PlaceOfDischarge is owl:equivalentClass to PlaceOfUnloading in the source -- both kept as distinct enum values since the source asserts both names. LocationRoles itself is included as the generic/unspecified role.
      x-ngsi:
        type: Relationship
    involvesLocation:
      type: string
      format: uri
      description: 'LogisticRoles:involves / simple-lr:involves (source uses one shared ''involves'' predicate for all three related object types; split here into three separately-named relationships for validability). The physical location playing this role. Range: PhysicalInfrastructure:Location (out of scope of this candidate). Required: the source ontology asserts a minimum-cardinality-1 restriction on ''involves'' targeting PhysicalInfrastructure:Location for LocationRoles.'
      x-ngsi:
        type: Relationship
    involvesTransportMeans:
      type: string
      format: uri
      description: 'LogisticRoles:involves / simple-lr:involves (see involvesLocation note on the shared source predicate). The transport means this location-role occurrence relates to. Range: DigitalTwin:TransportMeans (out of scope of this candidate). Required: the source ontology asserts a minimum-cardinality-1 restriction on ''involves'' targeting DigitalTwin:TransportMeans for LocationRoles.'
      x-ngsi:
        type: Relationship
    involvesEvent:
      type: string
      format: uri
      description: 'LogisticRoles:involves / simple-lr:involves (see involvesLocation note on the shared source predicate). The logistics event this location-role occurrence relates to. Range: Event:Event (out of scope of this candidate). Required: the source ontology asserts a minimum-cardinality-1 restriction on ''involves'' targeting Event:Event for LocationRoles.'
      x-ngsi:
        type: Relationship
  type: object
  description: A location such as a hub or port can have different roles depending on the context (LogisticRoles:LocationRoles, FEDeRATED Logistic Roles ontology, republished inline in the SIMPLE LogisticRoles document). Modeled generically -- see the roleType property -- rather than as 17 separate entity types, since every concrete subclass (PlaceOfLoading, PortOfCall, PlaceOfDelivery, etc.) shares the exact same three required relationships and adds no property of its own beyond a differentiating label/comment.
  required:
  - id
  - type
  - roleType
  - involvesLocation
  - involvesTransportMeans
  - involvesEvent
  x-version: 0.0.1
  x-model-tags: FEDeRATED,SIMPLE,Logistics,LogisticRoles
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-logisticroles/models/LocationRole/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-logisticroles
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### LocationRole NGSI-v2 key-values Example

Here is an example of a LocationRole in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LocationRole:terminal-madrid-portofloading-4471",
  "type": "LocationRole",
  "name": "Madrid rail terminal as Port of Loading for train 4471",
  "dateCreated": "2026-09-03T05:30:00Z",
  "roleType": "https://ontology.tno.nl/logistics/federated/LogisticRoles#PortOfLoading",
  "involvesLocation": "urn:ngsi-ld:PhysicalObject:terminal-madrid",
  "involvesTransportMeans": "urn:ngsi-ld:TransportMeans:train-4471",
  "involvesEvent": "urn:ngsi-ld:Event:loading-event-4471"
}
```

</details>

#### LocationRole NGSI-v2 normalized Example

Here is an example of a LocationRole in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LocationRole:terminal-madrid-portofloading-4471",
  "type": "LocationRole",
  "name": {
    "type": "Text",
    "value": "Madrid rail terminal as Port of Loading for train 4471"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-09-03T05:30:00Z"
  },
  "roleType": {
    "type": "URL",
    "value": "https://ontology.tno.nl/logistics/federated/LogisticRoles#PortOfLoading"
  },
  "involvesLocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:PhysicalObject:terminal-madrid"
  },
  "involvesTransportMeans": {
    "type": "URL",
    "value": "urn:ngsi-ld:TransportMeans:train-4471"
  },
  "involvesEvent": {
    "type": "URL",
    "value": "urn:ngsi-ld:Event:loading-event-4471"
  }
}
```

</details>

#### LocationRole NGSI-LD key-values Example

Here is an example of a LocationRole in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LocationRole:terminal-madrid-portofloading-4471",
  "type": "LocationRole",
  "name": "Madrid rail terminal as Port of Loading for train 4471",
  "dateCreated": "2026-09-03T05:30:00Z",
  "roleType": "https://ontology.tno.nl/logistics/federated/LogisticRoles#PortOfLoading",
  "involvesLocation": "urn:ngsi-ld:PhysicalObject:terminal-madrid",
  "involvesTransportMeans": "urn:ngsi-ld:TransportMeans:train-4471",
  "involvesEvent": "urn:ngsi-ld:Event:loading-event-4471",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-logisticroles/models/LocationRole/context.jsonld"
  ]
}
```

</details>

#### LocationRole NGSI-LD normalized Example

Here is an example of a LocationRole in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LocationRole:terminal-madrid-portofloading-4471",
  "type": "LocationRole",
  "name": {
    "type": "Property",
    "value": "Madrid rail terminal as Port of Loading for train 4471"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-09-03T05:30:00Z"
  },
  "roleType": {
    "type": "Relationship",
    "object": "https://ontology.tno.nl/logistics/federated/LogisticRoles#PortOfLoading"
  },
  "involvesLocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PhysicalObject:terminal-madrid"
  },
  "involvesTransportMeans": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TransportMeans:train-4471"
  },
  "involvesEvent": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Event:loading-event-4471"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-logisticroles/models/LocationRole/context.jsonld"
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

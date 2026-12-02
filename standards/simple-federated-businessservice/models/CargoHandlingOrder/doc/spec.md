<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CargoHandlingOrder
==========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-businessservice)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Business transaction where an organisation is responsible for managing some cargo, e.g. inside a rail terminal (simple-bs:CargoHandlingOrder, SIMPLE extension to the FEDeRATED Business Service ontology, subclass of Order, itself a subclass of BusinessTransaction).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CargoHandlingOrder'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Human-readable label. Model: [https://schema.org/name](https://schema.org/name)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `createdBy[string]`: businessService:createdBy (inherited from BusinessTransaction via Order). Creator of the business transaction.
- `hasSequenceNumber[string]`: businessService:hasSequenceNumber (inherited from BusinessTransaction via Order).
- `transportPlanIssuanceTime[date-time]`: businessService:transportPlanIssuanceTime (inherited from BusinessTransaction via Order).
- `transportPlanSequenceNumber[string]`: businessService:transportPlanSequenceNumber (inherited from BusinessTransaction via Order).
- `transportPlanTotalNumber[string]`: businessService:transportPlanTotalNumber (inherited from BusinessTransaction via Order).
- `dischargePortOfCall[string]`: simple-bs:dischargePortOfCall (SIMPLE extension, domain BusinessTransaction, inherited via Order). Port attended within a voyage to discharge the cargo.
- `loadPortOfCall[string]`: simple-bs:loadPortOfCall (SIMPLE extension, domain BusinessTransaction, inherited via Order). Port attended within a voyage to load the cargo.
- `cargoManifest[string]`: simple-bs:cargoManifest. The number that identifies the cargo manifest document in maritime transport.
- `hasService[uri]`: businessService:hasService (inherited from BusinessTransaction via Order). The logistics service this order is part of. Range: LogisticsService (this candidate's TransportService or CargoHandlingService).
- `involvedActor[array]`: businessService:involvedActor (inherited from BusinessTransaction via Order). Legal persons playing a role in this order. Range: LegalPerson (out of scope of this candidate).
- `involvedEvent[array]`: businessService:involvedEvent (inherited from BusinessTransaction via Order). Logistics events involved with this order. Range: Event (out of scope of this candidate).
- `partOfTransportMovementType[uri]`: businessService:partOfTransportMovementType (inherited from BusinessTransaction via Order). Whether this order is part of main-, on- or pre-carriage. Range: Classifications:TransportMovementType (out of scope of this candidate).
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
CargoHandlingOrder:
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
      - CargoHandlingOrder
      description: NGSI-LD Entity type. It must be equal to 'CargoHandlingOrder'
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
    createdBy:
      type: string
      description: businessService:createdBy (inherited from BusinessTransaction via Order). Creator of the business transaction.
      x-ngsi:
        type: Property
    hasSequenceNumber:
      type: string
      description: businessService:hasSequenceNumber (inherited from BusinessTransaction via Order).
      x-ngsi:
        type: Property
    transportPlanIssuanceTime:
      type: string
      format: date-time
      description: businessService:transportPlanIssuanceTime (inherited from BusinessTransaction via Order).
      x-ngsi:
        type: Property
    transportPlanSequenceNumber:
      type: string
      description: businessService:transportPlanSequenceNumber (inherited from BusinessTransaction via Order).
      x-ngsi:
        type: Property
    transportPlanTotalNumber:
      type: string
      description: businessService:transportPlanTotalNumber (inherited from BusinessTransaction via Order).
      x-ngsi:
        type: Property
    dischargePortOfCall:
      type: string
      description: simple-bs:dischargePortOfCall (SIMPLE extension, domain BusinessTransaction, inherited via Order). Port attended within a voyage to discharge the cargo.
      x-ngsi:
        type: Property
    loadPortOfCall:
      type: string
      description: simple-bs:loadPortOfCall (SIMPLE extension, domain BusinessTransaction, inherited via Order). Port attended within a voyage to load the cargo.
      x-ngsi:
        type: Property
    cargoManifest:
      type: string
      description: simple-bs:cargoManifest. The number that identifies the cargo manifest document in maritime transport.
      x-ngsi:
        type: Property
    hasService:
      type: string
      format: uri
      description: 'businessService:hasService (inherited from BusinessTransaction via Order). The logistics service this order is part of. Range: LogisticsService (this candidate''s TransportService or CargoHandlingService).'
      x-ngsi:
        type: Relationship
    involvedActor:
      type: array
      items:
        type: string
        format: uri
      description: 'businessService:involvedActor (inherited from BusinessTransaction via Order). Legal persons playing a role in this order. Range: LegalPerson (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
    involvedEvent:
      type: array
      items:
        type: string
        format: uri
      description: 'businessService:involvedEvent (inherited from BusinessTransaction via Order). Logistics events involved with this order. Range: Event (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
    partOfTransportMovementType:
      type: string
      format: uri
      description: 'businessService:partOfTransportMovementType (inherited from BusinessTransaction via Order). Whether this order is part of main-, on- or pre-carriage. Range: Classifications:TransportMovementType (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
  type: object
  description: Business transaction where an organisation is responsible for managing some cargo, e.g. inside a rail terminal (simple-bs:CargoHandlingOrder, SIMPLE extension to the FEDeRATED Business Service ontology, subclass of Order, itself a subclass of BusinessTransaction).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: FEDeRATED,SIMPLE,Logistics,BusinessService
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/CargoHandlingOrder/schema.json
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

#### CargoHandlingOrder NGSI-v2 key-values Example

Here is an example of a CargoHandlingOrder in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CargoHandlingOrder:cho-2026-00812",
  "type": "CargoHandlingOrder",
  "name": "Cargo handling order, container MSKU1234567",
  "dateCreated": "2026-09-02T07:00:00Z",
  "createdBy": "terminal-tos-system",
  "hasSequenceNumber": "CHO-00812",
  "transportPlanIssuanceTime": "2026-09-02T07:00:00Z",
  "cargoManifest": "MAN-2026-55231",
  "hasService": "urn:ngsi-ld:CargoHandlingService:chs-001",
  "involvedActor": [
    "urn:ngsi-ld:LegalPerson:terminal-operator-010"
  ],
  "partOfTransportMovementType": "urn:ngsi-ld:TransportMovementType:maincarriage"
}
```

</details>

#### CargoHandlingOrder NGSI-v2 normalized Example

Here is an example of a CargoHandlingOrder in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CargoHandlingOrder:cho-2026-00812",
  "type": "CargoHandlingOrder",
  "name": {
    "type": "Text",
    "value": "Cargo handling order, container MSKU1234567"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-09-02T07:00:00Z"
  },
  "createdBy": {
    "type": "Text",
    "value": "terminal-tos-system"
  },
  "hasSequenceNumber": {
    "type": "Text",
    "value": "CHO-00812"
  },
  "transportPlanIssuanceTime": {
    "type": "DateTime",
    "value": "2026-09-02T07:00:00Z"
  },
  "cargoManifest": {
    "type": "Text",
    "value": "MAN-2026-55231"
  },
  "hasService": {
    "type": "URL",
    "value": "urn:ngsi-ld:CargoHandlingService:chs-001"
  },
  "involvedActor": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:LegalPerson:terminal-operator-010"
    ]
  },
  "partOfTransportMovementType": {
    "type": "URL",
    "value": "urn:ngsi-ld:TransportMovementType:maincarriage"
  }
}
```

</details>

#### CargoHandlingOrder NGSI-LD key-values Example

Here is an example of a CargoHandlingOrder in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CargoHandlingOrder:cho-2026-00812",
  "type": "CargoHandlingOrder",
  "name": "Cargo handling order, container MSKU1234567",
  "dateCreated": "2026-09-02T07:00:00Z",
  "createdBy": "terminal-tos-system",
  "hasSequenceNumber": "CHO-00812",
  "transportPlanIssuanceTime": "2026-09-02T07:00:00Z",
  "cargoManifest": "MAN-2026-55231",
  "hasService": "urn:ngsi-ld:CargoHandlingService:chs-001",
  "involvedActor": [
    "urn:ngsi-ld:LegalPerson:terminal-operator-010"
  ],
  "partOfTransportMovementType": "urn:ngsi-ld:TransportMovementType:maincarriage",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/CargoHandlingOrder/context.jsonld"
  ]
}
```

</details>

#### CargoHandlingOrder NGSI-LD normalized Example

Here is an example of a CargoHandlingOrder in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CargoHandlingOrder:cho-2026-00812",
  "type": "CargoHandlingOrder",
  "name": {
    "type": "Property",
    "value": "Cargo handling order, container MSKU1234567"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-09-02T07:00:00Z"
  },
  "createdBy": {
    "type": "Property",
    "value": "terminal-tos-system"
  },
  "hasSequenceNumber": {
    "type": "Property",
    "value": "CHO-00812"
  },
  "transportPlanIssuanceTime": {
    "type": "Property",
    "value": "2026-09-02T07:00:00Z"
  },
  "cargoManifest": {
    "type": "Property",
    "value": "MAN-2026-55231"
  },
  "hasService": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CargoHandlingService:chs-001"
  },
  "involvedActor": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:LegalPerson:terminal-operator-010"
    ]
  },
  "partOfTransportMovementType": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TransportMovementType:maincarriage"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/CargoHandlingOrder/context.jsonld"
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

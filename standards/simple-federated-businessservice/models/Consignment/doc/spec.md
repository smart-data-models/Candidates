<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Consignment
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-businessservice)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A business transaction of a shipper as customer with a service provider (e.g. a carrier or forwarder) for the transport of goods or containers from one location to another, where all goods and containers have to arrive in a given time period (businessService:Consignment, FEDeRATED Business Service ontology, subclass of BusinessTransaction), extended by the SIMPLE project with delivery time windows, a booking list and arrival/departure location relationships.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Consignment'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Human-readable label. Model: [https://schema.org/name](https://schema.org/name)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `createdBy[string]`: businessService:createdBy (inherited from BusinessTransaction). Creator of the business transaction.
- `hasSequenceNumber[string]`: businessService:hasSequenceNumber (inherited from BusinessTransaction). The business transaction's sequence number. Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment specifically.
- `transportPlanIssuanceTime[date-time]`: businessService:transportPlanIssuanceTime (inherited from BusinessTransaction). Date that the transport plan is issued.
- `transportPlanSequenceNumber[string]`: businessService:transportPlanSequenceNumber (inherited from BusinessTransaction).
- `transportPlanTotalNumber[string]`: businessService:transportPlanTotalNumber (inherited from BusinessTransaction).
- `dischargePortOfCall[string]`: simple-bs:dischargePortOfCall (SIMPLE extension, domain BusinessTransaction, inherited via Consignment rdfs:subClassOf BusinessTransaction). Port attended within a voyage to discharge the cargo; a technical term used in official shipping documents.
- `loadPortOfCall[string]`: simple-bs:loadPortOfCall (SIMPLE extension, domain BusinessTransaction, inherited via Consignment rdfs:subClassOf BusinessTransaction). Port attended within a voyage to load the cargo.
- `consignmentCreationTime[date-time]`: businessService:consignmentCreationTime. Time that the Consignment is created.
- `consignmentUpdateTime[date-time]`: businessService:consignmentUpdateTime. Time that the Consignment is updated.
- `numberofPackages[integer]`: DigitalTwin:numberofPackages. Number of packages in this consignment. Name preserved verbatim from the source ontology (not renamed to 'numberOfPackages'). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.
- `bookingList[string]`: simple-bs:bookingList (SIMPLE extension). List of numbers associated to a Consignment, relevant in the maritime leg of a business transaction; normally reflected in a booking confirmation.
- `earliestDeliveryTime[date-time]`: simple-bs:earliestDeliveryTime (SIMPLE extension). Earliest time at which this consignment can be delivered to the final destination.
- `expectedDeliveryTime[date-time]`: simple-bs:expectedDeliveryTime (SIMPLE extension). Expected delivery time for this consignment.
- `latestDeliveryTime[date-time]`: simple-bs:latestDeliveryTime (SIMPLE extension). Latest time by which this consignment should be delivered to the final destination.
- `hasService[uri]`: businessService:hasService (inherited from BusinessTransaction). The logistics service this business transaction is part of. Range: LogisticsService (this candidate's TransportService or CargoHandlingService, or an out-of-scope LogisticsService subtype).
- `involvedActor[array]`: businessService:involvedActor (inherited from BusinessTransaction). Legal persons (enterprises, organizations, natural persons) playing a role in this consignment. Range: LegalPerson (out of scope of this candidate). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.
- `involvedEvent[array]`: businessService:involvedEvent (inherited from BusinessTransaction). Logistics events involved with this consignment. Range: Event (FEDeRATED Event module, out of scope of this candidate).
- `partOfTransportMovementType[uri]`: businessService:partOfTransportMovementType (inherited from BusinessTransaction). Whether this consignment is part of main-, on- or pre-carriage. Range: Classifications:TransportMovementType (out of scope of this candidate). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.
- `goodsTypeCode[array]`: DigitalTwin:goodsTypeCode. Type code(s) of the goods in this consignment. Range: Classifications:GoodsTypeCode (out of scope of this candidate). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.
- `usedGoods[array]`: businessService:usedGoods. Goods that are part of this consignment. Range: DigitalTwin:Goods (out of scope of this candidate). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.
- `usedPackage[array]`: businessService:usedPackage. Packages that are part of this consignment. Range: DigitalTwin:Package (out of scope of this candidate). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.
- `usedTransportEquipment[array]`: businessService:usedTransportEquipment. Transport equipment used for this consignment. Range: DigitalTwin:Equipment (out of scope of this candidate). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.
- `hasArrivalLocation[uri]`: simple-bs:hasArrivalLocation (SIMPLE extension, subPropertyOf businessService:hasLocation). Arrival location of this consignment. Range: DigitalTwin:PhysicalObject, per the SIMPLE ontology's own asserted range (out of scope of this candidate).
- `hasDepartureLocation[uri]`: simple-bs:hasDepartureLocation (SIMPLE extension, subPropertyOf businessService:hasLocation). Departure location of this consignment. Range: DigitalTwin:PhysicalObject (out of scope of this candidate).
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `goodsTypeCode`
- `hasSequenceNumber`
- `id`
- `involvedActor`
- `numberofPackages`
- `partOfTransportMovementType`
- `type`
- `usedGoods`
- `usedPackage`
- `usedTransportEquipment`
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
Consignment:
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
      - Consignment
      description: NGSI-LD Entity type. It must be equal to 'Consignment'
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
      description: businessService:createdBy (inherited from BusinessTransaction). Creator of the business transaction.
      x-ngsi:
        type: Property
    hasSequenceNumber:
      type: string
      description: 'businessService:hasSequenceNumber (inherited from BusinessTransaction). The business transaction''s sequence number. Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment specifically.'
      x-ngsi:
        type: Property
    transportPlanIssuanceTime:
      type: string
      format: date-time
      description: businessService:transportPlanIssuanceTime (inherited from BusinessTransaction). Date that the transport plan is issued.
      x-ngsi:
        type: Property
    transportPlanSequenceNumber:
      type: string
      description: businessService:transportPlanSequenceNumber (inherited from BusinessTransaction).
      x-ngsi:
        type: Property
    transportPlanTotalNumber:
      type: string
      description: businessService:transportPlanTotalNumber (inherited from BusinessTransaction).
      x-ngsi:
        type: Property
    dischargePortOfCall:
      type: string
      description: simple-bs:dischargePortOfCall (SIMPLE extension, domain BusinessTransaction, inherited via Consignment rdfs:subClassOf BusinessTransaction). Port attended within a voyage to discharge the cargo; a technical term used in official shipping documents.
      x-ngsi:
        type: Property
    loadPortOfCall:
      type: string
      description: simple-bs:loadPortOfCall (SIMPLE extension, domain BusinessTransaction, inherited via Consignment rdfs:subClassOf BusinessTransaction). Port attended within a voyage to load the cargo.
      x-ngsi:
        type: Property
    consignmentCreationTime:
      type: string
      format: date-time
      description: businessService:consignmentCreationTime. Time that the Consignment is created.
      x-ngsi:
        type: Property
    consignmentUpdateTime:
      type: string
      format: date-time
      description: businessService:consignmentUpdateTime. Time that the Consignment is updated.
      x-ngsi:
        type: Property
    numberofPackages:
      type: integer
      description: 'DigitalTwin:numberofPackages. Number of packages in this consignment. Name preserved verbatim from the source ontology (not renamed to ''numberOfPackages''). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.'
      x-ngsi:
        type: Property
    bookingList:
      type: string
      description: simple-bs:bookingList (SIMPLE extension). List of numbers associated to a Consignment, relevant in the maritime leg of a business transaction; normally reflected in a booking confirmation.
      x-ngsi:
        type: Property
    earliestDeliveryTime:
      type: string
      format: date-time
      description: simple-bs:earliestDeliveryTime (SIMPLE extension). Earliest time at which this consignment can be delivered to the final destination.
      x-ngsi:
        type: Property
    expectedDeliveryTime:
      type: string
      format: date-time
      description: simple-bs:expectedDeliveryTime (SIMPLE extension). Expected delivery time for this consignment.
      x-ngsi:
        type: Property
    latestDeliveryTime:
      type: string
      format: date-time
      description: simple-bs:latestDeliveryTime (SIMPLE extension). Latest time by which this consignment should be delivered to the final destination.
      x-ngsi:
        type: Property
    hasService:
      type: string
      format: uri
      description: 'businessService:hasService (inherited from BusinessTransaction). The logistics service this business transaction is part of. Range: LogisticsService (this candidate''s TransportService or CargoHandlingService, or an out-of-scope LogisticsService subtype).'
      x-ngsi:
        type: Relationship
    involvedActor:
      type: array
      items:
        type: string
        format: uri
      description: 'businessService:involvedActor (inherited from BusinessTransaction). Legal persons (enterprises, organizations, natural persons) playing a role in this consignment. Range: LegalPerson (out of scope of this candidate). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.'
      x-ngsi:
        type: Relationship
    involvedEvent:
      type: array
      items:
        type: string
        format: uri
      description: 'businessService:involvedEvent (inherited from BusinessTransaction). Logistics events involved with this consignment. Range: Event (FEDeRATED Event module, out of scope of this candidate).'
      x-ngsi:
        type: Relationship
    partOfTransportMovementType:
      type: string
      format: uri
      description: 'businessService:partOfTransportMovementType (inherited from BusinessTransaction). Whether this consignment is part of main-, on- or pre-carriage. Range: Classifications:TransportMovementType (out of scope of this candidate). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.'
      x-ngsi:
        type: Relationship
    goodsTypeCode:
      type: array
      items:
        type: string
        format: uri
      description: 'DigitalTwin:goodsTypeCode. Type code(s) of the goods in this consignment. Range: Classifications:GoodsTypeCode (out of scope of this candidate). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.'
      x-ngsi:
        type: Relationship
    usedGoods:
      type: array
      items:
        type: string
        format: uri
      description: 'businessService:usedGoods. Goods that are part of this consignment. Range: DigitalTwin:Goods (out of scope of this candidate). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.'
      x-ngsi:
        type: Relationship
    usedPackage:
      type: array
      items:
        type: string
        format: uri
      description: 'businessService:usedPackage. Packages that are part of this consignment. Range: DigitalTwin:Package (out of scope of this candidate). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.'
      x-ngsi:
        type: Relationship
    usedTransportEquipment:
      type: array
      items:
        type: string
        format: uri
      description: 'businessService:usedTransportEquipment. Transport equipment used for this consignment. Range: DigitalTwin:Equipment (out of scope of this candidate). Required: base ontology asserts a minimum-cardinality-1 restriction on this property for Consignment.'
      x-ngsi:
        type: Relationship
    hasArrivalLocation:
      type: string
      format: uri
      description: 'simple-bs:hasArrivalLocation (SIMPLE extension, subPropertyOf businessService:hasLocation). Arrival location of this consignment. Range: DigitalTwin:PhysicalObject, per the SIMPLE ontology''s own asserted range (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
    hasDepartureLocation:
      type: string
      format: uri
      description: 'simple-bs:hasDepartureLocation (SIMPLE extension, subPropertyOf businessService:hasLocation). Departure location of this consignment. Range: DigitalTwin:PhysicalObject (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
  type: object
  description: A business transaction of a shipper as customer with a service provider (e.g. a carrier or forwarder) for the transport of goods or containers from one location to another, where all goods and containers have to arrive in a given time period (businessService:Consignment, FEDeRATED Business Service ontology, subclass of BusinessTransaction), extended by the SIMPLE project with delivery time windows, a booking list and arrival/departure location relationships.
  required:
  - id
  - type
  - hasSequenceNumber
  - numberofPackages
  - involvedActor
  - partOfTransportMovementType
  - goodsTypeCode
  - usedGoods
  - usedPackage
  - usedTransportEquipment
  x-version: 0.0.1
  x-model-tags: FEDeRATED,SIMPLE,Logistics,BusinessService
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/Consignment/schema.json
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

#### Consignment NGSI-v2 key-values Example

Here is an example of a Consignment in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Consignment:cons-2026-004471",
  "type": "Consignment",
  "name": "Consignment 2026-004471, Algeciras to Madrid",
  "dateCreated": "2026-09-01T08:00:00Z",
  "hasSequenceNumber": "SEQ-004471",
  "transportPlanIssuanceTime": "2026-08-30T10:00:00Z",
  "transportPlanSequenceNumber": "1",
  "transportPlanTotalNumber": "1",
  "dischargePortOfCall": "ESALG",
  "consignmentCreationTime": "2026-08-30T10:00:00Z",
  "numberofPackages": 24,
  "bookingList": "BK-778241",
  "earliestDeliveryTime": "2026-09-03T06:00:00Z",
  "expectedDeliveryTime": "2026-09-03T14:00:00Z",
  "latestDeliveryTime": "2026-09-04T18:00:00Z",
  "hasService": "urn:ngsi-ld:TransportService:ts-rail-001",
  "involvedActor": [
    "urn:ngsi-ld:LegalPerson:shipper-001",
    "urn:ngsi-ld:LegalPerson:carrier-002"
  ],
  "partOfTransportMovementType": "urn:ngsi-ld:TransportMovementType:maincarriage",
  "goodsTypeCode": [
    "urn:ngsi-ld:GoodsTypeCode:general-cargo"
  ],
  "usedGoods": [
    "urn:ngsi-ld:Goods:goods-4471-01"
  ],
  "usedPackage": [
    "urn:ngsi-ld:Package:pkg-4471-01"
  ],
  "usedTransportEquipment": [
    "urn:ngsi-ld:Equipment:container-msku1234567"
  ],
  "hasArrivalLocation": "urn:ngsi-ld:PhysicalObject:terminal-madrid",
  "hasDepartureLocation": "urn:ngsi-ld:PhysicalObject:terminal-algeciras"
}
```

</details>

#### Consignment NGSI-v2 normalized Example

Here is an example of a Consignment in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Consignment:cons-2026-004471",
  "type": "Consignment",
  "name": {
    "type": "Text",
    "value": "Consignment 2026-004471, Algeciras to Madrid"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-09-01T08:00:00Z"
  },
  "hasSequenceNumber": {
    "type": "Text",
    "value": "SEQ-004471"
  },
  "transportPlanIssuanceTime": {
    "type": "DateTime",
    "value": "2026-08-30T10:00:00Z"
  },
  "transportPlanSequenceNumber": {
    "type": "Text",
    "value": "1"
  },
  "transportPlanTotalNumber": {
    "type": "Text",
    "value": "1"
  },
  "dischargePortOfCall": {
    "type": "Text",
    "value": "ESALG"
  },
  "consignmentCreationTime": {
    "type": "DateTime",
    "value": "2026-08-30T10:00:00Z"
  },
  "numberofPackages": {
    "type": "Number",
    "value": 24
  },
  "bookingList": {
    "type": "Text",
    "value": "BK-778241"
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
  "hasService": {
    "type": "URL",
    "value": "urn:ngsi-ld:TransportService:ts-rail-001"
  },
  "involvedActor": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:LegalPerson:shipper-001",
      "urn:ngsi-ld:LegalPerson:carrier-002"
    ]
  },
  "partOfTransportMovementType": {
    "type": "URL",
    "value": "urn:ngsi-ld:TransportMovementType:maincarriage"
  },
  "goodsTypeCode": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:GoodsTypeCode:general-cargo"
    ]
  },
  "usedGoods": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Goods:goods-4471-01"
    ]
  },
  "usedPackage": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Package:pkg-4471-01"
    ]
  },
  "usedTransportEquipment": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Equipment:container-msku1234567"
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

#### Consignment NGSI-LD key-values Example

Here is an example of a Consignment in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Consignment:cons-2026-004471",
  "type": "Consignment",
  "name": "Consignment 2026-004471, Algeciras to Madrid",
  "dateCreated": "2026-09-01T08:00:00Z",
  "hasSequenceNumber": "SEQ-004471",
  "transportPlanIssuanceTime": "2026-08-30T10:00:00Z",
  "transportPlanSequenceNumber": "1",
  "transportPlanTotalNumber": "1",
  "dischargePortOfCall": "ESALG",
  "consignmentCreationTime": "2026-08-30T10:00:00Z",
  "numberofPackages": 24,
  "bookingList": "BK-778241",
  "earliestDeliveryTime": "2026-09-03T06:00:00Z",
  "expectedDeliveryTime": "2026-09-03T14:00:00Z",
  "latestDeliveryTime": "2026-09-04T18:00:00Z",
  "hasService": "urn:ngsi-ld:TransportService:ts-rail-001",
  "involvedActor": [
    "urn:ngsi-ld:LegalPerson:shipper-001",
    "urn:ngsi-ld:LegalPerson:carrier-002"
  ],
  "partOfTransportMovementType": "urn:ngsi-ld:TransportMovementType:maincarriage",
  "goodsTypeCode": [
    "urn:ngsi-ld:GoodsTypeCode:general-cargo"
  ],
  "usedGoods": [
    "urn:ngsi-ld:Goods:goods-4471-01"
  ],
  "usedPackage": [
    "urn:ngsi-ld:Package:pkg-4471-01"
  ],
  "usedTransportEquipment": [
    "urn:ngsi-ld:Equipment:container-msku1234567"
  ],
  "hasArrivalLocation": "urn:ngsi-ld:PhysicalObject:terminal-madrid",
  "hasDepartureLocation": "urn:ngsi-ld:PhysicalObject:terminal-algeciras",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/Consignment/context.jsonld"
  ]
}
```

</details>

#### Consignment NGSI-LD normalized Example

Here is an example of a Consignment in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Consignment:cons-2026-004471",
  "type": "Consignment",
  "name": {
    "type": "Property",
    "value": "Consignment 2026-004471, Algeciras to Madrid"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-09-01T08:00:00Z"
  },
  "hasSequenceNumber": {
    "type": "Property",
    "value": "SEQ-004471"
  },
  "transportPlanIssuanceTime": {
    "type": "Property",
    "value": "2026-08-30T10:00:00Z"
  },
  "transportPlanSequenceNumber": {
    "type": "Property",
    "value": "1"
  },
  "transportPlanTotalNumber": {
    "type": "Property",
    "value": "1"
  },
  "dischargePortOfCall": {
    "type": "Property",
    "value": "ESALG"
  },
  "consignmentCreationTime": {
    "type": "Property",
    "value": "2026-08-30T10:00:00Z"
  },
  "numberofPackages": {
    "type": "Property",
    "value": 24
  },
  "bookingList": {
    "type": "Property",
    "value": "BK-778241"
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
  "hasService": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TransportService:ts-rail-001"
  },
  "involvedActor": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:LegalPerson:shipper-001",
      "urn:ngsi-ld:LegalPerson:carrier-002"
    ]
  },
  "partOfTransportMovementType": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TransportMovementType:maincarriage"
  },
  "goodsTypeCode": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:GoodsTypeCode:general-cargo"
    ]
  },
  "usedGoods": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Goods:goods-4471-01"
    ]
  },
  "usedPackage": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Package:pkg-4471-01"
    ]
  },
  "usedTransportEquipment": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Equipment:container-msku1234567"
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
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-businessservice/models/Consignment/context.jsonld"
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

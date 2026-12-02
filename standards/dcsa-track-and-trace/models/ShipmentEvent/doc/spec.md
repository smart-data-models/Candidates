<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ShipmentEvent
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The shipment event entity is a specialization of the event entity to support specification of data that only applies to a shipment event. (DCSA Track & Trace 2.2.0, OpenAPI component shipmentEvent; field names kept verbatim; deprecated fields left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ShipmentEvent:&lt;eventID&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ShipmentEvent'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `eventID[uuid]`: The unique identifier for the event (the message - not the source). NB: This field should be considered Metadata. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventID](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventID)
- `eventCreatedDateTime[date-time]`: The timestamp of when the event was created. NB: This field should be considered Metadata. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventCreatedDateTime](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventCreatedDateTime)
- `eventType[string]`: The Event Type of the object - to be used as a discriminator. NB: This field should be considered Metadata. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventType](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventType)
- `eventClassifierCode[string]`: Code for the event classifier can be - ACT (Actual) - PLN (Planned) - EST (Estimated). Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventClassifierCode](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventClassifierCode)
- `eventDateTime[date-time]`: Value for eventDateTime must be the same value as eventCreatedDateTime. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventDateTime](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventDateTime)
- `shipmentEventTypeCode[string]`: The status of the document in the process. Possible values are - RECE (Received) - DRFT (Drafted) - PENA (Pending Approval) - PENU (Pending Update) - REJE (Rejected) - APPR (Approved) - ISSU (Issued) - SURR (Surrendered) - SUBM (Submitted) - VOID (Void) - CONF (Confirmed) - REQS (Requested) - CMPL (Completed) - HOLD (On Hold) - RELS (Released) More details can be found on GitHub. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/shipmentEventTypeCode](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/shipmentEventTypeCode)
- `documentID[string]`: The id of the object defined by the documentTypeCode. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/documentID](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/documentID)
- `documentTypeCode[string]`: The code to identify the type of information documentID points to. Can be one of the following values - CBR (Carrier Booking Request Reference) - BKG (Booking) - SHI (Shipping Instruction) - SRM (Shipment Release Message) - TRD (Transport Document) - ARN (Arrival Notice) - VGM (Verified Gross Mass) - CAS (Cargo Survey) - CUS (Customs Inspection) - DGD (Dangerous Goods Declaration) - OOG (Out of Gauge) More details can be found on GitHub. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/documentTypeCode](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/documentTypeCode)
- `reason[string]`: Reason field in a Shipment event. This field can be used to explain why a specific event has been sent. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/reason](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/reason)
- `references[array]`: . Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/references](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/references)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `documentID`
- `documentTypeCode`
- `eventClassifierCode`
- `eventCreatedDateTime`
- `eventDateTime`
- `eventType`
- `id`
- `shipmentEventTypeCode`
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
ShipmentEvent:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ShipmentEvent:<eventID>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ShipmentEvent
      description: NGSI-LD Entity type. It must be equal to 'ShipmentEvent'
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
      description: A sequence of characters giving the original source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    eventID:
      type: string
      description: 'The unique identifier for the event (the message - not the source). NB: This field should be considered Metadata'
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventID
      format: uuid
      examples:
      - 3cecb101-7a1a-43a4-9d62-e88a131651e2
    eventCreatedDateTime:
      type: string
      description: 'The timestamp of when the event was created. NB: This field should be considered Metadata'
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventCreatedDateTime
      format: date-time
      examples:
      - '2021-01-09T14:12:56+01:00'
    eventType:
      type: string
      description: 'The Event Type of the object - to be used as a discriminator. NB: This field should be considered Metadata'
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventType
      examples:
      - SHIPMENT
      enum:
      - SHIPMENT
    eventClassifierCode:
      type: string
      description: Code for the event classifier can be - ACT (Actual) - PLN (Planned) - EST (Estimated)
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventClassifierCode
      examples:
      - ACT
      enum:
      - ACT
      - PLN
      - EST
    eventDateTime:
      type: string
      description: Value for eventDateTime must be the same value as eventCreatedDateTime
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventDateTime
      format: date-time
      examples:
      - '2019-11-12T07:41:00+08:30'
    shipmentEventTypeCode:
      type: string
      description: The status of the document in the process. Possible values are - RECE (Received) - DRFT (Drafted) - PENA (Pending Approval) - PENU (Pending Update) - REJE (Rejected) - APPR (Approved) - ISSU (Issued) - SURR (Surrendered) - SUBM (Submitted) - VOID (Void) - CONF (Confirmed) - REQS (Requested) - CMPL (Completed) - HOLD (On Hold) - RELS (Released) More details can be found on GitHub
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/shipmentEventTypeCode
      examples:
      - DRFT
      enum:
      - RECE
      - DRFT
      - PENA
      - PENU
      - REJE
      - APPR
      - ISSU
      - SURR
      - SUBM
      - VOID
      - CONF
      - REQS
      - CMPL
      - HOLD
      - RELS
    documentID:
      type: string
      description: The id of the object defined by the documentTypeCode.
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/documentID
      examples:
      - the-id-of-the-documentTypeCode
    documentTypeCode:
      maxLength: 3
      type: string
      description: The code to identify the type of information documentID points to. Can be one of the following values - CBR (Carrier Booking Request Reference) - BKG (Booking) - SHI (Shipping Instruction) - SRM (Shipment Release Message) - TRD (Transport Document) - ARN (Arrival Notice) - VGM (Verified Gross Mass) - CAS (Cargo Survey) - CUS (Customs Inspection) - DGD (Dangerous Goods Declaration) - OOG (Out of Gauge) More details can be found on GitHub
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/documentTypeCode
      examples:
      - SHI
      enum:
      - CBR
      - BKG
      - SHI
      - SRM
      - TRD
      - ARN
      - VGM
      - CAS
      - CUS
      - DGD
      - OOG
    reason:
      type: string
      description: Reason field in a Shipment event. This field can be used to explain why a specific event has been sent.
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/reason
      examples:
      - The following attributes are missing...
    references:
      type: array
      items:
        type: object
        properties:
          referenceType:
            type: string
            description: The reference type codes defined by DCSA. - FF (Freight Forwarder’s Reference) - SI (Shipper’s Reference) - PO (Purchase Order Reference) - CR (Customer’s Reference) - AAO (Consignee’s Reference) - EQ (Equipment Reference)
            examples:
            - FF
            enum:
            - FF
            - SI
            - PO
            - CR
            - AAO
            - EQ
          referenceValue:
            maxLength: 100
            type: string
            description: The actual value of the reference.
        required:
        - referenceType
        - referenceValue
        description: references provided by the shipper or freight forwarder at the time of booking or at the time of providing shipping instruction. Carriers share it back when providing track and trace event updates, some are also printed on the B/L. Customers can use these references to track shipments in their internal systems.
      description: ''
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/references
  type: object
  description: The shipment event entity is a specialization of the event entity to support specification of data that only applies to a shipment event. (DCSA Track & Trace 2.2.0, OpenAPI component shipmentEvent; field names kept verbatim; deprecated fields left out.)
  required:
  - id
  - type
  - eventClassifierCode
  - eventDateTime
  - eventType
  - eventCreatedDateTime
  - documentID
  - documentTypeCode
  - shipmentEventTypeCode
  x-version: 0.0.1
  x-model-tags: DCSA,TrackAndTrace,ContainerShipping,Logistics,Maritime
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/dcsa-track-and-trace/models/ShipmentEvent/schema.json
  x-license-url: https://spdx.org/licenses/Apache-2.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### ShipmentEvent NGSI-v2 key-values Example

Here is an example of a ShipmentEvent in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShipmentEvent:3f9c2a1e-7b4d-4c8e-9a51-2d6e8f0b1c34",
  "type": "ShipmentEvent",
  "eventID": "3f9c2a1e-7b4d-4c8e-9a51-2d6e8f0b1c34",
  "eventCreatedDateTime": "2026-11-03T09:12:00Z",
  "eventType": "SHIPMENT",
  "eventClassifierCode": "ACT",
  "eventDateTime": "2026-11-03T09:12:00Z",
  "shipmentEventTypeCode": "CONF",
  "documentTypeCode": "BKG",
  "documentID": "BKG2611000123",
  "references": [
    {
      "referenceType": "FF",
      "referenceValue": "FF-REF-77815"
    }
  ],
  "source": "Synthetic example (DCSA publishes no open event data). Codes are real reference values (UN/LOCODE NLRTM, DCSA/ISO code lists, ISO 6346 sample container number CSQU3054383); the vessel, voyage, booking and seal are fictitious. Structure: DCSA Track & Trace 2.2.0, Apache-2.0, DCSA."
}
```

</details>

#### ShipmentEvent NGSI-v2 normalized Example

Here is an example of a ShipmentEvent in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShipmentEvent:3f9c2a1e-7b4d-4c8e-9a51-2d6e8f0b1c34",
  "type": "ShipmentEvent",
  "eventID": {
    "type": "Text",
    "value": "3f9c2a1e-7b4d-4c8e-9a51-2d6e8f0b1c34"
  },
  "eventCreatedDateTime": {
    "type": "DateTime",
    "value": "2026-11-03T09:12:00Z"
  },
  "eventType": {
    "type": "Text",
    "value": "SHIPMENT"
  },
  "eventClassifierCode": {
    "type": "Text",
    "value": "ACT"
  },
  "eventDateTime": {
    "type": "DateTime",
    "value": "2026-11-03T09:12:00Z"
  },
  "shipmentEventTypeCode": {
    "type": "Text",
    "value": "CONF"
  },
  "documentTypeCode": {
    "type": "Text",
    "value": "BKG"
  },
  "documentID": {
    "type": "Text",
    "value": "BKG2611000123"
  },
  "references": {
    "type": "StructuredValue",
    "value": [
      {
        "referenceType": "FF",
        "referenceValue": "FF-REF-77815"
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (DCSA publishes no open event data). Codes are real reference values (UN/LOCODE NLRTM, DCSA/ISO code lists, ISO 6346 sample container number CSQU3054383); the vessel, voyage, booking and seal are fictitious. Structure: DCSA Track & Trace 2.2.0, Apache-2.0, DCSA."
  }
}
```

</details>

#### ShipmentEvent NGSI-LD key-values Example

Here is an example of a ShipmentEvent in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShipmentEvent:3f9c2a1e-7b4d-4c8e-9a51-2d6e8f0b1c34",
  "type": "ShipmentEvent",
  "eventID": "3f9c2a1e-7b4d-4c8e-9a51-2d6e8f0b1c34",
  "eventCreatedDateTime": "2026-11-03T09:12:00Z",
  "eventType": "SHIPMENT",
  "eventClassifierCode": "ACT",
  "eventDateTime": "2026-11-03T09:12:00Z",
  "shipmentEventTypeCode": "CONF",
  "documentTypeCode": "BKG",
  "documentID": "BKG2611000123",
  "references": [
    {
      "referenceType": "FF",
      "referenceValue": "FF-REF-77815"
    }
  ],
  "source": "Synthetic example (DCSA publishes no open event data). Codes are real reference values (UN/LOCODE NLRTM, DCSA/ISO code lists, ISO 6346 sample container number CSQU3054383); the vessel, voyage, booking and seal are fictitious. Structure: DCSA Track & Trace 2.2.0, Apache-2.0, DCSA.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/dcsa-track-and-trace/models/ShipmentEvent/context.jsonld"
  ]
}
```

</details>

#### ShipmentEvent NGSI-LD normalized Example

Here is an example of a ShipmentEvent in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShipmentEvent:3f9c2a1e-7b4d-4c8e-9a51-2d6e8f0b1c34",
  "type": "ShipmentEvent",
  "eventID": {
    "type": "Property",
    "value": "3f9c2a1e-7b4d-4c8e-9a51-2d6e8f0b1c34"
  },
  "eventCreatedDateTime": {
    "type": "Property",
    "value": "2026-11-03T09:12:00Z"
  },
  "eventType": {
    "type": "Property",
    "value": "SHIPMENT"
  },
  "eventClassifierCode": {
    "type": "Property",
    "value": "ACT"
  },
  "eventDateTime": {
    "type": "Property",
    "value": "2026-11-03T09:12:00Z"
  },
  "shipmentEventTypeCode": {
    "type": "Property",
    "value": "CONF"
  },
  "documentTypeCode": {
    "type": "Property",
    "value": "BKG"
  },
  "documentID": {
    "type": "Property",
    "value": "BKG2611000123"
  },
  "references": {
    "type": "Property",
    "value": [
      {
        "referenceType": "FF",
        "referenceValue": "FF-REF-77815"
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (DCSA publishes no open event data). Codes are real reference values (UN/LOCODE NLRTM, DCSA/ISO code lists, ISO 6346 sample container number CSQU3054383); the vessel, voyage, booking and seal are fictitious. Structure: DCSA Track & Trace 2.2.0, Apache-2.0, DCSA."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/dcsa-track-and-trace/models/ShipmentEvent/context.jsonld"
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

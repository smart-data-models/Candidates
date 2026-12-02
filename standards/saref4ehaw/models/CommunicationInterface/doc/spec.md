<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CommunicationInterface
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4ehaw)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ehaw/CommunicationInterface. A communication interface of a device to a communication network (ttl rdfs:comment). subClassOf s4syst:ConnectionPoint, saref:FeatureOfInterest; restricted to be a connectionPoint of some saref:Device.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CommunicationInterface'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasMACAddress[string]`: The MAC address of the communication interface. ttl-confirmed, domain CommunicationInterface, subPropertyOf saref:hasIdentifier. Model: [https://saref.etsi.org/saref4ehaw/hasMACAddress](https://saref.etsi.org/saref4ehaw/hasMACAddress)
- `hasIPv4Address[ipv4]`: The IPv4 address of the communication interface. ttl-confirmed, domain CommunicationInterface. Model: [https://saref.etsi.org/saref4ehaw/hasIPv4Address](https://saref.etsi.org/saref4ehaw/hasIPv4Address)
- `hasPortNumber[integer]`: The port number used by the communication interface. ttl-confirmed, domain CommunicationInterface. Model: [https://saref.etsi.org/saref4ehaw/hasPortNumber](https://saref.etsi.org/saref4ehaw/hasPortNumber)
- `interfaceAddress[string]`: The interface address. The interface may have many addresses like MAC address, IP address or others. Attested in ETSI TS 103 410-8 Table 5 with domain 'Interface'; not found as a declared OWL property in the currently-published saref4ehaw.ttl (dcterms:modified 2025-04-25) -- flagged as a possible ttl/TS synchronisation gap, provisional IRI constructed by namespace pattern. Overlaps in purpose with hasMACAddress/hasIPv4Address above (likely a more generic/later abstraction over the same three granular properties). Model: [https://saref.etsi.org/saref4ehaw/interfaceAddress](https://saref.etsi.org/saref4ehaw/interfaceAddress)
- `transmissionRate[number]`: The transmission rate of the interface, i.e. the number of bits transmitted per second (usually expressed in kbps or Mbps), in bps. ttl individual, undomained saref:Property; attached here to CommunicationInterface as the best-fitting class. Model: [https://saref.etsi.org/saref4ehaw/TransmissionRate](https://saref.etsi.org/saref4ehaw/TransmissionRate)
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
CommunicationInterface:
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
      - CommunicationInterface
      description: NGSI-LD Entity type. It must be equal to 'CommunicationInterface'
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
    hasMACAddress:
      type: string
      description: The MAC address of the communication interface. ttl-confirmed, domain CommunicationInterface, subPropertyOf saref:hasIdentifier.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/hasMACAddress
    hasIPv4Address:
      type: string
      format: ipv4
      description: The IPv4 address of the communication interface. ttl-confirmed, domain CommunicationInterface.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/hasIPv4Address
    hasPortNumber:
      type: integer
      description: The port number used by the communication interface. ttl-confirmed, domain CommunicationInterface.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/hasPortNumber
    interfaceAddress:
      type: string
      description: The interface address. The interface may have many addresses like MAC address, IP address or others. Attested in ETSI TS 103 410-8 Table 5 with domain 'Interface'; not found as a declared OWL property in the currently-published saref4ehaw.ttl (dcterms:modified 2025-04-25) -- flagged as a possible ttl/TS synchronisation gap, provisional IRI constructed by namespace pattern. Overlaps in purpose with hasMACAddress/hasIPv4Address above (likely a more generic/later abstraction over the same three granular properties).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/interfaceAddress
    transmissionRate:
      type: number
      description: The transmission rate of the interface, i.e. the number of bits transmitted per second (usually expressed in kbps or Mbps), in bps. ttl individual, undomained saref:Property; attached here to CommunicationInterface as the best-fitting class.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/TransmissionRate
  type: object
  description: https://saref.etsi.org/saref4ehaw/CommunicationInterface. A communication interface of a device to a communication network (ttl rdfs:comment). subClassOf s4syst:ConnectionPoint, saref:FeatureOfInterest; restricted to be a connectionPoint of some saref:Device.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4EHAW,eHealth,Communication
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/CommunicationInterface/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4ehaw
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### CommunicationInterface NGSI-v2 key-values Example

Here is an example of a CommunicationInterface in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicationInterface:example01",
  "type": "CommunicationInterface",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "hasMACAddress": "00:1A:7D:DA:71:13",
  "hasIPv4Address": "192.168.1.42",
  "hasPortNumber": 8883,
  "interfaceAddress": "00:1A:7D:DA:71:13",
  "transmissionRate": 1000000
}
```

</details>

#### CommunicationInterface NGSI-v2 normalized Example

Here is an example of a CommunicationInterface in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicationInterface:example01",
  "type": "CommunicationInterface",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4ehaw/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "SAREF4EHAW"
  },
  "hasMACAddress": {
    "type": "Text",
    "value": "00:1A:7D:DA:71:13"
  },
  "hasIPv4Address": {
    "type": "Text",
    "value": "192.168.1.42"
  },
  "hasPortNumber": {
    "type": "Number",
    "value": 8883
  },
  "interfaceAddress": {
    "type": "Text",
    "value": "00:1A:7D:DA:71:13"
  },
  "transmissionRate": {
    "type": "Number",
    "value": 1000000
  }
}
```

</details>

#### CommunicationInterface NGSI-LD key-values Example

Here is an example of a CommunicationInterface in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicationInterface:example01",
  "type": "CommunicationInterface",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "hasMACAddress": "00:1A:7D:DA:71:13",
  "hasIPv4Address": "192.168.1.42",
  "hasPortNumber": 8883,
  "interfaceAddress": "00:1A:7D:DA:71:13",
  "transmissionRate": 1000000,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/CommunicationInterface/context.jsonld"
  ]
}
```

</details>

#### CommunicationInterface NGSI-LD normalized Example

Here is an example of a CommunicationInterface in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicationInterface:example01",
  "type": "CommunicationInterface",
  "dateCreated": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4ehaw/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "SAREF4EHAW"
  },
  "hasMACAddress": {
    "type": "Property",
    "value": "00:1A:7D:DA:71:13"
  },
  "hasIPv4Address": {
    "type": "Property",
    "value": "192.168.1.42"
  },
  "hasPortNumber": {
    "type": "Property",
    "value": 8883
  },
  "interfaceAddress": {
    "type": "Property",
    "value": "00:1A:7D:DA:71:13"
  },
  "transmissionRate": {
    "type": "Property",
    "value": 1000000
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/CommunicationInterface/context.jsonld"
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

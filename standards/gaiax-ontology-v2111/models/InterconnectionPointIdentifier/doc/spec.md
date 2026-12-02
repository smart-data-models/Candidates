<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: InterconnectionPointIdentifier
======================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/InterconnectionPointIdentifier. Interconnection Point Identifier is a unique Service Access Point that identifies the location where resources can interconnect.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'InterconnectionPointIdentifier'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `ipiType[string]`: Type of the interconnection point identifier. Controlled-vocabulary value: IPIType per the source ontology (enumeration not resolved in this pass).
- `ipiProvider[string]`: The Provider of the IPI.
- `specificParameters[string]`: Type or Provider Specific Parameters, separated by colons.
- `completeIPI[string]`: Unique label identifying structure of an IPI, serialized as '{ipiType}:{ipiProvider}:{specificParameters}'.
- `datacenterAllocation[uri]`: Details regarding the specific datacenter location where service access occurs. Links to a DatacenterAllocation entity.
- `macAddress[string]`: The MAC address required for L2 connectivity setup.
- `ipAddress[ipv4]`: The IP address required for L3 connectivity setup.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `completeIPI`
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
InterconnectionPointIdentifier:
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
      - InterconnectionPointIdentifier
      description: NGSI-LD Entity type. It must be equal to 'InterconnectionPointIdentifier'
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
    ipiType:
      type: string
      description: 'Type of the interconnection point identifier. Controlled-vocabulary value: IPIType per the source ontology (enumeration not resolved in this pass).'
      x-ngsi:
        type: Property
    ipiProvider:
      type: string
      description: The Provider of the IPI.
      x-ngsi:
        type: Property
    specificParameters:
      type: string
      description: Type or Provider Specific Parameters, separated by colons.
      x-ngsi:
        type: Property
    completeIPI:
      type: string
      description: Unique label identifying structure of an IPI, serialized as '{ipiType}:{ipiProvider}:{specificParameters}'.
      x-ngsi:
        type: Property
    datacenterAllocation:
      type: string
      format: uri
      description: Details regarding the specific datacenter location where service access occurs. Links to a DatacenterAllocation entity.
      x-ngsi:
        type: Relationship
    macAddress:
      type: string
      description: The MAC address required for L2 connectivity setup.
      x-ngsi:
        type: Property
    ipAddress:
      type: string
      format: ipv4
      description: The IP address required for L3 connectivity setup.
      x-ngsi:
        type: Property
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/InterconnectionPointIdentifier. Interconnection Point Identifier is a unique Service Access Point that identifies the location where resources can interconnect.
  required:
  - id
  - type
  - completeIPI
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Connectivity
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/InterconnectionPointIdentifier/schema.json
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

#### InterconnectionPointIdentifier NGSI-v2 key-values Example

Here is an example of a InterconnectionPointIdentifier in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:InterconnectionPointIdentifier:001",
  "type": "InterconnectionPointIdentifier",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/InterconnectionPointIdentifier/",
  "dataProvider": "Gaia-X AISBL",
  "ipiType": "VLAN",
  "ipiProvider": "DE-CIX",
  "specificParameters": "vlan-2001",
  "completeIPI": "VLAN:DE-CIX:vlan-2001",
  "datacenterAllocation": "urn:ngsi-ld:DatacenterAllocation:001",
  "macAddress": "00:1B:44:11:3A:B7",
  "ipAddress": "203.0.113.10"
}
```

</details>

#### InterconnectionPointIdentifier NGSI-v2 normalized Example

Here is an example of a InterconnectionPointIdentifier in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:InterconnectionPointIdentifier:001",
  "type": "InterconnectionPointIdentifier",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/InterconnectionPointIdentifier/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "ipiType": {
    "type": "Text",
    "value": "VLAN"
  },
  "ipiProvider": {
    "type": "Text",
    "value": "DE-CIX"
  },
  "specificParameters": {
    "type": "Text",
    "value": "vlan-2001"
  },
  "completeIPI": {
    "type": "Text",
    "value": "VLAN:DE-CIX:vlan-2001"
  },
  "datacenterAllocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:DatacenterAllocation:001"
  },
  "macAddress": {
    "type": "Text",
    "value": "00:1B:44:11:3A:B7"
  },
  "ipAddress": {
    "type": "Text",
    "value": "203.0.113.10"
  }
}
```

</details>

#### InterconnectionPointIdentifier NGSI-LD key-values Example

Here is an example of a InterconnectionPointIdentifier in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:InterconnectionPointIdentifier:001",
  "type": "InterconnectionPointIdentifier",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/InterconnectionPointIdentifier/",
  "dataProvider": "Gaia-X AISBL",
  "ipiType": "VLAN",
  "ipiProvider": "DE-CIX",
  "specificParameters": "vlan-2001",
  "completeIPI": "VLAN:DE-CIX:vlan-2001",
  "datacenterAllocation": "urn:ngsi-ld:DatacenterAllocation:001",
  "macAddress": "00:1B:44:11:3A:B7",
  "ipAddress": "203.0.113.10",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/InterconnectionPointIdentifier/context.jsonld"
  ]
}
```

</details>

#### InterconnectionPointIdentifier NGSI-LD normalized Example

Here is an example of a InterconnectionPointIdentifier in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:InterconnectionPointIdentifier:001",
  "type": "InterconnectionPointIdentifier",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/InterconnectionPointIdentifier/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "ipiType": {
    "type": "Property",
    "value": "VLAN"
  },
  "ipiProvider": {
    "type": "Property",
    "value": "DE-CIX"
  },
  "specificParameters": {
    "type": "Property",
    "value": "vlan-2001"
  },
  "completeIPI": {
    "type": "Property",
    "value": "VLAN:DE-CIX:vlan-2001"
  },
  "datacenterAllocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DatacenterAllocation:001"
  },
  "macAddress": {
    "type": "Property",
    "value": "00:1B:44:11:3A:B7"
  },
  "ipAddress": {
    "type": "Property",
    "value": "203.0.113.10"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/InterconnectionPointIdentifier/context.jsonld"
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

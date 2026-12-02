<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CommunicationProtocol
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4ehaw)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ehaw/CommunicationProtocol. A communication protocol, e.g. BLE, serial, Ethernet... (ttl rdfs:comment). subClassOf saref:FeatureKind, s4syst:Connection.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CommunicationProtocol'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: Open vocabulary (not a closed enum) naming the communication protocol. The source ttl declares 3 s4ehaw:CommunicationProtocol-typed named individuals: BluetoothLowEnergy, UltraWideBand, and one written 'IEEE802\-15\-6' in the ttl using Turtle PNAME hyphen-escaping, whose real unescaped label/value is 'IEEE802-15-6' (used verbatim, unescaped, in this model's example). Model: [https://schema.org/name](https://schema.org/name)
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
CommunicationProtocol:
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
      - CommunicationProtocol
      description: NGSI-LD Entity type. It must be equal to 'CommunicationProtocol'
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
    name:
      type: string
      description: 'Open vocabulary (not a closed enum) naming the communication protocol. The source ttl declares 3 s4ehaw:CommunicationProtocol-typed named individuals: BluetoothLowEnergy, UltraWideBand, and one written ''IEEE802\-15\-6'' in the ttl using Turtle PNAME hyphen-escaping, whose real unescaped label/value is ''IEEE802-15-6'' (used verbatim, unescaped, in this model''s example).'
      x-ngsi:
        type: Property
        model: https://schema.org/name
  type: object
  description: https://saref.etsi.org/saref4ehaw/CommunicationProtocol. A communication protocol, e.g. BLE, serial, Ethernet... (ttl rdfs:comment). subClassOf saref:FeatureKind, s4syst:Connection.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4EHAW,eHealth,Communication
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/CommunicationProtocol/schema.json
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

#### CommunicationProtocol NGSI-v2 key-values Example

Here is an example of a CommunicationProtocol in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicationProtocol:example01",
  "type": "CommunicationProtocol",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "name": "IEEE802-15-6"
}
```

</details>

#### CommunicationProtocol NGSI-v2 normalized Example

Here is an example of a CommunicationProtocol in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicationProtocol:example01",
  "type": "CommunicationProtocol",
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
  "name": {
    "type": "Text",
    "value": "IEEE802-15-6"
  }
}
```

</details>

#### CommunicationProtocol NGSI-LD key-values Example

Here is an example of a CommunicationProtocol in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicationProtocol:example01",
  "type": "CommunicationProtocol",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "name": "IEEE802-15-6",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/CommunicationProtocol/context.jsonld"
  ]
}
```

</details>

#### CommunicationProtocol NGSI-LD normalized Example

Here is an example of a CommunicationProtocol in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicationProtocol:example01",
  "type": "CommunicationProtocol",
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
  "name": {
    "type": "Property",
    "value": "IEEE802-15-6"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/CommunicationProtocol/context.jsonld"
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

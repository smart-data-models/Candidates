<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: LoadControlEventData
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/LoadControlEventData. An event used to send overload warning severity level and related load control commands to a device (e.g. a household appliance or a smart meter).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'LoadControlEventData'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasTimestamp[date-time]`: The time the load control event information instance was created or received.
- `hasDevice[uri]`: A relationship between a load control event (used to send overload warning severity level and related load control commands) and the device interested by this event. Relationship to Device.
- `triggersEventActionConsume[string]`: A relationship between a load control event and the consume action triggered by this event Controlled vocabulary (EventActionConsume).
- `triggersEventActionProduce[string]`: A relationship between a load control event and the produce action triggered by this event Controlled vocabulary (EventActionProduce).
- `hasIdentifier[string]`: A unique identifier for this load control event.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasDevice`
- `hasTimestamp`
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
LoadControlEventData:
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
      - LoadControlEventData
      description: NGSI-LD Entity type. It must be equal to 'LoadControlEventData'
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
    hasTimestamp:
      type: string
      format: date-time
      description: The time the load control event information instance was created or received.
      x-ngsi:
        type: Property
    hasDevice:
      type: string
      format: uri
      description: A relationship between a load control event (used to send overload warning severity level and related load control commands) and the device interested by this event. Relationship to Device.
      x-ngsi:
        type: Relationship
    triggersEventActionConsume:
      type: string
      enum:
      - Emergency
      - Increase
      - Normal
      - Pause
      - Reduce
      - Resume
      description: A relationship between a load control event and the consume action triggered by this event Controlled vocabulary (EventActionConsume).
      x-ngsi:
        type: Property
    triggersEventActionProduce:
      type: string
      enum:
      - Emergency
      - Increase
      - Normal
      - Pause
      - Reduce
      - Resume
      description: A relationship between a load control event and the produce action triggered by this event Controlled vocabulary (EventActionProduce).
      x-ngsi:
        type: Property
    hasIdentifier:
      type: string
      description: A unique identifier for this load control event.
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4ener/LoadControlEventData. An event used to send overload warning severity level and related load control commands to a device (e.g. a household appliance or a smart meter).
  required:
  - id
  - type
  - hasTimestamp
  - hasDevice
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,LoadControl
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/LoadControlEventData/schema.json
  x-license-url: https://spdx.org/licenses/BSD-3-Clause.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### LoadControlEventData NGSI-v2 key-values Example

Here is an example of a LoadControlEventData in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LoadControlEventData:001",
  "type": "LoadControlEventData",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasTimestamp": "2026-10-14T10:00:00Z",
  "hasDevice": "urn:ngsi-ld:Device:001",
  "triggersEventActionConsume": "Reduce",
  "triggersEventActionProduce": "Reduce",
  "hasIdentifier": "hasIdentifier-001"
}
```

</details>

#### LoadControlEventData NGSI-v2 normalized Example

Here is an example of a LoadControlEventData in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LoadControlEventData:001",
  "type": "LoadControlEventData",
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
    "value": "https://saref.etsi.org/saref4ener/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "ETSI"
  },
  "hasTimestamp": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasDevice": {
    "type": "URL",
    "value": "urn:ngsi-ld:Device:001"
  },
  "triggersEventActionConsume": {
    "type": "Text",
    "value": "Reduce"
  },
  "triggersEventActionProduce": {
    "type": "Text",
    "value": "Reduce"
  },
  "hasIdentifier": {
    "type": "Text",
    "value": "hasIdentifier-001"
  }
}
```

</details>

#### LoadControlEventData NGSI-LD key-values Example

Here is an example of a LoadControlEventData in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LoadControlEventData:001",
  "type": "LoadControlEventData",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasTimestamp": "2026-10-14T10:00:00Z",
  "hasDevice": "urn:ngsi-ld:Device:001",
  "triggersEventActionConsume": "Reduce",
  "triggersEventActionProduce": "Reduce",
  "hasIdentifier": "hasIdentifier-001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/LoadControlEventData/context.jsonld"
  ]
}
```

</details>

#### LoadControlEventData NGSI-LD normalized Example

Here is an example of a LoadControlEventData in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LoadControlEventData:001",
  "type": "LoadControlEventData",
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
    "object": "https://saref.etsi.org/saref4ener/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "ETSI"
  },
  "hasTimestamp": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasDevice": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Device:001"
  },
  "triggersEventActionConsume": {
    "type": "Property",
    "value": "Reduce"
  },
  "triggersEventActionProduce": {
    "type": "Property",
    "value": "Reduce"
  },
  "hasIdentifier": {
    "type": "Property",
    "value": "hasIdentifier-001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/LoadControlEventData/context.jsonld"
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

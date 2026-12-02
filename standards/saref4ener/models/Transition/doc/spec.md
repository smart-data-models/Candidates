<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Transition
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/Transition. Possible transitions to switch from one Operation Mode to another or to set new parameters. Subclass of Thing (http://www.w3.org/2002/07/owl#Thing, not itself translated in this candidate).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Transition'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `fromOperationMode[uri]`: ID of the OperationMode (exact type differs per ControlType) that should be switched from. Relationship to OperationMode.
- `isBlockedBy[uri]`: The Timers that block this Transition from initiating while at least one of these Timers is not yet finished Relationship to Timer.
- `startsTimer[uri]`: List of IDs of Timers that will be (re)started when this transition is initiated Relationship to Timer.
- `toOperationMode[uri]`: ID of the OperationMode (exact type differs per ControlType) that will be switched to. Relationship to OperationMode.
- `hasTransitionCosts[number]`: Absolute costs for going through this Transition in the currency as described in the ResourceManagerDetails.
- `hasTransitionDuration[string]`: Indicates the time between the initiation of this Transition, and the time at which the device behaves according to the Operation Mode which is defined in the appropriate data element. When no value is provided it is assumed the transition duration is negligible. ISO 8601 duration (e.g. 'PT30M').
- `abnormalConditionOnly[boolean]`: Indicates if this element can only be used during an abnormal condition.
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
Transition:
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
      - Transition
      description: NGSI-LD Entity type. It must be equal to 'Transition'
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
    fromOperationMode:
      type: string
      format: uri
      description: ID of the OperationMode (exact type differs per ControlType) that should be switched from. Relationship to OperationMode.
      x-ngsi:
        type: Relationship
    isBlockedBy:
      type: string
      format: uri
      description: The Timers that block this Transition from initiating while at least one of these Timers is not yet finished Relationship to Timer.
      x-ngsi:
        type: Relationship
    startsTimer:
      type: string
      format: uri
      description: List of IDs of Timers that will be (re)started when this transition is initiated Relationship to Timer.
      x-ngsi:
        type: Relationship
    toOperationMode:
      type: string
      format: uri
      description: ID of the OperationMode (exact type differs per ControlType) that will be switched to. Relationship to OperationMode.
      x-ngsi:
        type: Relationship
    hasTransitionCosts:
      type: number
      description: Absolute costs for going through this Transition in the currency as described in the ResourceManagerDetails.
      x-ngsi:
        type: Property
    hasTransitionDuration:
      type: string
      description: Indicates the time between the initiation of this Transition, and the time at which the device behaves according to the Operation Mode which is defined in the appropriate data element. When no value is provided it is assumed the transition duration is negligible. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    abnormalConditionOnly:
      type: boolean
      description: Indicates if this element can only be used during an abnormal condition.
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4ener/Transition. Possible transitions to switch from one Operation Mode to another or to set new parameters. Subclass of Thing (http://www.w3.org/2002/07/owl#Thing, not itself translated in this candidate).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,OperationModeFillRate
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/Transition/schema.json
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

#### Transition NGSI-v2 key-values Example

Here is an example of a Transition in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Transition:001",
  "type": "Transition",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "fromOperationMode": "urn:ngsi-ld:OperationMode:001",
  "isBlockedBy": "urn:ngsi-ld:Timer:001",
  "startsTimer": "urn:ngsi-ld:Timer:001",
  "toOperationMode": "urn:ngsi-ld:OperationMode:001",
  "hasTransitionCosts": 1.5,
  "hasTransitionDuration": "PT30M",
  "abnormalConditionOnly": true
}
```

</details>

#### Transition NGSI-v2 normalized Example

Here is an example of a Transition in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Transition:001",
  "type": "Transition",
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
  "fromOperationMode": {
    "type": "URL",
    "value": "urn:ngsi-ld:OperationMode:001"
  },
  "isBlockedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:Timer:001"
  },
  "startsTimer": {
    "type": "URL",
    "value": "urn:ngsi-ld:Timer:001"
  },
  "toOperationMode": {
    "type": "URL",
    "value": "urn:ngsi-ld:OperationMode:001"
  },
  "hasTransitionCosts": {
    "type": "Number",
    "value": 1.5
  },
  "hasTransitionDuration": {
    "type": "Text",
    "value": "PT30M"
  },
  "abnormalConditionOnly": {
    "type": "Boolean",
    "value": true
  }
}
```

</details>

#### Transition NGSI-LD key-values Example

Here is an example of a Transition in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Transition:001",
  "type": "Transition",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "fromOperationMode": "urn:ngsi-ld:OperationMode:001",
  "isBlockedBy": "urn:ngsi-ld:Timer:001",
  "startsTimer": "urn:ngsi-ld:Timer:001",
  "toOperationMode": "urn:ngsi-ld:OperationMode:001",
  "hasTransitionCosts": 1.5,
  "hasTransitionDuration": "PT30M",
  "abnormalConditionOnly": true,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/Transition/context.jsonld"
  ]
}
```

</details>

#### Transition NGSI-LD normalized Example

Here is an example of a Transition in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Transition:001",
  "type": "Transition",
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
  "fromOperationMode": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OperationMode:001"
  },
  "isBlockedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Timer:001"
  },
  "startsTimer": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Timer:001"
  },
  "toOperationMode": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OperationMode:001"
  },
  "hasTransitionCosts": {
    "type": "Property",
    "value": 1.5
  },
  "hasTransitionDuration": {
    "type": "Property",
    "value": "PT30M"
  },
  "abnormalConditionOnly": {
    "type": "Property",
    "value": true
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/Transition/context.jsonld"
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

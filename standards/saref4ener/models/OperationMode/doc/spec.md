<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: OperationMode
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/OperationMode. A resource manager can declare multiple operation modes for a device. An operation mode is a mode/state that a device can find itself in, that is associated with a specific power value. Subclass of State (https://saref.etsi.org/core/State, not itself translated in this candidate).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'OperationMode'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasActiveOperationMode[uri]`: A reference to the OperationMode that is presently active Relationship to OperationMode.
- `hasCost[uri]`: Additional costs per second (e.g. wear, services) associated with this operation mode in the currency defined by the ResourceManagerDetails , excluding the commodity cost. The range is expressing uncertainty and is not linked to the operation_mode_factor. Relationship to DataPoint.
- `hasOperationModeElement[uri]`: List of OperationModeElements, which describe the properties of this FRBC.OperationMode depending on the fill_level. The fill_level_ranges of the items in the Array must be contiguous. Relationship to OperationModeElement.
- `hasPowerRange[uri]`: The power produced or consumed by this operation mode. The start of each PowerRange is associated with an operation_mode_factor of 0, the end is associated with an operation_mode_factor of 1. In the array there must be at least one PowerRange, and at most one PowerRange per Commodity. Relationship to PowerRange.
- `hasPreviousOperationMode[uri]`: The previous operation mode this device was in Relationship to OperationMode.
- `hasSupplyRange[uri]`: The SupplyRange this OperationMode of a Demand Driven Profile can deliver for the CEM to match the DemandRate. The start of the NumberRange is associated with an operation_mode_factor of 0, the end is associated with an operation_mode_factor of 1. Relationship to NumberRange.
- `hasTransitionTimestamp[date-time]`: Time at which the transition from the previous Operation Mode was initiated. This value shall always be provided, unless the active OperationMode is the first OperationMode the Resource Manager is aware of.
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
OperationMode:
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
      - OperationMode
      description: NGSI-LD Entity type. It must be equal to 'OperationMode'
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
    hasActiveOperationMode:
      type: string
      format: uri
      description: A reference to the OperationMode that is presently active Relationship to OperationMode.
      x-ngsi:
        type: Relationship
    hasCost:
      type: string
      format: uri
      description: Additional costs per second (e.g. wear, services) associated with this operation mode in the currency defined by the ResourceManagerDetails , excluding the commodity cost. The range is expressing uncertainty and is not linked to the operation_mode_factor. Relationship to DataPoint.
      x-ngsi:
        type: Relationship
    hasOperationModeElement:
      type: string
      format: uri
      description: List of OperationModeElements, which describe the properties of this FRBC.OperationMode depending on the fill_level. The fill_level_ranges of the items in the Array must be contiguous. Relationship to OperationModeElement.
      x-ngsi:
        type: Relationship
    hasPowerRange:
      type: string
      format: uri
      description: The power produced or consumed by this operation mode. The start of each PowerRange is associated with an operation_mode_factor of 0, the end is associated with an operation_mode_factor of 1. In the array there must be at least one PowerRange, and at most one PowerRange per Commodity. Relationship to PowerRange.
      x-ngsi:
        type: Relationship
    hasPreviousOperationMode:
      type: string
      format: uri
      description: The previous operation mode this device was in Relationship to OperationMode.
      x-ngsi:
        type: Relationship
    hasSupplyRange:
      type: string
      format: uri
      description: The SupplyRange this OperationMode of a Demand Driven Profile can deliver for the CEM to match the DemandRate. The start of the NumberRange is associated with an operation_mode_factor of 0, the end is associated with an operation_mode_factor of 1. Relationship to NumberRange.
      x-ngsi:
        type: Relationship
    hasTransitionTimestamp:
      type: string
      format: date-time
      description: Time at which the transition from the previous Operation Mode was initiated. This value shall always be provided, unless the active OperationMode is the first OperationMode the Resource Manager is aware of.
      x-ngsi:
        type: Property
    abnormalConditionOnly:
      type: boolean
      description: Indicates if this element can only be used during an abnormal condition.
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4ener/OperationMode. A resource manager can declare multiple operation modes for a device. An operation mode is a mode/state that a device can find itself in, that is associated with a specific power value. Subclass of State (https://saref.etsi.org/core/State, not itself translated in this candidate).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,OperationModeFillRate
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/OperationMode/schema.json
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

#### OperationMode NGSI-v2 key-values Example

Here is an example of a OperationMode in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OperationMode:001",
  "type": "OperationMode",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasActiveOperationMode": "urn:ngsi-ld:OperationMode:001",
  "hasCost": "urn:ngsi-ld:DataPoint:001",
  "hasOperationModeElement": "urn:ngsi-ld:OperationModeElement:001",
  "hasPowerRange": "urn:ngsi-ld:PowerRange:001",
  "hasPreviousOperationMode": "urn:ngsi-ld:OperationMode:001",
  "hasSupplyRange": "urn:ngsi-ld:NumberRange:001",
  "hasTransitionTimestamp": "2026-10-14T10:00:00Z",
  "abnormalConditionOnly": true
}
```

</details>

#### OperationMode NGSI-v2 normalized Example

Here is an example of a OperationMode in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OperationMode:001",
  "type": "OperationMode",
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
  "hasActiveOperationMode": {
    "type": "URL",
    "value": "urn:ngsi-ld:OperationMode:001"
  },
  "hasCost": {
    "type": "URL",
    "value": "urn:ngsi-ld:DataPoint:001"
  },
  "hasOperationModeElement": {
    "type": "URL",
    "value": "urn:ngsi-ld:OperationModeElement:001"
  },
  "hasPowerRange": {
    "type": "URL",
    "value": "urn:ngsi-ld:PowerRange:001"
  },
  "hasPreviousOperationMode": {
    "type": "URL",
    "value": "urn:ngsi-ld:OperationMode:001"
  },
  "hasSupplyRange": {
    "type": "URL",
    "value": "urn:ngsi-ld:NumberRange:001"
  },
  "hasTransitionTimestamp": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "abnormalConditionOnly": {
    "type": "Boolean",
    "value": true
  }
}
```

</details>

#### OperationMode NGSI-LD key-values Example

Here is an example of a OperationMode in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OperationMode:001",
  "type": "OperationMode",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasActiveOperationMode": "urn:ngsi-ld:OperationMode:001",
  "hasCost": "urn:ngsi-ld:DataPoint:001",
  "hasOperationModeElement": "urn:ngsi-ld:OperationModeElement:001",
  "hasPowerRange": "urn:ngsi-ld:PowerRange:001",
  "hasPreviousOperationMode": "urn:ngsi-ld:OperationMode:001",
  "hasSupplyRange": "urn:ngsi-ld:NumberRange:001",
  "hasTransitionTimestamp": "2026-10-14T10:00:00Z",
  "abnormalConditionOnly": true,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/OperationMode/context.jsonld"
  ]
}
```

</details>

#### OperationMode NGSI-LD normalized Example

Here is an example of a OperationMode in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OperationMode:001",
  "type": "OperationMode",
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
  "hasActiveOperationMode": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OperationMode:001"
  },
  "hasCost": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DataPoint:001"
  },
  "hasOperationModeElement": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OperationModeElement:001"
  },
  "hasPowerRange": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PowerRange:001"
  },
  "hasPreviousOperationMode": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OperationMode:001"
  },
  "hasSupplyRange": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NumberRange:001"
  },
  "hasTransitionTimestamp": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "abnormalConditionOnly": {
    "type": "Property",
    "value": true
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/OperationMode/context.jsonld"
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

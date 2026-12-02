<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: OperationModeElement
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/OperationModeElement. Operation Mode Elements of a Fill Rate Based Control Subclass of Thing (http://www.w3.org/2002/07/owl#Thing, not itself translated in this candidate).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'OperationModeElement'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `fillRate[uri]`: Indicates the change in fill_level per second. The lower_boundary of the NumberRange is associated with an operation_mode_factor of 0, the upper_boundary is associated with an operation_mode_factor of 1. Relationship to NumberRange.
- `hasFillLevelRange[uri]`: The range of the fill level for which this FRBC.OperationModeElement applies. If this concept is applied on a Storage it indicated the range in which a storage should remain. Relationship to NumberRange.
- `hasPowerRange[uri]`: The power produced or consumed by this operation mode. The start of each PowerRange is associated with an operation_mode_factor of 0, the end is associated with an operation_mode_factor of 1. In the array there must be at least one PowerRange, and at most one PowerRange per Commodity. Relationship to PowerRange.
- `hasRunningCosts[uri]`: Additional costs per second (e.g. wear, services) associated with this operation mode in the currency defined by the ResourceManagerDetails , excluding the commodity cost. The range is expressing uncertainty and is not linked to the operation_mode_factor. Relationship to NumberRange.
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
OperationModeElement:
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
      - OperationModeElement
      description: NGSI-LD Entity type. It must be equal to 'OperationModeElement'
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
    fillRate:
      type: string
      format: uri
      description: Indicates the change in fill_level per second. The lower_boundary of the NumberRange is associated with an operation_mode_factor of 0, the upper_boundary is associated with an operation_mode_factor of 1. Relationship to NumberRange.
      x-ngsi:
        type: Relationship
    hasFillLevelRange:
      type: string
      format: uri
      description: The range of the fill level for which this FRBC.OperationModeElement applies. If this concept is applied on a Storage it indicated the range in which a storage should remain. Relationship to NumberRange.
      x-ngsi:
        type: Relationship
    hasPowerRange:
      type: string
      format: uri
      description: The power produced or consumed by this operation mode. The start of each PowerRange is associated with an operation_mode_factor of 0, the end is associated with an operation_mode_factor of 1. In the array there must be at least one PowerRange, and at most one PowerRange per Commodity. Relationship to PowerRange.
      x-ngsi:
        type: Relationship
    hasRunningCosts:
      type: string
      format: uri
      description: Additional costs per second (e.g. wear, services) associated with this operation mode in the currency defined by the ResourceManagerDetails , excluding the commodity cost. The range is expressing uncertainty and is not linked to the operation_mode_factor. Relationship to NumberRange.
      x-ngsi:
        type: Relationship
  type: object
  description: https://saref.etsi.org/saref4ener/OperationModeElement. Operation Mode Elements of a Fill Rate Based Control Subclass of Thing (http://www.w3.org/2002/07/owl#Thing, not itself translated in this candidate).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,OperationModeFillRate
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/OperationModeElement/schema.json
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

#### OperationModeElement NGSI-v2 key-values Example

Here is an example of a OperationModeElement in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OperationModeElement:001",
  "type": "OperationModeElement",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "fillRate": "urn:ngsi-ld:NumberRange:001",
  "hasFillLevelRange": "urn:ngsi-ld:NumberRange:001",
  "hasPowerRange": "urn:ngsi-ld:PowerRange:001",
  "hasRunningCosts": "urn:ngsi-ld:NumberRange:001"
}
```

</details>

#### OperationModeElement NGSI-v2 normalized Example

Here is an example of a OperationModeElement in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OperationModeElement:001",
  "type": "OperationModeElement",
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
  "fillRate": {
    "type": "URL",
    "value": "urn:ngsi-ld:NumberRange:001"
  },
  "hasFillLevelRange": {
    "type": "URL",
    "value": "urn:ngsi-ld:NumberRange:001"
  },
  "hasPowerRange": {
    "type": "URL",
    "value": "urn:ngsi-ld:PowerRange:001"
  },
  "hasRunningCosts": {
    "type": "URL",
    "value": "urn:ngsi-ld:NumberRange:001"
  }
}
```

</details>

#### OperationModeElement NGSI-LD key-values Example

Here is an example of a OperationModeElement in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OperationModeElement:001",
  "type": "OperationModeElement",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "fillRate": "urn:ngsi-ld:NumberRange:001",
  "hasFillLevelRange": "urn:ngsi-ld:NumberRange:001",
  "hasPowerRange": "urn:ngsi-ld:PowerRange:001",
  "hasRunningCosts": "urn:ngsi-ld:NumberRange:001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/OperationModeElement/context.jsonld"
  ]
}
```

</details>

#### OperationModeElement NGSI-LD normalized Example

Here is an example of a OperationModeElement in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OperationModeElement:001",
  "type": "OperationModeElement",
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
  "fillRate": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NumberRange:001"
  },
  "hasFillLevelRange": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NumberRange:001"
  },
  "hasPowerRange": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PowerRange:001"
  },
  "hasRunningCosts": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NumberRange:001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/OperationModeElement/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: FlexibilityInstruction
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/FlexibilityInstruction. The various types of instructions Flexibility Sources can send and/or receive.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'FlexibilityInstruction'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasCost[uri]`: Additional costs per second (e.g. wear, services) associated with this operation mode in the currency defined by the ResourceManagerDetails , excluding the commodity cost. The range is expressing uncertainty and is not linked to the operation_mode_factor. Relationship to DataPoint.
- `relatesToOffer[uri]`: The relationship between the s4ener:FlexibilityInstruction and the flexibility offer. Relationship to FlexOffer.
- `abnormalCondition[boolean]`: Indicates if this is an instruction during an abnormal condition
- `hasExecutionTime[date-time]`: Start time of the instruction
- `hasInstructionStatus[string]`: Present status of this instruction. Controlled vocabulary (InstructionStatus).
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
FlexibilityInstruction:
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
      - FlexibilityInstruction
      description: NGSI-LD Entity type. It must be equal to 'FlexibilityInstruction'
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
    hasCost:
      type: string
      format: uri
      description: Additional costs per second (e.g. wear, services) associated with this operation mode in the currency defined by the ResourceManagerDetails , excluding the commodity cost. The range is expressing uncertainty and is not linked to the operation_mode_factor. Relationship to DataPoint.
      x-ngsi:
        type: Relationship
    relatesToOffer:
      type: string
      format: uri
      description: The relationship between the s4ener:FlexibilityInstruction and the flexibility offer. Relationship to FlexOffer.
      x-ngsi:
        type: Relationship
    abnormalCondition:
      type: boolean
      description: Indicates if this is an instruction during an abnormal condition
      x-ngsi:
        type: Property
    hasExecutionTime:
      type: string
      format: date-time
      description: Start time of the instruction
      x-ngsi:
        type: Property
    hasInstructionStatus:
      type: string
      enum:
      - Aborted
      - Accepted
      - New
      - Rejected
      - Revoked
      - Started
      - Succeeded
      description: Present status of this instruction. Controlled vocabulary (InstructionStatus).
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4ener/FlexibilityInstruction. The various types of instructions Flexibility Sources can send and/or receive.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,FlexibilityInstructions
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/FlexibilityInstruction/schema.json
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

#### FlexibilityInstruction NGSI-v2 key-values Example

Here is an example of a FlexibilityInstruction in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:FlexibilityInstruction:001",
  "type": "FlexibilityInstruction",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasCost": "urn:ngsi-ld:DataPoint:001",
  "relatesToOffer": "urn:ngsi-ld:FlexOffer:001",
  "abnormalCondition": true,
  "hasExecutionTime": "2026-10-14T10:00:00Z",
  "hasInstructionStatus": "Accepted"
}
```

</details>

#### FlexibilityInstruction NGSI-v2 normalized Example

Here is an example of a FlexibilityInstruction in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:FlexibilityInstruction:001",
  "type": "FlexibilityInstruction",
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
  "hasCost": {
    "type": "URL",
    "value": "urn:ngsi-ld:DataPoint:001"
  },
  "relatesToOffer": {
    "type": "URL",
    "value": "urn:ngsi-ld:FlexOffer:001"
  },
  "abnormalCondition": {
    "type": "Boolean",
    "value": true
  },
  "hasExecutionTime": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasInstructionStatus": {
    "type": "Text",
    "value": "Accepted"
  }
}
```

</details>

#### FlexibilityInstruction NGSI-LD key-values Example

Here is an example of a FlexibilityInstruction in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:FlexibilityInstruction:001",
  "type": "FlexibilityInstruction",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasCost": "urn:ngsi-ld:DataPoint:001",
  "relatesToOffer": "urn:ngsi-ld:FlexOffer:001",
  "abnormalCondition": true,
  "hasExecutionTime": "2026-10-14T10:00:00Z",
  "hasInstructionStatus": "Accepted",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/FlexibilityInstruction/context.jsonld"
  ]
}
```

</details>

#### FlexibilityInstruction NGSI-LD normalized Example

Here is an example of a FlexibilityInstruction in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:FlexibilityInstruction:001",
  "type": "FlexibilityInstruction",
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
  "hasCost": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DataPoint:001"
  },
  "relatesToOffer": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:FlexOffer:001"
  },
  "abnormalCondition": {
    "type": "Property",
    "value": true
  },
  "hasExecutionTime": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasInstructionStatus": {
    "type": "Property",
    "value": "Accepted"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/FlexibilityInstruction/context.jsonld"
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

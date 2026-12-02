<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: LinearElementSection
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Linear Element Section (era:LinearElementSection's own definition, verbatim, in the source ontology): Represents a section of a linear element. Inherits attributes from era:LinearElement/era:NetElement/era:Feature (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'LinearElementSection'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `appliesInBothDirections[boolean]`: Specifies if the section applies in both directions (optional).
- `endOffsetFromOrigin[number]`: End offset of the section from the origin.
- `onElement[uri]`: Specifies the linear element a section belongs to.
- `startOffsetFromOrigin[number]`: Start offset of the section from the origin.
- `lengthOfNetLinearElement[number]`: Length of a topological linear element.
- `lengthOfNonStoppingArea[number]`: Length of a Non-stopping area. (RINF register parameter index: 1.1.1.3.14.5)
- `validity[uri]`: Relates a feature with a temporal feature to indicate a validity period. Target type (TemporalFeature) is not published as its own SDM model in this RINF pass.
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
LinearElementSection:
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
      - LinearElementSection
      description: NGSI-LD Entity type. It must be equal to 'LinearElementSection'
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
    appliesInBothDirections:
      type: boolean
      description: Specifies if the section applies in both directions (optional).
      x-ngsi:
        type: Property
    endOffsetFromOrigin:
      type: number
      description: End offset of the section from the origin.
      x-ngsi:
        type: Property
    onElement:
      type: string
      format: uri
      description: Specifies the linear element a section belongs to.
      x-ngsi:
        type: Relationship
    startOffsetFromOrigin:
      type: number
      description: Start offset of the section from the origin.
      x-ngsi:
        type: Property
    lengthOfNetLinearElement:
      type: number
      description: Length of a topological linear element.
      x-ngsi:
        type: Property
    lengthOfNonStoppingArea:
      type: number
      description: 'Length of a Non-stopping area. (RINF register parameter index: 1.1.1.3.14.5)'
      x-ngsi:
        type: Property
    validity:
      type: string
      format: uri
      description: Relates a feature with a temporal feature to indicate a validity period. Target type (TemporalFeature) is not published as its own SDM model in this RINF pass.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Linear Element Section (era:LinearElementSection''s own definition, verbatim, in the source ontology): Represents a section of a linear element. Inherits attributes from era:LinearElement/era:NetElement/era:Feature (inlined here rather than via schema $ref, per this repo''s convention).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/LinearElementSection/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### LinearElementSection NGSI-v2 key-values Example

Here is an example of a LinearElementSection in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LinearElementSection:les1",
  "type": "LinearElementSection",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "appliesInBothDirections": true,
  "endOffsetFromOrigin": 10.0,
  "onElement": "urn:ngsi-ld:LinearElement:le1",
  "startOffsetFromOrigin": 10.0,
  "lengthOfNetLinearElement": 400.0,
  "lengthOfNonStoppingArea": 400.0,
  "validity": "urn:ngsi-ld:TemporalFeature:tf1"
}
```

</details>

#### LinearElementSection NGSI-v2 normalized Example

Here is an example of a LinearElementSection in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LinearElementSection:les1",
  "type": "LinearElementSection",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "European Union Agency for Railways (ERA)"
  },
  "appliesInBothDirections": {
    "type": "Boolean",
    "value": true
  },
  "endOffsetFromOrigin": {
    "type": "Number",
    "value": 10.0
  },
  "onElement": {
    "type": "URL",
    "value": "urn:ngsi-ld:LinearElement:le1"
  },
  "startOffsetFromOrigin": {
    "type": "Number",
    "value": 10.0
  },
  "lengthOfNetLinearElement": {
    "type": "Number",
    "value": 400.0
  },
  "lengthOfNonStoppingArea": {
    "type": "Number",
    "value": 400.0
  },
  "validity": {
    "type": "URL",
    "value": "urn:ngsi-ld:TemporalFeature:tf1"
  }
}
```

</details>

#### LinearElementSection NGSI-LD key-values Example

Here is an example of a LinearElementSection in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LinearElementSection:les1",
  "type": "LinearElementSection",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "appliesInBothDirections": true,
  "endOffsetFromOrigin": 10.0,
  "onElement": "urn:ngsi-ld:LinearElement:le1",
  "startOffsetFromOrigin": 10.0,
  "lengthOfNetLinearElement": 400.0,
  "lengthOfNonStoppingArea": 400.0,
  "validity": "urn:ngsi-ld:TemporalFeature:tf1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/LinearElementSection/context.jsonld"
  ]
}
```

</details>

#### LinearElementSection NGSI-LD normalized Example

Here is an example of a LinearElementSection in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LinearElementSection:les1",
  "type": "LinearElementSection",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "European Union Agency for Railways (ERA)"
  },
  "appliesInBothDirections": {
    "type": "Property",
    "value": true
  },
  "endOffsetFromOrigin": {
    "type": "Property",
    "value": 10.0
  },
  "onElement": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LinearElement:le1"
  },
  "startOffsetFromOrigin": {
    "type": "Property",
    "value": 10.0
  },
  "lengthOfNetLinearElement": {
    "type": "Property",
    "value": 400.0
  },
  "lengthOfNonStoppingArea": {
    "type": "Property",
    "value": 400.0
  },
  "validity": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TemporalFeature:tf1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/LinearElementSection/context.jsonld"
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

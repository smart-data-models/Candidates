<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: LinearPositioningSystem
===============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Linear Positioning System (era:LinearPositioningSystem's own definition, verbatim, in the source ontology): Represents a linear positioning system used for referencing positions on the network. It can also represent a sequence of one or more sections of line, used for regular railway operations.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'LinearPositioningSystem'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `lineId[string]`: Unique line identification or unique line number within Member State. (RINF register parameter index: 1.1.0.0.0.2)
- `lrsMethod[uri]`: The preferred line referencing system. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Line reference systems' SKOS concept scheme (http://data.europa.eu/949/concepts/lines/ReferenceSystems), 6 concepts, enumerated below from era-skos.
- `netReference[uri]`: The reference that a physical infrastructure element has it on the topology. It may be used to define the positioning or a representation as a point, line or area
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
LinearPositioningSystem:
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
      - LinearPositioningSystem
      description: NGSI-LD Entity type. It must be equal to 'LinearPositioningSystem'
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
    lineId:
      type: string
      description: 'Unique line identification or unique line number within Member State. (RINF register parameter index: 1.1.0.0.0.2)'
      x-ngsi:
        type: Property
    lrsMethod:
      type: string
      format: uri
      description: 'The preferred line referencing system. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Line reference systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/lines/ReferenceSystems), 6 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/lines/00
      - http://data.europa.eu/949/concepts/lines/01
      - http://data.europa.eu/949/concepts/lines/02
      - http://data.europa.eu/949/concepts/lines/03
      - http://data.europa.eu/949/concepts/lines/04
      - http://data.europa.eu/949/concepts/lines/05
    netReference:
      type: string
      format: uri
      description: The reference that a physical infrastructure element has it on the topology. It may be used to define the positioning or a representation as a point, line or area
      x-ngsi:
        type: Relationship
  type: object
  description: |-
    Linear Positioning System (era:LinearPositioningSystem's own definition, verbatim, in the source ontology): Represents a linear positioning system used for referencing positions on the network.
    It can also represent a sequence of one or more sections of line, used for regular railway operations.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/LinearPositioningSystem/schema.json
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

#### LinearPositioningSystem NGSI-v2 key-values Example

Here is an example of a LinearPositioningSystem in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LinearPositioningSystem:lrs1",
  "type": "LinearPositioningSystem",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "lineId": "D42",
  "lrsMethod": "http://data.europa.eu/949/concepts/lines/00",
  "netReference": "urn:ngsi-ld:NetBasicReference:npr1"
}
```

</details>

#### LinearPositioningSystem NGSI-v2 normalized Example

Here is an example of a LinearPositioningSystem in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LinearPositioningSystem:lrs1",
  "type": "LinearPositioningSystem",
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
  "lineId": {
    "type": "Text",
    "value": "D42"
  },
  "lrsMethod": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/lines/00"
  },
  "netReference": {
    "type": "URL",
    "value": "urn:ngsi-ld:NetBasicReference:npr1"
  }
}
```

</details>

#### LinearPositioningSystem NGSI-LD key-values Example

Here is an example of a LinearPositioningSystem in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LinearPositioningSystem:lrs1",
  "type": "LinearPositioningSystem",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "lineId": "D42",
  "lrsMethod": "http://data.europa.eu/949/concepts/lines/00",
  "netReference": "urn:ngsi-ld:NetBasicReference:npr1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/LinearPositioningSystem/context.jsonld"
  ]
}
```

</details>

#### LinearPositioningSystem NGSI-LD normalized Example

Here is an example of a LinearPositioningSystem in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LinearPositioningSystem:lrs1",
  "type": "LinearPositioningSystem",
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
  "lineId": {
    "type": "Property",
    "value": "D42"
  },
  "lrsMethod": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/lines/00"
  },
  "netReference": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NetBasicReference:npr1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/LinearPositioningSystem/context.jsonld"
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

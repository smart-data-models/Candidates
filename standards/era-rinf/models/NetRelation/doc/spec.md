<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: NetRelation
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Net Relation (era:NetRelation's own definition, verbatim, in the source ontology): Defines a relation between two elements. Inherits attributes from era:Feature (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'NetRelation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `elementA[uri]`: References the first topological element in an oriented relation. For example, it may indicate the object that corresponds to a section of line, an operational point or a track inside an operational point connected at start. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1)
- `elementB[uri]`: References the second topological linear element in an oriented relation. For example, it may indicate the object that corresponds to a section of line, an operational point or a track inside an operational point connected at end. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1)
- `isOnOriginOfElementA[boolean]`: Determines if the position of the topological element A in a relation is the origin of element A. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1)
- `isOnOriginOfElementB[boolean]`: Determines if the position of the topological element B in a relation is the origin of element B. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1)
- `navigability[uri]`: Indicates the navigation possibilities between two related topological linear elements. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Navigabilities' SKOS concept scheme (http://data.europa.eu/949/concepts/navigabilities/Navigabilities), 4 concepts, enumerated below from era-skos.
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
NetRelation:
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
      - NetRelation
      description: NGSI-LD Entity type. It must be equal to 'NetRelation'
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
    elementA:
      type: string
      format: uri
      description: |-
        References the first topological element in an oriented relation.
        For example, it may indicate the object that corresponds to a section of line, an operational point or a track inside an operational point connected at start. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1)
      x-ngsi:
        type: Relationship
    elementB:
      type: string
      format: uri
      description: |-
        References the second topological linear element in an oriented relation.
        For example, it may indicate the object that corresponds to a section of line, an operational point or a track inside an operational point connected at end. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1)
      x-ngsi:
        type: Relationship
    isOnOriginOfElementA:
      type: boolean
      description: 'Determines if the position of the topological element A in a relation is the origin of element A. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1)'
      x-ngsi:
        type: Property
    isOnOriginOfElementB:
      type: boolean
      description: 'Determines if the position of the topological element B in a relation is the origin of element B. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1)'
      x-ngsi:
        type: Property
    navigability:
      type: string
      format: uri
      description: 'Indicates the navigation possibilities between two related topological linear elements. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Navigabilities'' SKOS concept scheme (http://data.europa.eu/949/concepts/navigabilities/Navigabilities), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/navigabilities/AB
      - http://data.europa.eu/949/concepts/navigabilities/BA
      - http://data.europa.eu/949/concepts/navigabilities/Both
      - http://data.europa.eu/949/concepts/navigabilities/None
    validity:
      type: string
      format: uri
      description: Relates a feature with a temporal feature to indicate a validity period. Target type (TemporalFeature) is not published as its own SDM model in this RINF pass.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Net Relation (era:NetRelation''s own definition, verbatim, in the source ontology): Defines a relation between two elements. Inherits attributes from era:Feature (inlined here rather than via schema $ref, per this repo''s convention).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/NetRelation/schema.json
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

#### NetRelation NGSI-v2 key-values Example

Here is an example of a NetRelation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NetRelation:nr1",
  "type": "NetRelation",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "elementA": "urn:ngsi-ld:LinearElement:le1",
  "elementB": "urn:ngsi-ld:LinearElement:le1",
  "isOnOriginOfElementA": true,
  "isOnOriginOfElementB": true,
  "navigability": "http://data.europa.eu/949/concepts/navigabilities/AB",
  "validity": "urn:ngsi-ld:TemporalFeature:tf1"
}
```

</details>

#### NetRelation NGSI-v2 normalized Example

Here is an example of a NetRelation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NetRelation:nr1",
  "type": "NetRelation",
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
  "elementA": {
    "type": "URL",
    "value": "urn:ngsi-ld:LinearElement:le1"
  },
  "elementB": {
    "type": "URL",
    "value": "urn:ngsi-ld:LinearElement:le1"
  },
  "isOnOriginOfElementA": {
    "type": "Boolean",
    "value": true
  },
  "isOnOriginOfElementB": {
    "type": "Boolean",
    "value": true
  },
  "navigability": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/navigabilities/AB"
  },
  "validity": {
    "type": "URL",
    "value": "urn:ngsi-ld:TemporalFeature:tf1"
  }
}
```

</details>

#### NetRelation NGSI-LD key-values Example

Here is an example of a NetRelation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NetRelation:nr1",
  "type": "NetRelation",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "elementA": "urn:ngsi-ld:LinearElement:le1",
  "elementB": "urn:ngsi-ld:LinearElement:le1",
  "isOnOriginOfElementA": true,
  "isOnOriginOfElementB": true,
  "navigability": "http://data.europa.eu/949/concepts/navigabilities/AB",
  "validity": "urn:ngsi-ld:TemporalFeature:tf1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/NetRelation/context.jsonld"
  ]
}
```

</details>

#### NetRelation NGSI-LD normalized Example

Here is an example of a NetRelation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NetRelation:nr1",
  "type": "NetRelation",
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
  "elementA": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LinearElement:le1"
  },
  "elementB": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LinearElement:le1"
  },
  "isOnOriginOfElementA": {
    "type": "Property",
    "value": true
  },
  "isOnOriginOfElementB": {
    "type": "Property",
    "value": true
  },
  "navigability": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/navigabilities/AB"
  },
  "validity": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TemporalFeature:tf1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/NetRelation/context.jsonld"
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

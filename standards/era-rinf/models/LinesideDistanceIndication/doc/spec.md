<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: LinesideDistanceIndication
==================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Lineside indications of distance (era:LinesideDistanceIndication's own definition, verbatim, in the source ontology): Frequency, appearance and positioning of a sign indicating distance as reference post. Two types of signs are normally available: kilometre post and hectometre post. - A kilometre post is a lineside sign indicating the distance from a specific point, usually being the starting point of the railway line. - A hectometre post is a lineside sign indicating a relative distance.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'LinesideDistanceIndication'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `linesideDistanceIndicationAppearance[uri]`: Indication of types of appearance of track lineside distance indications. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Lineside distance indication appearance' SKOS concept scheme (http://data.europa.eu/949/concepts/lineside-distance-indication-appearance/LinesideDistanceIndicationAppearance), 4 concepts, enumerated below from era-skos.
- `linesideDistanceIndicationFrequency[integer]`: Frequency of track lineside distance indications.
- `linesideDistanceIndicationPositioning[uri]`: Indication of the side along the track where the lineside indication is positioned (left or right, or both sides). Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Lineside distance indication positioning' SKOS concept scheme (http://data.europa.eu/949/concepts/lineside-distance-indication-positioning/LinesideDistanceIndicationPositioning), 3 concepts, enumerated below from era-skos.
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
LinesideDistanceIndication:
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
      - LinesideDistanceIndication
      description: NGSI-LD Entity type. It must be equal to 'LinesideDistanceIndication'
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
    linesideDistanceIndicationAppearance:
      type: string
      format: uri
      description: 'Indication of types of appearance of track lineside distance indications. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Lineside distance indication appearance'' SKOS concept scheme (http://data.europa.eu/949/concepts/lineside-distance-indication-appearance/LinesideDistanceIndicationAppearance), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/lineside-distance-indication-appearance/00
      - http://data.europa.eu/949/concepts/lineside-distance-indication-appearance/01
      - http://data.europa.eu/949/concepts/lineside-distance-indication-appearance/02
      - http://data.europa.eu/949/concepts/lineside-distance-indication-appearance/03
    linesideDistanceIndicationFrequency:
      type: integer
      description: Frequency of track lineside distance indications.
      x-ngsi:
        type: Property
    linesideDistanceIndicationPositioning:
      type: string
      format: uri
      description: 'Indication of the side along the track where the lineside indication is positioned (left or right, or both sides). Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Lineside distance indication positioning'' SKOS concept scheme (http://data.europa.eu/949/concepts/lineside-distance-indication-positioning/LinesideDistanceIndicationPositioning), 3 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/lineside-distance-indication-positioning/00
      - http://data.europa.eu/949/concepts/lineside-distance-indication-positioning/01
      - http://data.europa.eu/949/concepts/lineside-distance-indication-positioning/02
  type: object
  description: |-
    Lineside indications of distance (era:LinesideDistanceIndication's own definition, verbatim, in the source ontology): Frequency, appearance and positioning of a sign indicating distance as reference post. Two types of signs are normally available: kilometre post and hectometre post.
    - A kilometre post is a lineside sign indicating the distance from a specific point, usually being the starting point of the railway line.
    - A hectometre post is a lineside sign indicating a relative distance.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/LinesideDistanceIndication/schema.json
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

#### LinesideDistanceIndication NGSI-v2 key-values Example

Here is an example of a LinesideDistanceIndication in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LinesideDistanceIndication:ldi1",
  "type": "LinesideDistanceIndication",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "linesideDistanceIndicationAppearance": "http://data.europa.eu/949/concepts/lineside-distance-indication-appearance/00",
  "linesideDistanceIndicationFrequency": 250,
  "linesideDistanceIndicationPositioning": "http://data.europa.eu/949/concepts/lineside-distance-indication-positioning/00"
}
```

</details>

#### LinesideDistanceIndication NGSI-v2 normalized Example

Here is an example of a LinesideDistanceIndication in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LinesideDistanceIndication:ldi1",
  "type": "LinesideDistanceIndication",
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
  "linesideDistanceIndicationAppearance": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/lineside-distance-indication-appearance/00"
  },
  "linesideDistanceIndicationFrequency": {
    "type": "Number",
    "value": 250
  },
  "linesideDistanceIndicationPositioning": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/lineside-distance-indication-positioning/00"
  }
}
```

</details>

#### LinesideDistanceIndication NGSI-LD key-values Example

Here is an example of a LinesideDistanceIndication in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LinesideDistanceIndication:ldi1",
  "type": "LinesideDistanceIndication",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "linesideDistanceIndicationAppearance": "http://data.europa.eu/949/concepts/lineside-distance-indication-appearance/00",
  "linesideDistanceIndicationFrequency": 250,
  "linesideDistanceIndicationPositioning": "http://data.europa.eu/949/concepts/lineside-distance-indication-positioning/00",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/LinesideDistanceIndication/context.jsonld"
  ]
}
```

</details>

#### LinesideDistanceIndication NGSI-LD normalized Example

Here is an example of a LinesideDistanceIndication in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LinesideDistanceIndication:ldi1",
  "type": "LinesideDistanceIndication",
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
  "linesideDistanceIndicationAppearance": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/lineside-distance-indication-appearance/00"
  },
  "linesideDistanceIndicationFrequency": {
    "type": "Property",
    "value": 250
  },
  "linesideDistanceIndicationPositioning": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/lineside-distance-indication-positioning/00"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/LinesideDistanceIndication/context.jsonld"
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

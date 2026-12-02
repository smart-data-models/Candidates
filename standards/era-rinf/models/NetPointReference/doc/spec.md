<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: NetPointReference
=========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Net Point Reference (era:NetPointReference's own definition, verbatim, in the source ontology): Represents a point reference in the network. Inherits attributes from era:NetBasicReference/era:Feature (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'NetPointReference'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `appliesToDirection[uri]`: The direction relative to the origin of the linear element towards the point reference applies. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Directions of the orientation of a railway element' SKOS concept scheme (http://data.europa.eu/949/concepts/orientations/OrientationDirections), 3 concepts, enumerated below from era-skos.
- `hasLrsCoordinate[uri]`: Specifies the LRS coordinate associated with a topological coordinate.
- `hasTopoCoordinate[uri]`: Specifies the topological coordinate of a network point reference.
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
NetPointReference:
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
      - NetPointReference
      description: NGSI-LD Entity type. It must be equal to 'NetPointReference'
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
    appliesToDirection:
      type: string
      format: uri
      description: 'The direction relative to the origin of the linear element towards the point reference applies. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Directions of the orientation of a railway element'' SKOS concept scheme (http://data.europa.eu/949/concepts/orientations/OrientationDirections), 3 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/orientations/00
      - http://data.europa.eu/949/concepts/orientations/01
      - http://data.europa.eu/949/concepts/orientations/02
    hasLrsCoordinate:
      type: string
      format: uri
      description: Specifies the LRS coordinate associated with a topological coordinate.
      x-ngsi:
        type: Relationship
    hasTopoCoordinate:
      type: string
      format: uri
      description: Specifies the topological coordinate of a network point reference.
      x-ngsi:
        type: Relationship
    validity:
      type: string
      format: uri
      description: Relates a feature with a temporal feature to indicate a validity period. Target type (TemporalFeature) is not published as its own SDM model in this RINF pass.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Net Point Reference (era:NetPointReference''s own definition, verbatim, in the source ontology): Represents a point reference in the network. Inherits attributes from era:NetBasicReference/era:Feature (inlined here rather than via schema $ref, per this repo''s convention).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/NetPointReference/schema.json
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

#### NetPointReference NGSI-v2 key-values Example

Here is an example of a NetPointReference in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NetPointReference:npr1",
  "type": "NetPointReference",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "appliesToDirection": "http://data.europa.eu/949/concepts/orientations/00",
  "hasLrsCoordinate": "urn:ngsi-ld:LinearPositioningSystemCoordinate:lrsc1",
  "hasTopoCoordinate": "urn:ngsi-ld:TopologicalCoordinate:tc1",
  "validity": "urn:ngsi-ld:TemporalFeature:tf1"
}
```

</details>

#### NetPointReference NGSI-v2 normalized Example

Here is an example of a NetPointReference in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NetPointReference:npr1",
  "type": "NetPointReference",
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
  "appliesToDirection": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/orientations/00"
  },
  "hasLrsCoordinate": {
    "type": "URL",
    "value": "urn:ngsi-ld:LinearPositioningSystemCoordinate:lrsc1"
  },
  "hasTopoCoordinate": {
    "type": "URL",
    "value": "urn:ngsi-ld:TopologicalCoordinate:tc1"
  },
  "validity": {
    "type": "URL",
    "value": "urn:ngsi-ld:TemporalFeature:tf1"
  }
}
```

</details>

#### NetPointReference NGSI-LD key-values Example

Here is an example of a NetPointReference in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NetPointReference:npr1",
  "type": "NetPointReference",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "appliesToDirection": "http://data.europa.eu/949/concepts/orientations/00",
  "hasLrsCoordinate": "urn:ngsi-ld:LinearPositioningSystemCoordinate:lrsc1",
  "hasTopoCoordinate": "urn:ngsi-ld:TopologicalCoordinate:tc1",
  "validity": "urn:ngsi-ld:TemporalFeature:tf1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/NetPointReference/context.jsonld"
  ]
}
```

</details>

#### NetPointReference NGSI-LD normalized Example

Here is an example of a NetPointReference in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NetPointReference:npr1",
  "type": "NetPointReference",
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
  "appliesToDirection": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/orientations/00"
  },
  "hasLrsCoordinate": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LinearPositioningSystemCoordinate:lrsc1"
  },
  "hasTopoCoordinate": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TopologicalCoordinate:tc1"
  },
  "validity": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TemporalFeature:tf1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/NetPointReference/context.jsonld"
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

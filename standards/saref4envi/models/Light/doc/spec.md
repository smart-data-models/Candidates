<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Light
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4envi/Light. A light source, which may be a lantern, a street light, a floodlight, a signal lamp or any other device whose primary purpose is the generation of light (definition taken from OpenStreetMap wiki, Proposed_features/Key:light_source). Top-level saref:FeatureKind in the Lighting Domain (ETSI TS 103 410-2 clause 6.1.2); s4envi:FlashingLight is a narrower kind of Light (skos:broader) but not modelled as its own entity here (it is a named individual used as a classification value, not an independently-defined class).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Light'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: Geolocation of the light, expressed as a GeoJSON Point. Enrichment (ontology does not formally assert geo:Feature for Light, but it is a physical light source).
  - `type[string]`
  - `coordinates[array]`
- `color[string]`: Color of the emitted light. It might be indicated by named colors or using other type of color values like hexadecimal for RGB, color temperature, etc. Flattened from saref:hasProperty :Color (an individual of s4envi:LightProperty; LightProperty is not modelled as its own entity -- see standard-metadata.yaml). Model: [https://saref.etsi.org/saref4envi/Color](https://saref.etsi.org/saref4envi/Color)
- `geometry[string]`: The shape of a light emission. It may be described by individuals like 'spherical', 'cylindrical', etc. even though it is open to more complex representation of geometries using other vocabularies. Flattened from saref:hasProperty :Geometry. Model: [https://saref.etsi.org/saref4envi/Geometry](https://saref.etsi.org/saref4envi/Geometry)
- `lightProjectionHeight[number]`: The height from which a light is projected. Unit of measure: metre (m); not fixed by the ontology. Flattened from saref:hasProperty :LightProjectionHeight (broader property: Height). Model: [https://saref.etsi.org/saref4envi/LightProjectionHeight](https://saref.etsi.org/saref4envi/LightProjectionHeight)
- `lightProjectionDirection[number]`: The direction in which a light is projected. Represented as a compass bearing in degrees [0, 360); not fixed by the ontology. Flattened from saref:hasProperty :LightProjectionDirection. Model: [https://saref.etsi.org/saref4envi/LightProjectionDirection](https://saref.etsi.org/saref4envi/LightProjectionDirection)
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
Light:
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
      - Light
      description: NGSI-LD Entity type. It must be equal to 'Light'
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
    location:
      type: object
      description: Geolocation of the light, expressed as a GeoJSON Point. Enrichment (ontology does not formally assert geo:Feature for Light, but it is a physical light source).
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          items: {}
    color:
      type: string
      description: Color of the emitted light. It might be indicated by named colors or using other type of color values like hexadecimal for RGB, color temperature, etc. Flattened from saref:hasProperty :Color (an individual of s4envi:LightProperty; LightProperty is not modelled as its own entity -- see standard-metadata.yaml).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/Color
    geometry:
      type: string
      description: The shape of a light emission. It may be described by individuals like 'spherical', 'cylindrical', etc. even though it is open to more complex representation of geometries using other vocabularies. Flattened from saref:hasProperty :Geometry.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/Geometry
    lightProjectionHeight:
      type: number
      description: 'The height from which a light is projected. Unit of measure: metre (m); not fixed by the ontology. Flattened from saref:hasProperty :LightProjectionHeight (broader property: Height).'
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/LightProjectionHeight
    lightProjectionDirection:
      type: number
      description: The direction in which a light is projected. Represented as a compass bearing in degrees [0, 360); not fixed by the ontology. Flattened from saref:hasProperty :LightProjectionDirection.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/LightProjectionDirection
  type: object
  description: https://saref.etsi.org/saref4envi/Light. A light source, which may be a lantern, a street light, a floodlight, a signal lamp or any other device whose primary purpose is the generation of light (definition taken from OpenStreetMap wiki, Proposed_features/Key:light_source). Top-level saref:FeatureKind in the Lighting Domain (ETSI TS 103 410-2 clause 6.1.2); s4envi:FlashingLight is a narrower kind of Light (skos:broader) but not modelled as its own entity here (it is a named individual used as a classification value, not an independently-defined class).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENVI,Lighting
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Light/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Light NGSI-v2 key-values Example

Here is an example of a Light in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Light:barcelona-eixample-lp017-light1",
  "type": "Light",
  "dateCreated": "2025-05-10T08:00:00Z",
  "dateModified": "2026-09-01T12:00:00Z",
  "source": "https://example.org/lighting/lights/lp017-light1",
  "dataProvider": "AjuntamentDeBarcelona",
  "location": {
    "type": "Point",
    "coordinates": [2.1591, 41.388]
  },
  "color": "WarmWhite3000K",
  "geometry": "spherical",
  "lightProjectionHeight": 6.5,
  "lightProjectionDirection": 180
}
```

</details>

#### Light NGSI-v2 normalized Example

Here is an example of a Light in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Light:barcelona-eixample-lp017-light1",
  "type": "Light",
  "dateCreated": {
    "type": "DateTime",
    "value": "2025-05-10T08:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-09-01T12:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://example.org/lighting/lights/lp017-light1"
  },
  "dataProvider": {
    "type": "Text",
    "value": "AjuntamentDeBarcelona"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        2.1591,
        41.388
      ]
    }
  },
  "color": {
    "type": "Text",
    "value": "WarmWhite3000K"
  },
  "geometry": {
    "type": "Text",
    "value": "spherical"
  },
  "lightProjectionHeight": {
    "type": "Number",
    "value": 6.5
  },
  "lightProjectionDirection": {
    "type": "Number",
    "value": 180
  }
}
```

</details>

#### Light NGSI-LD key-values Example

Here is an example of a Light in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Light:barcelona-eixample-lp017-light1",
  "type": "Light",
  "dateCreated": "2025-05-10T08:00:00Z",
  "dateModified": "2026-09-01T12:00:00Z",
  "source": "https://example.org/lighting/lights/lp017-light1",
  "dataProvider": "AjuntamentDeBarcelona",
  "location": {
    "type": "Point",
    "coordinates": [
      2.1591,
      41.388
    ]
  },
  "color": "WarmWhite3000K",
  "geometry": "spherical",
  "lightProjectionHeight": 6.5,
  "lightProjectionDirection": 180,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Light/context.jsonld"
  ]
}
```

</details>

#### Light NGSI-LD normalized Example

Here is an example of a Light in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Light:barcelona-eixample-lp017-light1",
  "type": "Light",
  "dateCreated": {
    "type": "Property",
    "value": "2025-05-10T08:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-09-01T12:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://example.org/lighting/lights/lp017-light1"
  },
  "dataProvider": {
    "type": "Property",
    "value": "AjuntamentDeBarcelona"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        2.1591,
        41.388
      ]
    }
  },
  "color": {
    "type": "Property",
    "value": "WarmWhite3000K"
  },
  "geometry": {
    "type": "Property",
    "value": "spherical"
  },
  "lightProjectionHeight": {
    "type": "Property",
    "value": 6.5
  },
  "lightProjectionDirection": {
    "type": "Property",
    "value": 180
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Light/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AutomotiveEntity
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4auto)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The main objects of interest in the automotive domain (s4auto:AutomotiveEntity). A generic automotive object exposing the position, shape, kinematic and environmental properties shared by vehicles, traffic participants, vulnerable road users, roadside equipment and other automotive objects in SAREF4AUTO. More specific SAREF4AUTO entities (Vehicle, TrafficParticipant, VulnerableRoadUser, RoadSideUnit, etc.) conceptually extend this generic type and repeat these common properties directly, since NGSI-LD has no formal entity-type inheritance.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AutomotiveEntity'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `location[object]`: Geojson reference to the item. WGS84 position, modeling s4auto:Position / s4auto:GeoPosition.
  - `type[string]`
  - `coordinates[array]`: Coordinates of the Point, in WGS84 [longitude, latitude] order.
- `shape[object]`: The shape of this automotive object (s4auto:Shape): a rectangular area/cuboid, circular area/cylinder, polygonal area/prism or elliptical area/cylinder.
  - `shapeKind[string]`: Kind of shape used to describe the geometry: rectangularShape, circularShape, polygonalShape or ellipticalShape (s4auto:Shape).
  - `height[number]`: Height of the shape/prism extending in the positive z-axis, in metres.
- `heading[number]`: Orientation of the horizontal velocity vector of the automotive object (s4auto:Heading), in degrees from WGS84 north or from a local Cartesian abscissa.
- `speed[number]`: Magnitude of the automotive object's velocity vector (s4auto:Velocity3d), in m/s.
- `acceleration[number]`: Magnitude of the automotive object's acceleration vector (s4auto:Acceleration3d), in m/s^2.
- `stationarySince[string]`: Duration since which the automotive object has been stationary (s4auto:StationarySince).
- `automotiveObjectKind[string]`: Whether the automotive object represents a single object, a group of multiple objects, or a bulk material (s4auto:AutomotiveObject_*).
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
AutomotiveEntity:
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
      - AutomotiveEntity
      description: NGSI-LD Entity type. It must be equal to 'AutomotiveEntity'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    name:
      type: string
      description: Name of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/name
    alternateName:
      type: string
      description: An alternative name for this item.
      x-ngsi:
        type: Property
        model: https://schema.org/alternateName
    description:
      type: string
      description: Description of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/description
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
    seeAlso:
      type: array
      items:
        type: string
        format: uri
      description: list of uri pointing to additional resources about the item.
      x-ngsi:
        type: Property
        model: https://schema.org/URL
    location:
      type: object
      description: Geojson reference to the item. WGS84 position, modeling s4auto:Position / s4auto:GeoPosition.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          minItems: 2
          items:
            type: number
          description: Coordinates of the Point, in WGS84 [longitude, latitude] order.
          x-ngsi:
            type: Property
      required:
      - type
      - coordinates
    shape:
      type: object
      properties:
        shapeKind:
          type: string
          enum:
          - rectangularShape
          - circularShape
          - polygonalShape
          - ellipticalShape
          description: 'Kind of shape used to describe the geometry: rectangularShape, circularShape, polygonalShape or ellipticalShape (s4auto:Shape).'
        height:
          type: number
          description: Height of the shape/prism extending in the positive z-axis, in metres.
      description: 'The shape of this automotive object (s4auto:Shape): a rectangular area/cuboid, circular area/cylinder, polygonal area/prism or elliptical area/cylinder.'
      x-ngsi:
        type: Property
    heading:
      type: number
      description: Orientation of the horizontal velocity vector of the automotive object (s4auto:Heading), in degrees from WGS84 north or from a local Cartesian abscissa.
      x-ngsi:
        type: Property
    speed:
      type: number
      description: Magnitude of the automotive object's velocity vector (s4auto:Velocity3d), in m/s.
      x-ngsi:
        type: Property
    acceleration:
      type: number
      description: Magnitude of the automotive object's acceleration vector (s4auto:Acceleration3d), in m/s^2.
      x-ngsi:
        type: Property
    stationarySince:
      type: string
      enum:
      - lessThan1Minute
      - lessThan2Minutes
      - lessThan15Minutes
      - equalOrGreater15Minutes
      description: Duration since which the automotive object has been stationary (s4auto:StationarySince).
      x-ngsi:
        type: Property
    automotiveObjectKind:
      type: string
      enum:
      - singleObject
      - multipleObjects
      - bulkMaterial
      description: Whether the automotive object represents a single object, a group of multiple objects, or a bulk material (s4auto:AutomotiveObject_*).
      x-ngsi:
        type: Property
  type: object
  description: The main objects of interest in the automotive domain (s4auto:AutomotiveEntity). A generic automotive object exposing the position, shape, kinematic and environmental properties shared by vehicles, traffic participants, vulnerable road users, roadside equipment and other automotive objects in SAREF4AUTO. More specific SAREF4AUTO entities (Vehicle, TrafficParticipant, VulnerableRoadUser, RoadSideUnit, etc.) conceptually extend this generic type and repeat these common properties directly, since NGSI-LD has no formal entity-type inheritance.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AUTO,Transportation,ConnectedAndAutomatedVehicles,ITS
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/AutomotiveEntity/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4auto
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### AutomotiveEntity NGSI-v2 key-values Example

Here is an example of a AutomotiveEntity in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AutomotiveEntity:example001",
  "type": "AutomotiveEntity",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.1734,
      41.3851
    ]
  },
  "heading": 87.5,
  "speed": 12.4,
  "acceleration": 0.3,
  "stationarySince": "lessThan1Minute",
  "automotiveObjectKind": "singleObject"
}
```

</details>

#### AutomotiveEntity NGSI-v2 normalized Example

Here is an example of a AutomotiveEntity in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AutomotiveEntity:example001",
  "type": "AutomotiveEntity",
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        2.1734,
        41.3851
      ]
    }
  },
  "heading": {
    "type": "Number",
    "value": 87.5
  },
  "speed": {
    "type": "Number",
    "value": 12.4
  },
  "acceleration": {
    "type": "Number",
    "value": 0.3
  },
  "stationarySince": {
    "type": "Text",
    "value": "lessThan1Minute"
  },
  "automotiveObjectKind": {
    "type": "Text",
    "value": "singleObject"
  }
}
```

</details>

#### AutomotiveEntity NGSI-LD key-values Example

Here is an example of a AutomotiveEntity in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AutomotiveEntity:example001",
  "type": "AutomotiveEntity",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.1734,
      41.3851
    ]
  },
  "heading": 87.5,
  "speed": 12.4,
  "acceleration": 0.3,
  "stationarySince": "lessThan1Minute",
  "automotiveObjectKind": "singleObject",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/AutomotiveEntity/context.jsonld"
  ]
}
```

</details>

#### AutomotiveEntity NGSI-LD normalized Example

Here is an example of a AutomotiveEntity in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AutomotiveEntity:example001",
  "type": "AutomotiveEntity",
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        2.1734,
        41.3851
      ]
    }
  },
  "heading": {
    "type": "Property",
    "value": 87.5
  },
  "speed": {
    "type": "Property",
    "value": 12.4
  },
  "acceleration": {
    "type": "Property",
    "value": 0.3
  },
  "stationarySince": {
    "type": "Property",
    "value": "lessThan1Minute"
  },
  "automotiveObjectKind": {
    "type": "Property",
    "value": "singleObject"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/AutomotiveEntity/context.jsonld"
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

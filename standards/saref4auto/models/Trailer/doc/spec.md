<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Trailer
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4auto)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Non-self-propelled vehicle that is designed and constructed to be towed by a power-driven vehicle, as defined in UNECE/TRANS/WP.29/78/Rev.4 class O (s4auto:Trailer, subclass of s4auto:Vehicle). Shares Vehicle's core positional/kinematic properties conceptually.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Trailer'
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
- `heading[number]`: Orientation of the horizontal velocity vector (s4auto:Heading), in degrees.
- `speed[number]`: Magnitude of the velocity vector (s4auto:Velocity3d), in m/s.
- `trailerWidth[number]`: Width of the trailer, in metres (s4auto:Trailer_trailerWidth, a kind of s4auto:VehicleWidth).
- `frontOverhang[number]`: Length of the trailer overhang in the positive x direction (ISO 8855) from the trailer reference point, in metres (s4auto:Trailer_frontOverhang). Defaults to 0 if not overhanging to the front.
- `rearOverhang[number]`: Length of the trailer overhang in the negative x direction (ISO 8855) from the trailer reference point, in metres (s4auto:Trailer_rearOverhang).
- `hitchAngle[number]`: Angle between the trailer orientation and the direction of the segment joining the trailer and the towing vehicle/trailer reference points, in degrees (s4auto:Trailer_hitchAngle). Measured with a confidence level of 95%.
- `hitchPointOffset[number]`: Position of the hitch point in the negative x-direction (ISO 8855) from the vehicle reference point, in metres (s4auto:Trailer_hitchPointOffset).
- `towingVehicle[uri]`: The Vehicle (or another Trailer) towing this trailer (inverse of s4auto:Vehicle saref:consistsOf Trailer).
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
Trailer:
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
      - Trailer
      description: NGSI-LD Entity type. It must be equal to 'Trailer'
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
    heading:
      type: number
      description: Orientation of the horizontal velocity vector (s4auto:Heading), in degrees.
      x-ngsi:
        type: Property
    speed:
      type: number
      description: Magnitude of the velocity vector (s4auto:Velocity3d), in m/s.
      x-ngsi:
        type: Property
    trailerWidth:
      type: number
      description: Width of the trailer, in metres (s4auto:Trailer_trailerWidth, a kind of s4auto:VehicleWidth).
      x-ngsi:
        type: Property
    frontOverhang:
      type: number
      description: Length of the trailer overhang in the positive x direction (ISO 8855) from the trailer reference point, in metres (s4auto:Trailer_frontOverhang). Defaults to 0 if not overhanging to the front.
      x-ngsi:
        type: Property
    rearOverhang:
      type: number
      description: Length of the trailer overhang in the negative x direction (ISO 8855) from the trailer reference point, in metres (s4auto:Trailer_rearOverhang).
      x-ngsi:
        type: Property
    hitchAngle:
      type: number
      description: Angle between the trailer orientation and the direction of the segment joining the trailer and the towing vehicle/trailer reference points, in degrees (s4auto:Trailer_hitchAngle). Measured with a confidence level of 95%.
      x-ngsi:
        type: Property
    hitchPointOffset:
      type: number
      description: Position of the hitch point in the negative x-direction (ISO 8855) from the vehicle reference point, in metres (s4auto:Trailer_hitchPointOffset).
      x-ngsi:
        type: Property
    towingVehicle:
      type: string
      format: uri
      description: The Vehicle (or another Trailer) towing this trailer (inverse of s4auto:Vehicle saref:consistsOf Trailer).
      x-ngsi:
        type: Relationship
  type: object
  description: Non-self-propelled vehicle that is designed and constructed to be towed by a power-driven vehicle, as defined in UNECE/TRANS/WP.29/78/Rev.4 class O (s4auto:Trailer, subclass of s4auto:Vehicle). Shares Vehicle's core positional/kinematic properties conceptually.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AUTO,Transportation,ConnectedAndAutomatedVehicles,ITS
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/Trailer/schema.json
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

#### Trailer NGSI-v2 key-values Example

Here is an example of a Trailer in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Trailer:example001",
  "type": "Trailer",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.175,
      41.3845
    ]
  },
  "heading": 88.0,
  "speed": 13.9,
  "trailerWidth": 2.4,
  "frontOverhang": 1.1,
  "rearOverhang": 1.6,
  "hitchAngle": 0.5,
  "hitchPointOffset": -0.4,
  "towingVehicle": "urn:ngsi-ld:Vehicle:barcelona-truck-001"
}
```

</details>

#### Trailer NGSI-v2 normalized Example

Here is an example of a Trailer in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Trailer:example001",
  "type": "Trailer",
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        2.175,
        41.3845
      ]
    }
  },
  "heading": {
    "type": "Number",
    "value": 88.0
  },
  "speed": {
    "type": "Number",
    "value": 13.9
  },
  "trailerWidth": {
    "type": "Number",
    "value": 2.4
  },
  "frontOverhang": {
    "type": "Number",
    "value": 1.1
  },
  "rearOverhang": {
    "type": "Number",
    "value": 1.6
  },
  "hitchAngle": {
    "type": "Number",
    "value": 0.5
  },
  "hitchPointOffset": {
    "type": "Number",
    "value": -0.4
  },
  "towingVehicle": {
    "type": "URL",
    "value": "urn:ngsi-ld:Vehicle:barcelona-truck-001"
  }
}
```

</details>

#### Trailer NGSI-LD key-values Example

Here is an example of a Trailer in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Trailer:example001",
  "type": "Trailer",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.175,
      41.3845
    ]
  },
  "heading": 88.0,
  "speed": 13.9,
  "trailerWidth": 2.4,
  "frontOverhang": 1.1,
  "rearOverhang": 1.6,
  "hitchAngle": 0.5,
  "hitchPointOffset": -0.4,
  "towingVehicle": "urn:ngsi-ld:Vehicle:barcelona-truck-001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/Trailer/context.jsonld"
  ]
}
```

</details>

#### Trailer NGSI-LD normalized Example

Here is an example of a Trailer in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Trailer:example001",
  "type": "Trailer",
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        2.175,
        41.3845
      ]
    }
  },
  "heading": {
    "type": "Property",
    "value": 88.0
  },
  "speed": {
    "type": "Property",
    "value": 13.9
  },
  "trailerWidth": {
    "type": "Property",
    "value": 2.4
  },
  "frontOverhang": {
    "type": "Property",
    "value": 1.1
  },
  "rearOverhang": {
    "type": "Property",
    "value": 1.6
  },
  "hitchAngle": {
    "type": "Property",
    "value": 0.5
  },
  "hitchPointOffset": {
    "type": "Property",
    "value": -0.4
  },
  "towingVehicle": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Vehicle:barcelona-truck-001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/Trailer/context.jsonld"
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

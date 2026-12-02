<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Platoon
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4auto)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A platoon is a group of vehicles automatically following each other at a relatively close distance (s4auto:Platoon, subclass of s4auto:TrafficParticipant).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Platoon'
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
- `heading[number]`: Orientation of the horizontal velocity vector of the platoon (s4auto:Heading), in degrees.
- `platoonMaxSize[integer]`: Fixed/static maximum size of the platoon (s4auto:PlatoonMaxSize).
- `platoonSize[integer]`: Total number of vehicles currently in the platoon (s4auto:PlatoonSize).
- `platoonLength[number]`: Sum of all member vehicles' length plus inter-vehicle distances, in metres (s4auto:PlatoonLength).
- `platoonState[string]`: State of the platoon (s4auto:PlatoonState).
- `itineraryPath[array]`: Ordered list of waypoints forming the platoon's planned itinerary (s4auto:ItineraryPath).
- `leader[uri]`: The leading Vehicle of the platoon.
- `members[array]`: The Vehicles that are members of this platoon (s4auto:Platoon saref:consistsOf Vehicle).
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
Platoon:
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
      - Platoon
      description: NGSI-LD Entity type. It must be equal to 'Platoon'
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
      description: Orientation of the horizontal velocity vector of the platoon (s4auto:Heading), in degrees.
      x-ngsi:
        type: Property
    platoonMaxSize:
      type: integer
      description: Fixed/static maximum size of the platoon (s4auto:PlatoonMaxSize).
      x-ngsi:
        type: Property
    platoonSize:
      type: integer
      description: Total number of vehicles currently in the platoon (s4auto:PlatoonSize).
      x-ngsi:
        type: Property
    platoonLength:
      type: number
      description: Sum of all member vehicles' length plus inter-vehicle distances, in metres (s4auto:PlatoonLength).
      x-ngsi:
        type: Property
    platoonState:
      type: string
      enum:
      - unknown
      - standalone
      - assembling
      - platooning
      - disengaging
      description: State of the platoon (s4auto:PlatoonState).
      x-ngsi:
        type: Property
    itineraryPath:
      type: array
      items:
        type: object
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
      description: Ordered list of waypoints forming the platoon's planned itinerary (s4auto:ItineraryPath).
      x-ngsi:
        type: Property
    leader:
      type: string
      format: uri
      description: The leading Vehicle of the platoon.
      x-ngsi:
        type: Relationship
    members:
      type: array
      items:
        type: string
        format: uri
      description: The Vehicles that are members of this platoon (s4auto:Platoon saref:consistsOf Vehicle).
      x-ngsi:
        type: Relationship
  type: object
  description: A platoon is a group of vehicles automatically following each other at a relatively close distance (s4auto:Platoon, subclass of s4auto:TrafficParticipant).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AUTO,Transportation,ConnectedAndAutomatedVehicles,ITS
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/Platoon/schema.json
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

#### Platoon NGSI-v2 key-values Example

Here is an example of a Platoon in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Platoon:example001",
  "type": "Platoon",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.1734,
      41.3851
    ]
  },
  "heading": 90.0,
  "platoonMaxSize": 5,
  "platoonSize": 3,
  "platoonLength": 45.5,
  "platoonState": "platooning",
  "leader": "urn:ngsi-ld:Vehicle:platoon-leader-01",
  "members": [
    "urn:ngsi-ld:Vehicle:platoon-leader-01",
    "urn:ngsi-ld:Vehicle:platoon-follower-02",
    "urn:ngsi-ld:Vehicle:platoon-follower-03"
  ]
}
```

</details>

#### Platoon NGSI-v2 normalized Example

Here is an example of a Platoon in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Platoon:example001",
  "type": "Platoon",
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
    "value": 90.0
  },
  "platoonMaxSize": {
    "type": "Number",
    "value": 5
  },
  "platoonSize": {
    "type": "Number",
    "value": 3
  },
  "platoonLength": {
    "type": "Number",
    "value": 45.5
  },
  "platoonState": {
    "type": "Text",
    "value": "platooning"
  },
  "leader": {
    "type": "URL",
    "value": "urn:ngsi-ld:Vehicle:platoon-leader-01"
  },
  "members": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Vehicle:platoon-leader-01",
      "urn:ngsi-ld:Vehicle:platoon-follower-02",
      "urn:ngsi-ld:Vehicle:platoon-follower-03"
    ]
  }
}
```

</details>

#### Platoon NGSI-LD key-values Example

Here is an example of a Platoon in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Platoon:example001",
  "type": "Platoon",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.1734,
      41.3851
    ]
  },
  "heading": 90.0,
  "platoonMaxSize": 5,
  "platoonSize": 3,
  "platoonLength": 45.5,
  "platoonState": "platooning",
  "leader": "urn:ngsi-ld:Vehicle:platoon-leader-01",
  "members": [
    "urn:ngsi-ld:Vehicle:platoon-leader-01",
    "urn:ngsi-ld:Vehicle:platoon-follower-02",
    "urn:ngsi-ld:Vehicle:platoon-follower-03"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/Platoon/context.jsonld"
  ]
}
```

</details>

#### Platoon NGSI-LD normalized Example

Here is an example of a Platoon in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Platoon:example001",
  "type": "Platoon",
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
    "value": 90.0
  },
  "platoonMaxSize": {
    "type": "Property",
    "value": 5
  },
  "platoonSize": {
    "type": "Property",
    "value": 3
  },
  "platoonLength": {
    "type": "Property",
    "value": 45.5
  },
  "platoonState": {
    "type": "Property",
    "value": "platooning"
  },
  "leader": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Vehicle:platoon-leader-01"
  },
  "members": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Vehicle:platoon-leader-01",
      "urn:ngsi-ld:Vehicle:platoon-follower-02",
      "urn:ngsi-ld:Vehicle:platoon-follower-03"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/Platoon/context.jsonld"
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

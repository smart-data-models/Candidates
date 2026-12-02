<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VulnerableRoadUser
==========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4auto)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Archetype of vulnerable road users: non-motorized road users as well as users of VRU vehicles (L-class vehicles, e.g. mopeds or motorcycles) participating in road traffic (s4auto:VulnerableRoadUser, subclass of s4auto:TrafficParticipant).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VulnerableRoadUser'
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
- `vruProfile[string]`: VRU profile (s4auto:VulnerableRoadUser_*).
- `vruSubProfile[string]`: Narrower VRU sub-profile, where applicable (s4auto:VulnerableRoadUser_&lt;Profile&gt;_*).
- `trajectoryInterceptionProbability[number]`: Probability (%) that the observer's trajectory intercepts with the trajectory of this VRU (s4auto:TrajectoryInterceptionProbability).
- `vruDeviceUsage[string]`: Usage condition of the VRU's device (s4auto:VruDeviceUsage).
- `vruEnvironment[string]`: Environment condition the VRU is in (s4auto:VruEnvironment).
- `vruSpecificExteriorLights[object]`: Status of the VRU's exterior light switches (s4auto:VruSpecificExteriorLights).
  - `backFlashLight[boolean]`: s4auto:VruSpecificExteriorLights_backFlashLight
  - `helmetLight[boolean]`: s4auto:VruSpecificExteriorLights_helmetLight
  - `armLight[boolean]`: s4auto:VruSpecificExteriorLights_armLight
  - `legLight[boolean]`: s4auto:VruSpecificExteriorLights_legLight
  - `wheelLight[boolean]`: s4auto:VruSpecificExteriorLights_wheelLight
- `vruMovementControl[string]`: Status of the human control a VRU is exerting over their VRU vehicle (s4auto:VruMovementControl).
- `vruSizeClass[string]`: Approximate size class of the VRU, including any VRU vehicle used (s4auto:VruSizeClass).
- `cluster[uri]`: The VRUCluster this VRU is currently a member of, if any.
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
VulnerableRoadUser:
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
      - VulnerableRoadUser
      description: NGSI-LD Entity type. It must be equal to 'VulnerableRoadUser'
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
    vruProfile:
      type: string
      enum:
      - pedestrian
      - bicyclistAndLightVruVehicle
      - motorcyclist
      - animal
      description: VRU profile (s4auto:VulnerableRoadUser_*).
      x-ngsi:
        type: Property
    vruSubProfile:
      type: string
      enum:
      - ordinary-pedestrian
      - road-worker
      - first-responder
      - bicyclist
      - e-scooter
      - horse-and-rider
      - pedelec
      - personal-transporter
      - rollerskater
      - speed-pedelec
      - wheelchair-user
      - moped
      - motorcycle
      - motorcycle-and-sidecar-left
      - motorcycle-and-sidecar-right
      - farm-animal
      - service-animal
      - wild-animal
      description: Narrower VRU sub-profile, where applicable (s4auto:VulnerableRoadUser_<Profile>_*).
      x-ngsi:
        type: Property
    trajectoryInterceptionProbability:
      type: number
      description: Probability (%) that the observer's trajectory intercepts with the trajectory of this VRU (s4auto:TrajectoryInterceptionProbability).
      x-ngsi:
        type: Property
    vruDeviceUsage:
      type: string
      enum:
      - idle
      - listeningToAudio
      - typing
      - calling
      - playingGames
      - reading
      - viewing
      description: Usage condition of the VRU's device (s4auto:VruDeviceUsage).
      x-ngsi:
        type: Property
    vruEnvironment:
      type: string
      enum:
      - intersectionCrossing
      - zebraCrossing
      - sidewalk
      - onVehicleRoad
      - protectedGeographicArea
      description: Environment condition the VRU is in (s4auto:VruEnvironment).
      x-ngsi:
        type: Property
    vruSpecificExteriorLights:
      type: object
      properties:
        backFlashLight:
          type: boolean
          description: s4auto:VruSpecificExteriorLights_backFlashLight
        helmetLight:
          type: boolean
          description: s4auto:VruSpecificExteriorLights_helmetLight
        armLight:
          type: boolean
          description: s4auto:VruSpecificExteriorLights_armLight
        legLight:
          type: boolean
          description: s4auto:VruSpecificExteriorLights_legLight
        wheelLight:
          type: boolean
          description: s4auto:VruSpecificExteriorLights_wheelLight
      description: Status of the VRU's exterior light switches (s4auto:VruSpecificExteriorLights).
      x-ngsi:
        type: Property
    vruMovementControl:
      type: string
      enum:
      - braking
      - hardBraking
      - stopPedaling
      - brakingAndStopPedaling
      - hardBrakingAndStopPedaling
      - noReaction
      description: Status of the human control a VRU is exerting over their VRU vehicle (s4auto:VruMovementControl).
      x-ngsi:
        type: Property
    vruSizeClass:
      type: string
      enum:
      - low
      - medium
      - high
      description: Approximate size class of the VRU, including any VRU vehicle used (s4auto:VruSizeClass).
      x-ngsi:
        type: Property
    cluster:
      type: string
      format: uri
      description: The VRUCluster this VRU is currently a member of, if any.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Archetype of vulnerable road users: non-motorized road users as well as users of VRU vehicles (L-class vehicles, e.g. mopeds or motorcycles) participating in road traffic (s4auto:VulnerableRoadUser, subclass of s4auto:TrafficParticipant).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AUTO,Transportation,ConnectedAndAutomatedVehicles,ITS
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/VulnerableRoadUser/schema.json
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

#### VulnerableRoadUser NGSI-v2 key-values Example

Here is an example of a VulnerableRoadUser in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VulnerableRoadUser:example001",
  "type": "VulnerableRoadUser",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.174,
      41.3855
    ]
  },
  "heading": 180.0,
  "speed": 1.4,
  "vruProfile": "bicyclistAndLightVruVehicle",
  "vruSubProfile": "bicyclist",
  "trajectoryInterceptionProbability": 2.0,
  "vruDeviceUsage": "idle",
  "vruEnvironment": "onVehicleRoad",
  "vruSpecificExteriorLights": {
    "backFlashLight": true,
    "helmetLight": false,
    "armLight": false,
    "legLight": false,
    "wheelLight": false
  },
  "vruMovementControl": "noReaction",
  "vruSizeClass": "medium"
}
```

</details>

#### VulnerableRoadUser NGSI-v2 normalized Example

Here is an example of a VulnerableRoadUser in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VulnerableRoadUser:example001",
  "type": "VulnerableRoadUser",
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        2.174,
        41.3855
      ]
    }
  },
  "heading": {
    "type": "Number",
    "value": 180.0
  },
  "speed": {
    "type": "Number",
    "value": 1.4
  },
  "vruProfile": {
    "type": "Text",
    "value": "bicyclistAndLightVruVehicle"
  },
  "vruSubProfile": {
    "type": "Text",
    "value": "bicyclist"
  },
  "trajectoryInterceptionProbability": {
    "type": "Number",
    "value": 2.0
  },
  "vruDeviceUsage": {
    "type": "Text",
    "value": "idle"
  },
  "vruEnvironment": {
    "type": "Text",
    "value": "onVehicleRoad"
  },
  "vruSpecificExteriorLights": {
    "type": "StructuredValue",
    "value": {
      "backFlashLight": true,
      "helmetLight": false,
      "armLight": false,
      "legLight": false,
      "wheelLight": false
    }
  },
  "vruMovementControl": {
    "type": "Text",
    "value": "noReaction"
  },
  "vruSizeClass": {
    "type": "Text",
    "value": "medium"
  }
}
```

</details>

#### VulnerableRoadUser NGSI-LD key-values Example

Here is an example of a VulnerableRoadUser in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VulnerableRoadUser:example001",
  "type": "VulnerableRoadUser",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.174,
      41.3855
    ]
  },
  "heading": 180.0,
  "speed": 1.4,
  "vruProfile": "bicyclistAndLightVruVehicle",
  "vruSubProfile": "bicyclist",
  "trajectoryInterceptionProbability": 2.0,
  "vruDeviceUsage": "idle",
  "vruEnvironment": "onVehicleRoad",
  "vruSpecificExteriorLights": {
    "backFlashLight": true,
    "helmetLight": false,
    "armLight": false,
    "legLight": false,
    "wheelLight": false
  },
  "vruMovementControl": "noReaction",
  "vruSizeClass": "medium",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/VulnerableRoadUser/context.jsonld"
  ]
}
```

</details>

#### VulnerableRoadUser NGSI-LD normalized Example

Here is an example of a VulnerableRoadUser in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VulnerableRoadUser:example001",
  "type": "VulnerableRoadUser",
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        2.174,
        41.3855
      ]
    }
  },
  "heading": {
    "type": "Property",
    "value": 180.0
  },
  "speed": {
    "type": "Property",
    "value": 1.4
  },
  "vruProfile": {
    "type": "Property",
    "value": "bicyclistAndLightVruVehicle"
  },
  "vruSubProfile": {
    "type": "Property",
    "value": "bicyclist"
  },
  "trajectoryInterceptionProbability": {
    "type": "Property",
    "value": 2.0
  },
  "vruDeviceUsage": {
    "type": "Property",
    "value": "idle"
  },
  "vruEnvironment": {
    "type": "Property",
    "value": "onVehicleRoad"
  },
  "vruSpecificExteriorLights": {
    "type": "Property",
    "value": {
      "backFlashLight": true,
      "helmetLight": false,
      "armLight": false,
      "legLight": false,
      "wheelLight": false
    }
  },
  "vruMovementControl": {
    "type": "Property",
    "value": "noReaction"
  },
  "vruSizeClass": {
    "type": "Property",
    "value": "medium"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/VulnerableRoadUser/context.jsonld"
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

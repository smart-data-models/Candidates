<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Vehicle
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4auto)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Self-propelled transport device, along with any attachments (e.g. trailers), that is a legal user of the transportation network (s4auto:Vehicle, subclass of s4auto:TrafficParticipant; Source: ISO/TS 19091:2019). Examples of vehicle kinds are car, truck, public transport and two-wheeler. The main IoT device considered in the vehicle is the s4auto:OnBoardUnit (see AutomotiveDevice).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Vehicle'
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
- `acceleration[number]`: Magnitude of the acceleration vector (s4auto:Acceleration3d), in m/s^2.
- `yawRate[number]`: Vehicle rotation rate around the z-axis centred on the empty-loaded vehicle's centre of mass (s4auto:YawRate), in degree/s.
- `curvature[number]`: Curvature of the vehicle trajectory, as the inverse of the vehicle turning-curve radius (s4auto:Curvature), in 1/m. Positive values indicate a turning curve to the left of the driver.
- `vehicleKind[string]`: Kind of vehicle, as defined by ISO 3833 (s4auto:*Vehicle).
- `vehicleIdentification[object]`: Vehicle identification (s4auto:VehicleIdentification).
  - `wmiNumber[string]`: World Manufacturer Identifier (WMI) code, assigned according to ISO 3779 (s4auto:WMInumber).
  - `vds[string]`: Vehicle Descriptor Section (VDS), assigned according to ISO 3779 (s4auto:VDS).
- `vehicleHeight[number]`: Height of the vehicle measured from the ground to the highest point, excluding antennas, in metres (s4auto:VehicleHeight).
- `vehicleLength[number]`: Length of the vehicle, in metres (s4auto:VehicleLength).
- `vehicleWidth[number]`: Width of the vehicle, excluding side mirrors, in metres (s4auto:VehicleWidth).
- `vehicleMass[number]`: Mass of the empty-loaded vehicle, in kg (s4auto:VehicleMass; ISO 1176 clause 4.6).
- `wheelBase[number]`: Perpendicular distance between front and rear axle of the vehicle (s4auto:WheelBaseVehicle), in metres.
- `turningRadius[number]`: Smallest circular turn (U-turn) the vehicle is capable of making, in metres (s4auto:TurningRadius).
- `numberOfOccupants[integer]`: Number of occupants in the vehicle (s4auto:NumberOfOccupants).
- `driveDirection[string]`: Direction in which the vehicle is moving (s4auto:DriveDirection).
- `embarkationStatus[boolean]`: Whether the vehicle (e.g. public transport, truck) is under the embarkation process (s4auto:EmbarkationStatus).
- `exteriorLights[object]`: Status of the exterior light switches of the vehicle (s4auto:ExteriorLights). TRUE indicates the corresponding switch is on; it does not indicate whether the lamp is alight.
  - `lowBeamHeadlightsOn[boolean]`: s4auto:ExteriorLights_lowBeamHeadlightsOn
  - `highBeamHeadlightsOn[boolean]`: s4auto:ExteriorLights_highBeamHeadlightsOn
  - `leftTurnSignalOn[boolean]`: s4auto:ExteriorLights_leftTurnSignalOn
  - `rightTurnSignalOn[boolean]`: s4auto:ExteriorLights_rightTurnSignalOn
  - `daytimeRunningLightsOn[boolean]`: s4auto:ExteriorLights_daytimeRunningLightsOn
  - `reverseLightOn[boolean]`: s4auto:ExteriorLights_reverseLightOn
  - `fogLightOn[boolean]`: s4auto:ExteriorLights_fogLightOn
  - `parkingLightsOn[boolean]`: s4auto:ExteriorLights_parkingLightsOn
- `vehicleRole[string]`: Role played by the vehicle at a point in time (s4auto:VehicleRole).
- `vehicleAcceleration[string]`: Whether the vehicle's horizontal speed is increasing or decreasing (s4auto:VehicleAcceleration).
- `turningDirection[string]`: Direction in which the vehicle is turning (s4auto:TurningDirection).
- `itineraryPath[array]`: Ordered list of waypoints forming the vehicle's planned itinerary (s4auto:ItineraryPath, composed of s4auto:Position values).
- `stabilityLossProbability[integer]`: Estimated probability of loss of stability, 0 (stable) to 50 (total loss of stability); 63 means unavailable (s4auto:StabilityLossProbability).
- `steeringWheelAngle[number]`: Steering wheel angle of the vehicle, in the ISO 8855 vehicle coordinate system, in degrees (s4auto:SteeringWheelAngle).
- `vehicleAutomationLevel[integer]`: SAE J3016 driving automation level: 0 (no automation) to 5 (full automation) (s4auto:VehicleAutomationLevel).
- `vehicleEnvironment[object]`: Entities and conditions present in the area around the vehicle (s4auto:VehicleEnvironment).
  - `airHumidity[number]`: Air humidity, in % (s4auto:AirHumidity).
  - `barometricPressure[number]`: Uncompensated atmospheric pressure, in Pa (s4auto:BarometricPressure).
  - `precipitationIntensity[number]`: Total rainfall during one hour per square metre, in mm/h (s4auto:PrecipitationIntensity).
  - `temperature[number]`: Air temperature around the vehicle, in degrees Celsius (s4auto:Temperature).
- `platoonRole[string]`: Role the vehicle assumes in a platoon (s4auto:PlatoonRole).
- `platoonAutomationLevel[string]`: Level of automation of the vehicle while platooning, per the ENSEMBLE project (s4auto:PlatoonAutomationLevel).
- `platoonVehicleState[string]`: State of the vehicle with respect to platooning (s4auto:PlatoonVehicleState).
- `platoonPosition[integer]`: Index of the vehicle in its platoon, starting from 0 (leader) up to N (trailing vehicle) (s4auto:PlatoonPosition).
- `vehicleParkingState[string]`: State related to the parking phases of the vehicle (s4auto:VehicleParkingState).
- `platoon[uri]`: The Platoon this vehicle is currently a member of, if any (inverse of s4auto:Platoon saref:consistsOf Vehicle).
- `trailer[array]`: The Trailer(s) attached to this vehicle (s4auto:Vehicle saref:consistsOf Trailer).
- `dangerousGoods[array]`: The kind(s) of DangerousGoods carried by this vehicle, if any (s4auto:Vehicle saref:consistsOf DangerousGoods).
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
Vehicle:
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
      - Vehicle
      description: NGSI-LD Entity type. It must be equal to 'Vehicle'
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
    acceleration:
      type: number
      description: Magnitude of the acceleration vector (s4auto:Acceleration3d), in m/s^2.
      x-ngsi:
        type: Property
    yawRate:
      type: number
      description: Vehicle rotation rate around the z-axis centred on the empty-loaded vehicle's centre of mass (s4auto:YawRate), in degree/s.
      x-ngsi:
        type: Property
    curvature:
      type: number
      description: Curvature of the vehicle trajectory, as the inverse of the vehicle turning-curve radius (s4auto:Curvature), in 1/m. Positive values indicate a turning curve to the left of the driver.
      x-ngsi:
        type: Property
    vehicleKind:
      type: string
      enum:
      - articulatedBus
      - articulatedRoadTrain
      - busSemiTrailer
      - busTrailer
      - bus
      - caravan
      - commercialVehicle
      - compositeRoadTrain
      - convertibleSaloon
      - convertible
      - coupe
      - doubleRoadTrain
      - forwardControlPassengerCar
      - generalPurposeSemiTrailer
      - generalPurposeTrailer
      - interurbanCoach
      - longDistanceCoach
      - minibus
      - moped
      - motorCycle
      - multipurposePassengerCar
      - passengerCar
      - passengerRoadTrain
      - pullmanSaloon
      - roadTrain
      - saloon
      - semiTrailerTowingVehicle
      - semiTrailer
      - specialBus
      - specialCommercialVehicle
      - specialPassengerCar
      - specialRoadTrain
      - specialSemiTrailer
      - specialTrailer
      - specialVehicle
      - stationWagon
      - trailer
      - trailingTowingVehicle
      - trolleyBus
      - truckStationWagon
      - urbanBus
      description: Kind of vehicle, as defined by ISO 3833 (s4auto:*Vehicle).
      x-ngsi:
        type: Property
    vehicleIdentification:
      type: object
      properties:
        wmiNumber:
          type: string
          description: World Manufacturer Identifier (WMI) code, assigned according to ISO 3779 (s4auto:WMInumber).
        vds:
          type: string
          description: Vehicle Descriptor Section (VDS), assigned according to ISO 3779 (s4auto:VDS).
      description: Vehicle identification (s4auto:VehicleIdentification).
      x-ngsi:
        type: Property
    vehicleHeight:
      type: number
      description: Height of the vehicle measured from the ground to the highest point, excluding antennas, in metres (s4auto:VehicleHeight).
      x-ngsi:
        type: Property
    vehicleLength:
      type: number
      description: Length of the vehicle, in metres (s4auto:VehicleLength).
      x-ngsi:
        type: Property
    vehicleWidth:
      type: number
      description: Width of the vehicle, excluding side mirrors, in metres (s4auto:VehicleWidth).
      x-ngsi:
        type: Property
    vehicleMass:
      type: number
      description: Mass of the empty-loaded vehicle, in kg (s4auto:VehicleMass; ISO 1176 clause 4.6).
      x-ngsi:
        type: Property
    wheelBase:
      type: number
      description: Perpendicular distance between front and rear axle of the vehicle (s4auto:WheelBaseVehicle), in metres.
      x-ngsi:
        type: Property
    turningRadius:
      type: number
      description: Smallest circular turn (U-turn) the vehicle is capable of making, in metres (s4auto:TurningRadius).
      x-ngsi:
        type: Property
    numberOfOccupants:
      type: integer
      description: Number of occupants in the vehicle (s4auto:NumberOfOccupants).
      x-ngsi:
        type: Property
    driveDirection:
      type: string
      enum:
      - forward
      - backward
      description: Direction in which the vehicle is moving (s4auto:DriveDirection).
      x-ngsi:
        type: Property
    embarkationStatus:
      type: boolean
      description: Whether the vehicle (e.g. public transport, truck) is under the embarkation process (s4auto:EmbarkationStatus).
      x-ngsi:
        type: Property
    exteriorLights:
      type: object
      properties:
        lowBeamHeadlightsOn:
          type: boolean
          description: s4auto:ExteriorLights_lowBeamHeadlightsOn
        highBeamHeadlightsOn:
          type: boolean
          description: s4auto:ExteriorLights_highBeamHeadlightsOn
        leftTurnSignalOn:
          type: boolean
          description: s4auto:ExteriorLights_leftTurnSignalOn
        rightTurnSignalOn:
          type: boolean
          description: s4auto:ExteriorLights_rightTurnSignalOn
        daytimeRunningLightsOn:
          type: boolean
          description: s4auto:ExteriorLights_daytimeRunningLightsOn
        reverseLightOn:
          type: boolean
          description: s4auto:ExteriorLights_reverseLightOn
        fogLightOn:
          type: boolean
          description: s4auto:ExteriorLights_fogLightOn
        parkingLightsOn:
          type: boolean
          description: s4auto:ExteriorLights_parkingLightsOn
      description: Status of the exterior light switches of the vehicle (s4auto:ExteriorLights). TRUE indicates the corresponding switch is on; it does not indicate whether the lamp is alight.
      x-ngsi:
        type: Property
    vehicleRole:
      type: string
      enum:
      - default
      - publicTransport
      - specialTransport
      - dangerousGoods
      - roadWork
      - rescue
      - emergency
      - safetyCar
      - agriculture
      - commercial
      - military
      - roadOperator
      - taxi
      description: Role played by the vehicle at a point in time (s4auto:VehicleRole).
      x-ngsi:
        type: Property
    vehicleAcceleration:
      type: string
      enum:
      - accelerate
      - decelerate
      description: Whether the vehicle's horizontal speed is increasing or decreasing (s4auto:VehicleAcceleration).
      x-ngsi:
        type: Property
    turningDirection:
      type: string
      enum:
      - left
      - right
      description: Direction in which the vehicle is turning (s4auto:TurningDirection).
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
      description: Ordered list of waypoints forming the vehicle's planned itinerary (s4auto:ItineraryPath, composed of s4auto:Position values).
      x-ngsi:
        type: Property
    stabilityLossProbability:
      type: integer
      description: Estimated probability of loss of stability, 0 (stable) to 50 (total loss of stability); 63 means unavailable (s4auto:StabilityLossProbability).
      x-ngsi:
        type: Property
    steeringWheelAngle:
      type: number
      description: Steering wheel angle of the vehicle, in the ISO 8855 vehicle coordinate system, in degrees (s4auto:SteeringWheelAngle).
      x-ngsi:
        type: Property
    vehicleAutomationLevel:
      type: integer
      enum:
      - 0
      - 1
      - 2
      - 3
      - 4
      - 5
      description: 'SAE J3016 driving automation level: 0 (no automation) to 5 (full automation) (s4auto:VehicleAutomationLevel).'
      x-ngsi:
        type: Property
    vehicleEnvironment:
      type: object
      properties:
        airHumidity:
          type: number
          description: Air humidity, in % (s4auto:AirHumidity).
        barometricPressure:
          type: number
          description: Uncompensated atmospheric pressure, in Pa (s4auto:BarometricPressure).
        precipitationIntensity:
          type: number
          description: Total rainfall during one hour per square metre, in mm/h (s4auto:PrecipitationIntensity).
        temperature:
          type: number
          description: Air temperature around the vehicle, in degrees Celsius (s4auto:Temperature).
      description: Entities and conditions present in the area around the vehicle (s4auto:VehicleEnvironment).
      x-ngsi:
        type: Property
    platoonRole:
      type: string
      enum:
      - leader
      - follower
      - readyForLeading
      - trailing
      - unknown
      description: Role the vehicle assumes in a platoon (s4auto:PlatoonRole).
      x-ngsi:
        type: Property
    platoonAutomationLevel:
      type: string
      enum:
      - levelA
      - levelB
      - levelC
      description: Level of automation of the vehicle while platooning, per the ENSEMBLE project (s4auto:PlatoonAutomationLevel).
      x-ngsi:
        type: Property
    platoonVehicleState:
      type: string
      enum:
      - standalone
      - searching
      - forming
      - engaging
      - platooning
      - disengaging
      - unknown
      description: State of the vehicle with respect to platooning (s4auto:PlatoonVehicleState).
      x-ngsi:
        type: Property
    platoonPosition:
      type: integer
      description: Index of the vehicle in its platoon, starting from 0 (leader) up to N (trailing vehicle) (s4auto:PlatoonPosition).
      x-ngsi:
        type: Property
    vehicleParkingState:
      type: string
      enum:
      - parked
      - parking
      - drivingToParkingSpot
      - drivingToPickUpSpot
      - atDropOffSpot
      - atPickUpSpot
      - charging
      description: State related to the parking phases of the vehicle (s4auto:VehicleParkingState).
      x-ngsi:
        type: Property
    platoon:
      type: string
      format: uri
      description: The Platoon this vehicle is currently a member of, if any (inverse of s4auto:Platoon saref:consistsOf Vehicle).
      x-ngsi:
        type: Relationship
    trailer:
      type: array
      items:
        type: string
        format: uri
      description: The Trailer(s) attached to this vehicle (s4auto:Vehicle saref:consistsOf Trailer).
      x-ngsi:
        type: Relationship
    dangerousGoods:
      type: array
      items:
        type: string
        format: uri
      description: The kind(s) of DangerousGoods carried by this vehicle, if any (s4auto:Vehicle saref:consistsOf DangerousGoods).
      x-ngsi:
        type: Relationship
  type: object
  description: 'Self-propelled transport device, along with any attachments (e.g. trailers), that is a legal user of the transportation network (s4auto:Vehicle, subclass of s4auto:TrafficParticipant; Source: ISO/TS 19091:2019). Examples of vehicle kinds are car, truck, public transport and two-wheeler. The main IoT device considered in the vehicle is the s4auto:OnBoardUnit (see AutomotiveDevice).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AUTO,Transportation,ConnectedAndAutomatedVehicles,ITS
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/Vehicle/schema.json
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

#### Vehicle NGSI-v2 key-values Example

Here is an example of a Vehicle in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:example001",
  "type": "Vehicle",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.1734,
      41.3851
    ]
  },
  "heading": 87.5,
  "speed": 13.9,
  "acceleration": 0.2,
  "yawRate": 0.5,
  "curvature": 0.0,
  "vehicleKind": "passengerCar",
  "vehicleIdentification": {
    "wmiNumber": "WVW",
    "vds": "ZZZ1KBAC"
  },
  "vehicleHeight": 1.5,
  "vehicleLength": 4.3,
  "vehicleWidth": 1.8,
  "vehicleMass": 1350,
  "wheelBase": 2.6,
  "turningRadius": 5.3,
  "numberOfOccupants": 2,
  "driveDirection": "forward",
  "embarkationStatus": false,
  "exteriorLights": {
    "lowBeamHeadlightsOn": true,
    "highBeamHeadlightsOn": false,
    "leftTurnSignalOn": false,
    "rightTurnSignalOn": false,
    "daytimeRunningLightsOn": true,
    "reverseLightOn": false,
    "fogLightOn": false,
    "parkingLightsOn": false
  },
  "vehicleRole": "default",
  "vehicleAcceleration": "accelerate",
  "turningDirection": "right",
  "stabilityLossProbability": 0,
  "steeringWheelAngle": 3.2,
  "vehicleAutomationLevel": 2,
  "vehicleEnvironment": {
    "airHumidity": 62.0,
    "barometricPressure": 101300,
    "precipitationIntensity": 0.0,
    "temperature": 18.5
  },
  "platoonVehicleState": "standalone",
  "vehicleParkingState": "parked"
}
```

</details>

#### Vehicle NGSI-v2 normalized Example

Here is an example of a Vehicle in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:example001",
  "type": "Vehicle",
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
    "value": 13.9
  },
  "acceleration": {
    "type": "Number",
    "value": 0.2
  },
  "yawRate": {
    "type": "Number",
    "value": 0.5
  },
  "curvature": {
    "type": "Number",
    "value": 0.0
  },
  "vehicleKind": {
    "type": "Text",
    "value": "passengerCar"
  },
  "vehicleIdentification": {
    "type": "StructuredValue",
    "value": {
      "wmiNumber": "WVW",
      "vds": "ZZZ1KBAC"
    }
  },
  "vehicleHeight": {
    "type": "Number",
    "value": 1.5
  },
  "vehicleLength": {
    "type": "Number",
    "value": 4.3
  },
  "vehicleWidth": {
    "type": "Number",
    "value": 1.8
  },
  "vehicleMass": {
    "type": "Number",
    "value": 1350
  },
  "wheelBase": {
    "type": "Number",
    "value": 2.6
  },
  "turningRadius": {
    "type": "Number",
    "value": 5.3
  },
  "numberOfOccupants": {
    "type": "Number",
    "value": 2
  },
  "driveDirection": {
    "type": "Text",
    "value": "forward"
  },
  "embarkationStatus": {
    "type": "Boolean",
    "value": false
  },
  "exteriorLights": {
    "type": "StructuredValue",
    "value": {
      "lowBeamHeadlightsOn": true,
      "highBeamHeadlightsOn": false,
      "leftTurnSignalOn": false,
      "rightTurnSignalOn": false,
      "daytimeRunningLightsOn": true,
      "reverseLightOn": false,
      "fogLightOn": false,
      "parkingLightsOn": false
    }
  },
  "vehicleRole": {
    "type": "Text",
    "value": "default"
  },
  "vehicleAcceleration": {
    "type": "Text",
    "value": "accelerate"
  },
  "turningDirection": {
    "type": "Text",
    "value": "right"
  },
  "stabilityLossProbability": {
    "type": "Number",
    "value": 0
  },
  "steeringWheelAngle": {
    "type": "Number",
    "value": 3.2
  },
  "vehicleAutomationLevel": {
    "type": "Number",
    "value": 2
  },
  "vehicleEnvironment": {
    "type": "StructuredValue",
    "value": {
      "airHumidity": 62.0,
      "barometricPressure": 101300,
      "precipitationIntensity": 0.0,
      "temperature": 18.5
    }
  },
  "platoonVehicleState": {
    "type": "Text",
    "value": "standalone"
  },
  "vehicleParkingState": {
    "type": "Text",
    "value": "parked"
  }
}
```

</details>

#### Vehicle NGSI-LD key-values Example

Here is an example of a Vehicle in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:example001",
  "type": "Vehicle",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.1734,
      41.3851
    ]
  },
  "heading": 87.5,
  "speed": 13.9,
  "acceleration": 0.2,
  "yawRate": 0.5,
  "curvature": 0.0,
  "vehicleKind": "passengerCar",
  "vehicleIdentification": {
    "wmiNumber": "WVW",
    "vds": "ZZZ1KBAC"
  },
  "vehicleHeight": 1.5,
  "vehicleLength": 4.3,
  "vehicleWidth": 1.8,
  "vehicleMass": 1350,
  "wheelBase": 2.6,
  "turningRadius": 5.3,
  "numberOfOccupants": 2,
  "driveDirection": "forward",
  "embarkationStatus": false,
  "exteriorLights": {
    "lowBeamHeadlightsOn": true,
    "highBeamHeadlightsOn": false,
    "leftTurnSignalOn": false,
    "rightTurnSignalOn": false,
    "daytimeRunningLightsOn": true,
    "reverseLightOn": false,
    "fogLightOn": false,
    "parkingLightsOn": false
  },
  "vehicleRole": "default",
  "vehicleAcceleration": "accelerate",
  "turningDirection": "right",
  "stabilityLossProbability": 0,
  "steeringWheelAngle": 3.2,
  "vehicleAutomationLevel": 2,
  "vehicleEnvironment": {
    "airHumidity": 62.0,
    "barometricPressure": 101300,
    "precipitationIntensity": 0.0,
    "temperature": 18.5
  },
  "platoonVehicleState": "standalone",
  "vehicleParkingState": "parked",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/Vehicle/context.jsonld"
  ]
}
```

</details>

#### Vehicle NGSI-LD normalized Example

Here is an example of a Vehicle in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:example001",
  "type": "Vehicle",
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
    "value": 13.9
  },
  "acceleration": {
    "type": "Property",
    "value": 0.2
  },
  "yawRate": {
    "type": "Property",
    "value": 0.5
  },
  "curvature": {
    "type": "Property",
    "value": 0.0
  },
  "vehicleKind": {
    "type": "Property",
    "value": "passengerCar"
  },
  "vehicleIdentification": {
    "type": "Property",
    "value": {
      "wmiNumber": "WVW",
      "vds": "ZZZ1KBAC"
    }
  },
  "vehicleHeight": {
    "type": "Property",
    "value": 1.5
  },
  "vehicleLength": {
    "type": "Property",
    "value": 4.3
  },
  "vehicleWidth": {
    "type": "Property",
    "value": 1.8
  },
  "vehicleMass": {
    "type": "Property",
    "value": 1350
  },
  "wheelBase": {
    "type": "Property",
    "value": 2.6
  },
  "turningRadius": {
    "type": "Property",
    "value": 5.3
  },
  "numberOfOccupants": {
    "type": "Property",
    "value": 2
  },
  "driveDirection": {
    "type": "Property",
    "value": "forward"
  },
  "embarkationStatus": {
    "type": "Property",
    "value": false
  },
  "exteriorLights": {
    "type": "Property",
    "value": {
      "lowBeamHeadlightsOn": true,
      "highBeamHeadlightsOn": false,
      "leftTurnSignalOn": false,
      "rightTurnSignalOn": false,
      "daytimeRunningLightsOn": true,
      "reverseLightOn": false,
      "fogLightOn": false,
      "parkingLightsOn": false
    }
  },
  "vehicleRole": {
    "type": "Property",
    "value": "default"
  },
  "vehicleAcceleration": {
    "type": "Property",
    "value": "accelerate"
  },
  "turningDirection": {
    "type": "Property",
    "value": "right"
  },
  "stabilityLossProbability": {
    "type": "Property",
    "value": 0
  },
  "steeringWheelAngle": {
    "type": "Property",
    "value": 3.2
  },
  "vehicleAutomationLevel": {
    "type": "Property",
    "value": 2
  },
  "vehicleEnvironment": {
    "type": "Property",
    "value": {
      "airHumidity": 62.0,
      "barometricPressure": 101300,
      "precipitationIntensity": 0.0,
      "temperature": 18.5
    }
  },
  "platoonVehicleState": {
    "type": "Property",
    "value": "standalone"
  },
  "vehicleParkingState": {
    "type": "Property",
    "value": "parked"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/Vehicle/context.jsonld"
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

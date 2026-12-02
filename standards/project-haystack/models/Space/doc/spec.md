<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Space
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/AFL-3.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Space is a three-dimensional volume in the built environment. See the Haystack 'Spaces' chapter chapter. (Project Haystack 4.0.0 entity 'space', Xeto spec ph::Space. Tag names verbatim; marker tags in hasTag.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Stands for the Haystack 'id' Ref tag.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Space'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasTag[array]`: The marker tags of the entity, verbatim Haystack tag names, as Haystack's own RDF export encodes markers (ph:hasTag). Must contain 'space'. It carries the entity subtype markers (e.g. dataCenter, floor, room), the options chosen for Haystack choices and any other marker such as his, cur, writable or hvac. Values expand to the Haystack def IRIs in JSON-LD. Documentation: https://project-haystack.org/doc/docHaystack/Rdf#instances. Model: [https://project-haystack.org/def/ph/4.0.0#hasTag](https://project-haystack.org/def/ph/4.0.0#hasTag)
- `dis[string]`: Display name for an entity. See the Haystack 'Ontology' chapter chapter. Documentation: https://project-haystack.org/doc/lib-ph/dis. Model: [https://project-haystack.org/def/ph/4.0.0#dis](https://project-haystack.org/def/ph/4.0.0#dis)
- `area[number]`: Area of a shape or floor space. (Haystack Numbers carry their own unit; prefUnit ft², m². Smart Data Models fixes the SI unit.) Documentation: https://project-haystack.org/doc/lib-phIoT/area. Model: [https://project-haystack.org/def/phIoT/4.0.0#area](https://project-haystack.org/def/phIoT/4.0.0#area)
- `floorNum[integer]`: Unitless integer indicating the floor's distance from ground level. The ground floor is always defined as zero. Additional floors above ground are numbered 1, 2, 3, etc. Subterranean floors are numbered -1, -2, -3, etc. This convention is consistent with how most European buildings number floors. In North America its common to label the ground floor as the first floor; however Haystack requires the ground level to be assigned a floorNum of 0. Applies to space entities of type floor. Documentation: https://project-haystack.org/doc/lib-phIoT/floorNum. Model: [https://project-haystack.org/def/phIoT/4.0.0#floorNum](https://project-haystack.org/def/phIoT/4.0.0#floorNum)
- `siteRef[uri]`: Reference to site which contains the entity. Points to a Site entity. Documentation: https://project-haystack.org/doc/lib-phIoT/siteRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#siteRef](https://project-haystack.org/def/phIoT/4.0.0#siteRef)
- `spaceRef[uri]`: Reference to space which contains this entity. Points to a Space entity. Documentation: https://project-haystack.org/doc/lib-phIoT/spaceRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#spaceRef](https://project-haystack.org/def/phIoT/4.0.0#spaceRef)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasTag`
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
Space:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity. Stands for the Haystack 'id' Ref tag.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Space
      description: NGSI-LD Entity type. It must be equal to 'Space'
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
      description: A sequence of characters giving the original source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    hasTag:
      type: array
      minItems: 1
      uniqueItems: true
      items:
        type: string
        enum:
        - absorption
        - ac
        - accumulate
        - active
        - actuator
        - ahu
        - air
        - airCooling
        - airHandlingEquip
        - airQuality
        - airQualityZonePoints
        - airTerminalUnit
        - alarm
        - angle
        - apparent
        - ates
        - atesClosedLoop
        - atesDoublet
        - atesDoubletPaired
        - atesMono
        - atesUnidirectional
        - atmospheric
        - avg
        - bacnet
        - barometric
        - battery
        - biomass
        - biomassHeating
        - blowdown
        - bluetooth
        - boiler
        - branchSelector
        - bypass
        - cable
        - cav
        - centrifugal
        - ch2o
        - ch4
        - chilled
        - chilledBeam
        - chilledBeamZone
        - chilledWaterCooling
        - chiller
        - circ
        - circuit
        - cloudage
        - cmd
        - co
        - co2
        - co2e
        - coal
        - coalHeating
        - coap
        - coil
        - cold
        - coldDeck
        - compressor
        - computed
        - computedFromReciprocal
        - computedModel
        - computer
        - concentration
        - condensate
        - condenser
        - condenserClosedLoop
        - condenserCooling
        - condenserOpenLoop
        - conditioning
        - conduit
        - constantAirVolume
        - controller
        - controls
        - cool
        - cooling
        - coolingCoil
        - coolingOnly
        - coolingTower
        - crac
        - cur
        - current
        - dali
        - damper
        - dataCenter
        - daytime
        - dc
        - deadband
        - delta
        - demand
        - deprecated
        - design
        - dessicantDehumidifier
        - device
        - dewPoint
        - diesel
        - direction
        - directZone
        - discharge
        - dispenser
        - diverting
        - doas
        - docAssociations
        - docTaxonomy
        - domestic
        - dualDuct
        - duct
        - ductArea
        - dxCooling
        - dxHeating
        - economizer
        - economizing
        - effective
        - efficiency
        - elec
        - elecHeating
        - elevator
        - emission
        - enable
        - energy
        - entering
        - enthalpy
        - entity
        - equip
        - escalator
        - evaporator
        - evse
        - evseSession
        - exhaust
        - export
        - extraction
        - faceBypass
        - fan
        - fanPowered
        - fcu
        - feelsLike
        - filter
        - floor
        - flow
        - flowInverter
        - flue
        - fluid
        - flux
        - freezeStat
        - freq
        - ftp
        - fuelOil
        - fuelOilHeating
        - fumeHood
        - gas
        - gasoline
        - geoPlace
        - ground
        - haystack
        - header
        - heat
        - heatExchanger
        - heating
        - heatingCoil
        - heatingOnly
        - heatPump
        - heatRecovery
        - heatWheel
        - hfc
        - his
        - hisTotalized
        - hot
        - hotDeck
        - hotWaterHeating
        - http
        - humidifier
        - humidity
        - hvac
        - hvacMode
        - hvacZonePoints
        - ice
        - illuminance
        - imap
        - imbalance
        - import
        - indoorUnit
        - infiltration
        - inlet
        - input
        - intensity
        - irradiance
        - isolation
        - knx
        - laptop
        - leaving
        - level
        - light
        - lighting
        - lightingZonePoints
        - lineAvg
        - liquid
        - load
        - luminaire
        - luminance
        - luminous
        - magnitude
        - makeup
        - mandatory
        - marker
        - mau
        - max
        - mech
        - meter
        - min
        - mixed
        - mixing
        - ml
        - mlModel
        - mlVar
        - mobile
        - modbus
        - motor
        - movingWalkway
        - mqtt
        - multiZone
        - n2o
        - naturalGas
        - naturalGasHeating
        - net
        - network
        - networking
        - neutral
        - neutralDeck
        - nf3
        - nh3
        - no2
        - nodoc
        - noSideEffects
        - nosrc
        - notInherited
        - o2
        - o3
        - obix
        - occ
        - occupancy
        - occupants
        - occupied
        - openEnum
        - outdoorUnit
        - output
        - outside
        - panel
        - parallel
        - perimeterHeat
        - pf
        - pfc
        - pfDisplacement
        - pfDistortion
        - pfIec
        - pfIeee
        - pfTrue
        - phaseAvg
        - phenomenon
        - phone
        - pipe
        - plant
        - pm01
        - pm10
        - pm25
        - point
        - pointGroup
        - pop3
        - port
        - power
        - powerConverter
        - precipitation
        - pressure
        - pressureDependent
        - pressureIndependent
        - primaryLoop
        - process
        - propane
        - propaneHeating
        - protocol
        - pump
        - purge
        - quality
        - quantity
        - rack
        - radiantEquip
        - radiantFloor
        - radiator
        - rated
        - reactive
        - reciprocal
        - refrig
        - reheat
        - return
        - roof
        - room
        - rotaryScrew
        - router
        - rtu
        - run
        - secondaryLoop
        - sensor
        - series
        - server
        - serviceFactor
        - sf6
        - sim
        - simBaseline
        - simModel
        - simOperation
        - simOptimum
        - singleDuct
        - singlePhase
        - site
        - siteMeter
        - smtp
        - snmp
        - solar
        - solid
        - sox
        - sp
        - space
        - speed
        - splitPhase
        - standby
        - stateOfCharge
        - steam
        - steamHeating
        - submeter
        - substance
        - subterranean
        - switch
        - synthetic
        - syntheticModel
        - system
        - tablet
        - tank
        - temp
        - tertiaryLoop
        - thd
        - thermal
        - thermostat
        - threePhase
        - total
        - transient
        - transitive
        - tripleDuct
        - tvoc
        - twoPhase
        - unitVent
        - unocc
        - ups
        - valve
        - variableAirVolume
        - vav
        - vavZone
        - velocity
        - ventilation
        - verticalTransport
        - vfd
        - visibility
        - volt
        - volume
        - vrf
        - warm
        - water
        - waterCooling
        - weather
        - weatherCond
        - weatherStation
        - well
        - wetBulb
        - wind
        - wire
        - writable
        - zigbee
        - zone
        - zwave
        description: Haystack marker tags (non-conjunct marker defs of Haystack 4.0.0).
      contains:
        const: space
      description: 'The marker tags of the entity, verbatim Haystack tag names, as Haystack''s own RDF export encodes markers (ph:hasTag). Must contain ''space''. It carries the entity subtype markers (e.g. dataCenter, floor, room), the options chosen for Haystack choices and any other marker such as his, cur, writable or hvac. Values expand to the Haystack def IRIs in JSON-LD. Documentation: https://project-haystack.org/doc/docHaystack/Rdf#instances'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#hasTag
    dis:
      type: string
      description: 'Display name for an entity. See the Haystack ''Ontology'' chapter chapter. Documentation: https://project-haystack.org/doc/lib-ph/dis'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#dis
    area:
      type: number
      description: 'Area of a shape or floor space. (Haystack Numbers carry their own unit; prefUnit ft², m². Smart Data Models fixes the SI unit.) Documentation: https://project-haystack.org/doc/lib-phIoT/area'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#area
        units: m²
    floorNum:
      type: integer
      description: 'Unitless integer indicating the floor''s distance from ground level. The ground floor is always defined as zero. Additional floors above ground are numbered 1, 2, 3, etc. Subterranean floors are numbered -1, -2, -3, etc. This convention is consistent with how most European buildings number floors. In North America its common to label the ground floor as the first floor; however Haystack requires the ground level to be assigned a floorNum of 0. Applies to space entities of type floor. Documentation: https://project-haystack.org/doc/lib-phIoT/floorNum'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#floorNum
    siteRef:
      type: string
      format: uri
      description: 'Reference to site which contains the entity. Points to a Site entity. Documentation: https://project-haystack.org/doc/lib-phIoT/siteRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#siteRef
    spaceRef:
      type: string
      format: uri
      description: 'Reference to space which contains this entity. Points to a Space entity. Documentation: https://project-haystack.org/doc/lib-phIoT/spaceRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#spaceRef
  type: object
  description: Space is a three-dimensional volume in the built environment. See the Haystack 'Spaces' chapter chapter. (Project Haystack 4.0.0 entity 'space', Xeto spec ph::Space. Tag names verbatim; marker tags in hasTag.)
  required:
  - id
  - type
  - hasTag
  x-version: 0.0.1
  x-model-tags: ProjectHaystack,Haystack4,SmartBuildings,BuildingAutomation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Space/schema.json
  x-license-url: https://spdx.org/licenses/AFL-3.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Space NGSI-v2 key-values Example

Here is an example of a Space in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Space:bravo-b-0135",
  "type": "Space",
  "hasTag": [
    "space"
  ],
  "dis": "Bravo RTUs",
  "siteRef": "urn:ngsi-ld:Site:bravo-b-0000",
  "source": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-0135), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out; Bravo uses this space to group its rooftop units."
}
```

</details>

#### Space NGSI-v2 normalized Example

Here is an example of a Space in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Space:bravo-b-0135",
  "type": "Space",
  "hasTag": {
    "type": "StructuredValue",
    "value": [
      "space"
    ]
  },
  "dis": {
    "type": "Text",
    "value": "Bravo RTUs"
  },
  "siteRef": {
    "type": "URL",
    "value": "urn:ngsi-ld:Site:bravo-b-0000"
  },
  "source": {
    "type": "Text",
    "value": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-0135), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out; Bravo uses this space to group its rooftop units."
  }
}
```

</details>

#### Space NGSI-LD key-values Example

Here is an example of a Space in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Space:bravo-b-0135",
  "type": "Space",
  "hasTag": [
    "space"
  ],
  "dis": "Bravo RTUs",
  "siteRef": "urn:ngsi-ld:Site:bravo-b-0000",
  "source": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-0135), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out; Bravo uses this space to group its rooftop units.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Space/context.jsonld"
  ]
}
```

</details>

#### Space NGSI-LD normalized Example

Here is an example of a Space in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Space:bravo-b-0135",
  "type": "Space",
  "hasTag": {
    "type": "Property",
    "value": [
      "space"
    ]
  },
  "dis": {
    "type": "Property",
    "value": "Bravo RTUs"
  },
  "siteRef": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Site:bravo-b-0000"
  },
  "source": {
    "type": "Property",
    "value": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-0135), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out; Bravo uses this space to group its rooftop units."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Space/context.jsonld"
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

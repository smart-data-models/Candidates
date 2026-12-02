<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Device
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/AFL-3.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Microprocessor based hardware device. This is the general term for all computers, mobile phones, controllers, and I/O modules. See the Haystack 'Devices' chapter chapter. (Project Haystack 4.0.0 entity 'device', Xeto spec ph::Device. Tag names verbatim; marker tags in hasTag.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Stands for the Haystack 'id' Ref tag.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Device'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasTag[array]`: The marker tags of the entity, verbatim Haystack tag names, as Haystack's own RDF export encodes markers (ph:hasTag). Must contain 'device'. It carries the entity subtype markers (e.g. computer, controller, phone, tablet), the options chosen for Haystack choices and any other marker such as his, cur, writable or hvac. Values expand to the Haystack def IRIs in JSON-LD. Documentation: https://project-haystack.org/doc/docHaystack/Rdf#instances. Model: [https://project-haystack.org/def/ph/4.0.0#hasTag](https://project-haystack.org/def/ph/4.0.0#hasTag)
- `dis[string]`: Display name for an entity. See the Haystack 'Ontology' chapter chapter. Documentation: https://project-haystack.org/doc/lib-ph/dis. Model: [https://project-haystack.org/def/ph/4.0.0#dis](https://project-haystack.org/def/ph/4.0.0#dis)
- `equipRef[uri]`: Reference to equip which contains this entity. Points to the Equip that a controller device controls. Applies to device entities of type controller. Documentation: https://project-haystack.org/doc/lib-phIoT/equipRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#equipRef](https://project-haystack.org/def/phIoT/4.0.0#equipRef)
- `networkRef[uri]`: Associates a device which communicates on specific a network. Points to a Network entity. Haystack declares no tagOn for networkRef; the Devices chapter uses it on devices. Documentation: https://project-haystack.org/doc/lib-phIct/networkRef. Model: [https://project-haystack.org/def/phIct/4.0.0#networkRef](https://project-haystack.org/def/phIct/4.0.0#networkRef)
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
Device:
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
      - Device
      description: NGSI-LD Entity type. It must be equal to 'Device'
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
        const: device
      description: 'The marker tags of the entity, verbatim Haystack tag names, as Haystack''s own RDF export encodes markers (ph:hasTag). Must contain ''device''. It carries the entity subtype markers (e.g. computer, controller, phone, tablet), the options chosen for Haystack choices and any other marker such as his, cur, writable or hvac. Values expand to the Haystack def IRIs in JSON-LD. Documentation: https://project-haystack.org/doc/docHaystack/Rdf#instances'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#hasTag
    dis:
      type: string
      description: 'Display name for an entity. See the Haystack ''Ontology'' chapter chapter. Documentation: https://project-haystack.org/doc/lib-ph/dis'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#dis
    equipRef:
      type: string
      format: uri
      description: 'Reference to equip which contains this entity. Points to the Equip that a controller device controls. Applies to device entities of type controller. Documentation: https://project-haystack.org/doc/lib-phIoT/equipRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#equipRef
    networkRef:
      type: string
      format: uri
      description: 'Associates a device which communicates on specific a network. Points to a Network entity. Haystack declares no tagOn for networkRef; the Devices chapter uses it on devices. Documentation: https://project-haystack.org/doc/lib-phIct/networkRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIct/4.0.0#networkRef
  type: object
  description: Microprocessor based hardware device. This is the general term for all computers, mobile phones, controllers, and I/O modules. See the Haystack 'Devices' chapter chapter. (Project Haystack 4.0.0 entity 'device', Xeto spec ph::Device. Tag names verbatim; marker tags in hasTag.)
  required:
  - id
  - type
  - hasTag
  x-version: 0.0.1
  x-model-tags: ProjectHaystack,Haystack4,SmartBuildings,BuildingAutomation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Device/schema.json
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

#### Device NGSI-v2 key-values Example

Here is an example of a Device in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:bravo-rtu-1-controller",
  "type": "Device",
  "dis": "Bravo RTU-1 controller",
  "hasTag": [
    "controller",
    "device"
  ],
  "equipRef": "urn:ngsi-ld:Equip:bravo-b-00ac",
  "networkRef": "urn:ngsi-ld:Network:bravo-bacnet-1",
  "source": "Synthetic example (Bravo has no device records): fictitious entity linked to the real Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, AFL-3.0)."
}
```

</details>

#### Device NGSI-v2 normalized Example

Here is an example of a Device in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:bravo-rtu-1-controller",
  "type": "Device",
  "dis": {
    "type": "Text",
    "value": "Bravo RTU-1 controller"
  },
  "hasTag": {
    "type": "StructuredValue",
    "value": [
      "controller",
      "device"
    ]
  },
  "equipRef": {
    "type": "URL",
    "value": "urn:ngsi-ld:Equip:bravo-b-00ac"
  },
  "networkRef": {
    "type": "URL",
    "value": "urn:ngsi-ld:Network:bravo-bacnet-1"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (Bravo has no device records): fictitious entity linked to the real Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, AFL-3.0)."
  }
}
```

</details>

#### Device NGSI-LD key-values Example

Here is an example of a Device in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:bravo-rtu-1-controller",
  "type": "Device",
  "dis": "Bravo RTU-1 controller",
  "hasTag": [
    "controller",
    "device"
  ],
  "equipRef": "urn:ngsi-ld:Equip:bravo-b-00ac",
  "networkRef": "urn:ngsi-ld:Network:bravo-bacnet-1",
  "source": "Synthetic example (Bravo has no device records): fictitious entity linked to the real Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, AFL-3.0).",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Device/context.jsonld"
  ]
}
```

</details>

#### Device NGSI-LD normalized Example

Here is an example of a Device in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:bravo-rtu-1-controller",
  "type": "Device",
  "dis": {
    "type": "Property",
    "value": "Bravo RTU-1 controller"
  },
  "hasTag": {
    "type": "Property",
    "value": [
      "controller",
      "device"
    ]
  },
  "equipRef": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Equip:bravo-b-00ac"
  },
  "networkRef": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Network:bravo-bacnet-1"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (Bravo has no device records): fictitious entity linked to the real Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, AFL-3.0)."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Device/context.jsonld"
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

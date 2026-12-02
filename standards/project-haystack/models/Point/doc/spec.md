<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Point
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/AFL-3.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Data point such as a sensor or actuator. See the Haystack 'Points' chapter chapter. (Project Haystack 4.0.0 entity 'point', Xeto spec ph::Point. Tag names verbatim; marker tags in hasTag.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Stands for the Haystack 'id' Ref tag.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Point'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasTag[array]`: The marker tags of the entity, verbatim Haystack tag names, as Haystack's own RDF export encodes markers (ph:hasTag). Must contain 'point'. It carries the entity subtype markers (e.g. point), the options chosen for Haystack choices and any other marker such as his, cur, writable or hvac. Values expand to the Haystack def IRIs in JSON-LD. Documentation: https://project-haystack.org/doc/docHaystack/Rdf#instances. Marker tags that Haystack declares on point: cur, his, hisTotalized, writable. Model: [https://project-haystack.org/def/ph/4.0.0#hasTag](https://project-haystack.org/def/ph/4.0.0#hasTag)
- `dis[string]`: Display name for an entity. See the Haystack 'Ontology' chapter chapter. Documentation: https://project-haystack.org/doc/lib-ph/dis. Model: [https://project-haystack.org/def/ph/4.0.0#dis](https://project-haystack.org/def/ph/4.0.0#dis)
- `curErr[string]`: Error description when 'curStatus' indicates error condition. Applies to point entities of type cur-point. Documentation: https://project-haystack.org/doc/lib-phIoT/curErr. Model: [https://project-haystack.org/def/phIoT/4.0.0#curErr](https://project-haystack.org/def/phIoT/4.0.0#curErr)
- `curStatus[string]`: Status of point's current value reading. The 'curVal' is only available when curStatus is ok or stale. However a stale value should be used with caution since the local system does not have a fresh value. It is recommended that the 'curVal' tag is removed from a point when the curStatus is not ok nor stale. Values: ok: all is okay; stale: the point's curVal is not fresh data; fault: a configuration or hardware problem - see `curErr`; down: a communication or network problem - see `curErr`; disabled: manual disable of the point or connector; unknown: we don't know anything (usually boot state); remoteFault: point in remote system is fault; remoteDown: point in remote system is down; remoteDisabled: point in remote system is disabled; remoteUnknown: point in remote system is unknown. Applies to point entities of type cur-point. Documentation: https://project-haystack.org/doc/lib-phIoT/curStatus. Model: [https://project-haystack.org/def/phIoT/4.0.0#curStatus](https://project-haystack.org/def/phIoT/4.0.0#curStatus)
- `curVal[*]`: Current value of a point. The current value is only available when the 'curStatus' is ok or stale. Number values are in the point's 'unit'. Applies to point entities of type cur-point. Documentation: https://project-haystack.org/doc/lib-phIoT/curVal. Model: [https://project-haystack.org/def/phIoT/4.0.0#curVal](https://project-haystack.org/def/phIoT/4.0.0#curVal)
- `enum[string]`: Defines an eumeration of string key names. The range may also be applied to format a Bool ordered as false,true. The value of this tag may be formatted in one of five ways: - dict of dicts keyed by name and Dict values for meta such as 'doc' tag - comma separated names on one line - names separated by a \n newline character - markdown unordered list formatted as a series of - name: description\n - ref to a Xeto 'sys::Enum' spec Enum names should follow valid tag naming rules (start with lowercase ASCII letter and contain only ASCII letters and numbers). However in cases where mapping directly to external enumerations enum names can contain arbitrary characters such as space. Here as a string of names separated by commas or newlines (the Haystack dict and Xeto-spec forms are not used). Documentation: https://project-haystack.org/doc/lib-ph/enum. Model: [https://project-haystack.org/def/ph/4.0.0#enum](https://project-haystack.org/def/ph/4.0.0#enum)
- `equipRef[uri]`: Reference to equip which contains this entity. Points to a Equip entity. Documentation: https://project-haystack.org/doc/lib-phIoT/equipRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#equipRef](https://project-haystack.org/def/phIoT/4.0.0#equipRef)
- `hisErr[string]`: Error description when 'hisStatus' indicates error condition. Applies to point entities of type his-point. Documentation: https://project-haystack.org/doc/lib-phIoT/hisErr. Model: [https://project-haystack.org/def/phIoT/4.0.0#hisErr](https://project-haystack.org/def/phIoT/4.0.0#hisErr)
- `hisMode[string]`: Indicates the way that history data is collected for a point. Values: sampled: Data is sampled on a regular interval. The timestamp indicates exactly when the sample was taken, and we assume linear interpolation between samples.; cov: Data is logged when it changes. The means the timestamp indicates exactly when it changed (inclusive) and it remains that value until the next sample's timestamp (exclusive).; consumption: Integral data is sampled on a regular interval and logged at the *end* of the interval. The timestamp indicates the *end* of the interval. Therefore, the raw data is logged as start *exclusive*, end *inclusive*. This is mode is typical for consumption meters.. Applies to point entities of type his-point. Documentation: https://project-haystack.org/doc/lib-phIoT/hisMode. Model: [https://project-haystack.org/def/phIoT/4.0.0#hisMode](https://project-haystack.org/def/phIoT/4.0.0#hisMode)
- `hisStatus[string]`: Status of point's history collection or synchronization. Values: ok: last sync attempt was successful; fault: a configuration problem - see `hisErr`; down: a communication or network problem - see `hisErr`; disabled: manual disable of the point or parent connector; unknown: we don't know anything (usually boot state); pending: sync has been scheduled and is waiting to running; syncing: sync is currently running. Applies to point entities of type his-point. Documentation: https://project-haystack.org/doc/lib-phIoT/hisStatus. Model: [https://project-haystack.org/def/phIoT/4.0.0#hisStatus](https://project-haystack.org/def/phIoT/4.0.0#hisStatus)
- `kind[string]`: Kind name used to identity a value data type. Values: Marker: is-a label; Bool: true or false; NA: not available; Number: floating point with optional unit; Str: Unicode string; Uri: Universal resource identifier; Ref: reference to an entity; Date: an ISO 8601 date as year, month, day: 2011-06-07; Time: an ISO 8601 time as hour, minute, seconds: 09:51:27.354; DateTime: an ISO 8601 timestamp followed by timezone name; Coord: geographic coordinate in latitude/longitude formatted as C(lat,lng); XStr: extended string with type name; List: ordered sequence; Dict: key/value map; Grid: two dimensional tabular data collection. Documentation: https://project-haystack.org/doc/lib-ph/kind. Model: [https://project-haystack.org/def/ph/4.0.0#kind](https://project-haystack.org/def/ph/4.0.0#kind)
- `maxVal[number]`: Inclusive maximum for a numeric value. In the point's 'unit'. Documentation: https://project-haystack.org/doc/lib-ph/maxVal. Model: [https://project-haystack.org/def/ph/4.0.0#maxVal](https://project-haystack.org/def/ph/4.0.0#maxVal)
- `minVal[number]`: Inclusive minimum for a numeric value. In the point's 'unit'. Documentation: https://project-haystack.org/doc/lib-ph/minVal. Model: [https://project-haystack.org/def/ph/4.0.0#minVal](https://project-haystack.org/def/ph/4.0.0#minVal)
- `pointFunction[string]`: Classifies the point as a sensor, command, or setpoint. See the Haystack 'Points' chapter chapter. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Documentation: https://project-haystack.org/doc/lib-phIoT/pointFunction. Model: [https://project-haystack.org/def/phIoT/4.0.0#pointFunction](https://project-haystack.org/def/phIoT/4.0.0#pointFunction)
- `pointQuantity[string]`: Quantity the point senses or controls. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Documentation: https://project-haystack.org/doc/lib-phIoT/pointQuantity. Model: [https://project-haystack.org/def/phIoT/4.0.0#pointQuantity](https://project-haystack.org/def/phIoT/4.0.0#pointQuantity)
- `pointRef[uri]`: See the Haystack 'Synthetics' chapter chapter. Points to a Point entity. Applies to point entities of type sim-point. Documentation: https://project-haystack.org/doc/lib-phIoT/pointRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#pointRef](https://project-haystack.org/def/phIoT/4.0.0#pointRef)
- `pointSubject[string]`: What the point senses or controls. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Documentation: https://project-haystack.org/doc/lib-phIoT/pointSubject. Model: [https://project-haystack.org/def/phIoT/4.0.0#pointSubject](https://project-haystack.org/def/phIoT/4.0.0#pointSubject)
- `simScenario[string]`: See the Haystack 'Synthetics' chapter chapter. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to point entities of type sim-point. Documentation: https://project-haystack.org/doc/lib-phIoT/simScenario. Model: [https://project-haystack.org/def/phIoT/4.0.0#simScenario](https://project-haystack.org/def/phIoT/4.0.0#simScenario)
- `siteRef[uri]`: Reference to site which contains the entity. Points to a Site entity. Documentation: https://project-haystack.org/doc/lib-phIoT/siteRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#siteRef](https://project-haystack.org/def/phIoT/4.0.0#siteRef)
- `spaceRef[uri]`: Reference to space which contains this entity. Points to a Space entity. Documentation: https://project-haystack.org/doc/lib-phIoT/spaceRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#spaceRef](https://project-haystack.org/def/phIoT/4.0.0#spaceRef)
- `synthetic[string]`: Synthetic point with computed operational data. The computed data if classified as: - 'ml' for machine learning - 'sim' for simulation - 'computed' as catch all for other computations See the Haystack 'Synthetics' chapter chapter. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Documentation: https://project-haystack.org/doc/lib-phIoT/synthetic. Model: [https://project-haystack.org/def/phIoT/4.0.0#synthetic](https://project-haystack.org/def/phIoT/4.0.0#synthetic)
- `syntheticModelRef[uri]`: See the Haystack 'Synthetics' chapter chapter. Points to a Haystack 'syntheticModel' entity (not modelled in this candidate). Applies to point entities of type synthetic-point. Documentation: https://project-haystack.org/doc/lib-phIoT/syntheticModelRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#syntheticModelRef](https://project-haystack.org/def/phIoT/4.0.0#syntheticModelRef)
- `systemRef[uri]`: Reference to system. Points to a System entity. Documentation: https://project-haystack.org/doc/lib-phIoT/systemRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#systemRef](https://project-haystack.org/def/phIoT/4.0.0#systemRef)
- `tz[string]`: Timezone identifier from standard timezone database. Documentation: https://project-haystack.org/doc/lib-ph/tz. Model: [https://project-haystack.org/def/ph/4.0.0#tz](https://project-haystack.org/def/ph/4.0.0#tz)
- `unit[string]`: Unit identifier from standard unit database. Documentation: https://project-haystack.org/doc/lib-ph/unit. Model: [https://project-haystack.org/def/ph/4.0.0#unit](https://project-haystack.org/def/ph/4.0.0#unit)
- `weatherStationRef[uri]`: Reference to weather station for to use this entity. Points to a WeatherStation entity. Applies to point entities of type weather-point. Documentation: https://project-haystack.org/doc/lib-phIoT/weatherStationRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#weatherStationRef](https://project-haystack.org/def/phIoT/4.0.0#weatherStationRef)
- `writeErr[string]`: Error description when 'writeStatus' indicates error condition. Applies to point entities of type writable-point. Documentation: https://project-haystack.org/doc/lib-phIoT/writeErr. Model: [https://project-haystack.org/def/phIoT/4.0.0#writeErr](https://project-haystack.org/def/phIoT/4.0.0#writeErr)
- `writeLevel[integer]`: Current priority level for 'writeVal' as number between 1 and 17. The value 17 indicates the relinquish default value. Applies to point entities of type writable-point. Documentation: https://project-haystack.org/doc/lib-phIoT/writeLevel. Model: [https://project-haystack.org/def/phIoT/4.0.0#writeLevel](https://project-haystack.org/def/phIoT/4.0.0#writeLevel)
- `writeStatus[string]`: Current status of a writable point output. Values: unbound: writable point is not bound to any output; ok: last write was successful; down: connectivity/networking problem - see `writeErr`; fault: configuration or hardware error - see `writeErr`; disabled: manual disable of the point or connector; unknown: we don't know anything (typically boot state). Applies to point entities of type writable-point. Documentation: https://project-haystack.org/doc/lib-phIoT/writeStatus. Model: [https://project-haystack.org/def/phIoT/4.0.0#writeStatus](https://project-haystack.org/def/phIoT/4.0.0#writeStatus)
- `writeVal[*]`: Current desired value to write to output. This is the current winning value of the priority array indicated by 'writeLevel'. If this tag is missing then the winning value is null/auto. Number values are in the point's 'unit'. Applies to point entities of type writable-point. Documentation: https://project-haystack.org/doc/lib-phIoT/writeVal. Model: [https://project-haystack.org/def/phIoT/4.0.0#writeVal](https://project-haystack.org/def/phIoT/4.0.0#writeVal)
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
Point:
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
      - Point
      description: NGSI-LD Entity type. It must be equal to 'Point'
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
        const: point
      description: 'The marker tags of the entity, verbatim Haystack tag names, as Haystack''s own RDF export encodes markers (ph:hasTag). Must contain ''point''. It carries the entity subtype markers (e.g. point), the options chosen for Haystack choices and any other marker such as his, cur, writable or hvac. Values expand to the Haystack def IRIs in JSON-LD. Documentation: https://project-haystack.org/doc/docHaystack/Rdf#instances. Marker tags that Haystack declares on point: cur, his, hisTotalized, writable'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#hasTag
    dis:
      type: string
      description: 'Display name for an entity. See the Haystack ''Ontology'' chapter chapter. Documentation: https://project-haystack.org/doc/lib-ph/dis'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#dis
    curErr:
      type: string
      description: 'Error description when ''curStatus'' indicates error condition. Applies to point entities of type cur-point. Documentation: https://project-haystack.org/doc/lib-phIoT/curErr'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#curErr
    curStatus:
      type: string
      enum:
      - ok
      - stale
      - fault
      - down
      - disabled
      - unknown
      - remoteFault
      - remoteDown
      - remoteDisabled
      - remoteUnknown
      description: 'Status of point''s current value reading. The ''curVal'' is only available when curStatus is ok or stale. However a stale value should be used with caution since the local system does not have a fresh value. It is recommended that the ''curVal'' tag is removed from a point when the curStatus is not ok nor stale. Values: ok: all is okay; stale: the point''s curVal is not fresh data; fault: a configuration or hardware problem - see `curErr`; down: a communication or network problem - see `curErr`; disabled: manual disable of the point or connector; unknown: we don''t know anything (usually boot state); remoteFault: point in remote system is fault; remoteDown: point in remote system is down; remoteDisabled: point in remote system is disabled; remoteUnknown: point in remote system is unknown. Applies to point entities of type cur-point. Documentation: https://project-haystack.org/doc/lib-phIoT/curStatus'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#curStatus
    curVal:
      anyOf:
      - type: number
      - type: boolean
      - type: string
      description: 'Current value of a point. The current value is only available when the ''curStatus'' is ok or stale. Number values are in the point''s ''unit''. Applies to point entities of type cur-point. Documentation: https://project-haystack.org/doc/lib-phIoT/curVal'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#curVal
    enum:
      type: string
      description: 'Defines an eumeration of string key names. The range may also be applied to format a Bool ordered as false,true. The value of this tag may be formatted in one of five ways: - dict of dicts keyed by name and Dict values for meta such as ''doc'' tag - comma separated names on one line - names separated by a \n newline character - markdown unordered list formatted as a series of - name: description\n - ref to a Xeto ''sys::Enum'' spec Enum names should follow valid tag naming rules (start with lowercase ASCII letter and contain only ASCII letters and numbers). However in cases where mapping directly to external enumerations enum names can contain arbitrary characters such as space. Here as a string of names separated by commas or newlines (the Haystack dict and Xeto-spec forms are not used). Documentation: https://project-haystack.org/doc/lib-ph/enum'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#enum
    equipRef:
      type: string
      format: uri
      description: 'Reference to equip which contains this entity. Points to a Equip entity. Documentation: https://project-haystack.org/doc/lib-phIoT/equipRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#equipRef
    hisErr:
      type: string
      description: 'Error description when ''hisStatus'' indicates error condition. Applies to point entities of type his-point. Documentation: https://project-haystack.org/doc/lib-phIoT/hisErr'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#hisErr
    hisMode:
      type: string
      enum:
      - sampled
      - cov
      - consumption
      description: 'Indicates the way that history data is collected for a point. Values: sampled: Data is sampled on a regular interval. The timestamp indicates exactly when the sample was taken, and we assume linear interpolation between samples.; cov: Data is logged when it changes. The means the timestamp indicates exactly when it changed (inclusive) and it remains that value until the next sample''s timestamp (exclusive).; consumption: Integral data is sampled on a regular interval and logged at the *end* of the interval. The timestamp indicates the *end* of the interval. Therefore, the raw data is logged as start *exclusive*, end *inclusive*. This is mode is typical for consumption meters.. Applies to point entities of type his-point. Documentation: https://project-haystack.org/doc/lib-phIoT/hisMode'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#hisMode
    hisStatus:
      type: string
      enum:
      - ok
      - fault
      - down
      - disabled
      - unknown
      - pending
      - syncing
      description: 'Status of point''s history collection or synchronization. Values: ok: last sync attempt was successful; fault: a configuration problem - see `hisErr`; down: a communication or network problem - see `hisErr`; disabled: manual disable of the point or parent connector; unknown: we don''t know anything (usually boot state); pending: sync has been scheduled and is waiting to running; syncing: sync is currently running. Applies to point entities of type his-point. Documentation: https://project-haystack.org/doc/lib-phIoT/hisStatus'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#hisStatus
    kind:
      type: string
      enum:
      - Marker
      - Bool
      - NA
      - Number
      - Str
      - Uri
      - Ref
      - Date
      - Time
      - DateTime
      - Coord
      - XStr
      - List
      - Dict
      - Grid
      description: 'Kind name used to identity a value data type. Values: Marker: is-a label; Bool: true or false; NA: not available; Number: floating point with optional unit; Str: Unicode string; Uri: Universal resource identifier; Ref: reference to an entity; Date: an ISO 8601 date as year, month, day: 2011-06-07; Time: an ISO 8601 time as hour, minute, seconds: 09:51:27.354; DateTime: an ISO 8601 timestamp followed by timezone name; Coord: geographic coordinate in latitude/longitude formatted as C(lat,lng); XStr: extended string with type name; List: ordered sequence; Dict: key/value map; Grid: two dimensional tabular data collection. Documentation: https://project-haystack.org/doc/lib-ph/kind'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#kind
    maxVal:
      type: number
      description: 'Inclusive maximum for a numeric value. In the point''s ''unit''. Documentation: https://project-haystack.org/doc/lib-ph/maxVal'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#maxVal
    minVal:
      type: number
      description: 'Inclusive minimum for a numeric value. In the point''s ''unit''. Documentation: https://project-haystack.org/doc/lib-ph/minVal'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#minVal
    pointFunction:
      type: string
      enum:
      - cmd
      - computed
      - ml
      - sensor
      - sim
      - sp
      - synthetic
      description: 'Classifies the point as a sensor, command, or setpoint. See the Haystack ''Points'' chapter chapter. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Documentation: https://project-haystack.org/doc/lib-phIoT/pointFunction'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#pointFunction
    pointQuantity:
      type: string
      enum:
      - ac-freq
      - active-energy
      - active-power
      - air-temp
      - air-velocity
      - airQuality
      - apparent-energy
      - apparent-power
      - atmospheric-pressure
      - ch2o-concentration
      - ch4-emission
      - cloudage
      - co-concentration
      - co2-concentration
      - co2-emission
      - concentration
      - current-angle
      - current-imbalance
      - current-magnitude
      - current-thd
      - daytime
      - dewPoint
      - direction
      - elec-current
      - elec-demand
      - elec-energy
      - elec-power
      - elec-volt
      - emission
      - energy
      - enthalpy
      - feelsLike
      - flow
      - freq
      - hfc-emission
      - humidity
      - illuminance
      - irradiance
      - level
      - light-level
      - luminance
      - luminous-flux
      - luminous-intensity
      - n2o-emission
      - nf3-emission
      - nh3-concentration
      - no2-concentration
      - o3-concentration
      - pf
      - pfc-emission
      - pm01-concentration
      - pm10-concentration
      - pm25-concentration
      - power
      - precipitation
      - pressure
      - reactive-energy
      - reactive-power
      - sf6-emission
      - solar-irradiance
      - speed
      - stateOfCharge
      - temp
      - tvoc-concentration
      - vfd-freq
      - vfd-speed
      - visibility
      - volt-angle
      - volt-imbalance
      - volt-magnitude
      - volt-thd
      - volume
      - weatherCond
      - wetBulb
      - wind-direction
      - wind-speed
      description: 'Quantity the point senses or controls. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Documentation: https://project-haystack.org/doc/lib-phIoT/pointQuantity'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#pointQuantity
    pointRef:
      type: string
      format: uri
      description: 'See the Haystack ''Synthetics'' chapter chapter. Points to a Point entity. Applies to point entities of type sim-point. Documentation: https://project-haystack.org/doc/lib-phIoT/pointRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#pointRef
    pointSubject:
      type: string
      enum:
      - ac-elec
      - air
      - biomass
      - blowdown-water
      - ch2o
      - ch4
      - chilled-water
      - co
      - co2
      - coal
      - cold-water
      - condensate
      - condenser-water
      - cool-water
      - dc-elec
      - diesel
      - domestic-water
      - elec
      - fluid
      - fuelOil
      - gas
      - gasoline
      - ground-water
      - hfc
      - hot-water
      - ice
      - light
      - liquid
      - makeup-water
      - n2o
      - naturalGas
      - nf3
      - nh3
      - no2
      - o2
      - o3
      - pfc
      - pm01
      - pm10
      - pm25
      - propane
      - purge-water
      - refrig
      - sf6
      - solar
      - solid
      - steam
      - substance
      - tvoc
      - warm-water
      - water
      - weather
      - wind
      description: 'What the point senses or controls. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Documentation: https://project-haystack.org/doc/lib-phIoT/pointSubject'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#pointSubject
    simScenario:
      type: string
      enum:
      - simBaseline
      - simOperation
      - simOptimum
      description: 'See the Haystack ''Synthetics'' chapter chapter. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to point entities of type sim-point. Documentation: https://project-haystack.org/doc/lib-phIoT/simScenario'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#simScenario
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
    synthetic:
      type: string
      enum:
      - computed
      - ml
      - sim
      description: 'Synthetic point with computed operational data. The computed data if classified as: - ''ml'' for machine learning - ''sim'' for simulation - ''computed'' as catch all for other computations See the Haystack ''Synthetics'' chapter chapter. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Documentation: https://project-haystack.org/doc/lib-phIoT/synthetic'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#synthetic
    syntheticModelRef:
      type: string
      format: uri
      description: 'See the Haystack ''Synthetics'' chapter chapter. Points to a Haystack ''syntheticModel'' entity (not modelled in this candidate). Applies to point entities of type synthetic-point. Documentation: https://project-haystack.org/doc/lib-phIoT/syntheticModelRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#syntheticModelRef
    systemRef:
      type: string
      format: uri
      description: 'Reference to system. Points to a System entity. Documentation: https://project-haystack.org/doc/lib-phIoT/systemRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#systemRef
    tz:
      type: string
      enum:
      - Abidjan
      - Adak
      - Adelaide
      - Algiers
      - Almaty
      - Amman
      - Anadyr
      - Anchorage
      - Andorra
      - Apia
      - Aqtau
      - Aqtobe
      - Araguaina
      - Ashgabat
      - Astrakhan
      - Asuncion
      - Athens
      - Atyrau
      - Auckland
      - Azores
      - Baghdad
      - Bahia
      - Bahia_Banderas
      - Baku
      - Bangkok
      - Barbados
      - Barnaul
      - Beirut
      - Belem
      - Belgrade
      - Belize
      - Berlin
      - Bermuda
      - Beulah
      - Bishkek
      - Bissau
      - Boa_Vista
      - Bogota
      - Boise
      - Bougainville
      - Brisbane
      - Broken_Hill
      - Brussels
      - Bucharest
      - Budapest
      - Buenos_Aires
      - Cairo
      - Cambridge_Bay
      - Campo_Grande
      - Canary
      - Cancun
      - Cape_Verde
      - Caracas
      - Casablanca
      - Casey
      - Catamarca
      - Cayenne
      - Center
      - Ceuta
      - Chagos
      - Chatham
      - Chicago
      - Chihuahua
      - Chisinau
      - Chita
      - Ciudad_Juarez
      - Colombo
      - Cordoba
      - Costa_Rica
      - Coyhaique
      - Cuiaba
      - Damascus
      - Danmarkshavn
      - Darwin
      - Davis
      - Dawson
      - Dawson_Creek
      - Denver
      - Detroit
      - Dhaka
      - Dili
      - Dubai
      - Dublin
      - Dushanbe
      - Easter
      - Edmonton
      - Efate
      - Eirunepe
      - El_Aaiun
      - El_Salvador
      - Eucla
      - Fakaofo
      - Famagusta
      - Faroe
      - Fiji
      - Fort_Nelson
      - Fortaleza
      - GMT
      - GMT+1
      - GMT+10
      - GMT+11
      - GMT+12
      - GMT+2
      - GMT+3
      - GMT+4
      - GMT+5
      - GMT+6
      - GMT+7
      - GMT+8
      - GMT+9
      - GMT-1
      - GMT-10
      - GMT-11
      - GMT-12
      - GMT-13
      - GMT-14
      - GMT-2
      - GMT-3
      - GMT-4
      - GMT-5
      - GMT-6
      - GMT-7
      - GMT-8
      - GMT-9
      - Galapagos
      - Gambier
      - Gaza
      - Gibraltar
      - Glace_Bay
      - Goose_Bay
      - Grand_Turk
      - Guadalcanal
      - Guam
      - Guatemala
      - Guayaquil
      - Guyana
      - Halifax
      - Havana
      - Hebron
      - Helsinki
      - Hermosillo
      - Ho_Chi_Minh
      - Hobart
      - Hong_Kong
      - Honolulu
      - Hovd
      - Indianapolis
      - Inuvik
      - Iqaluit
      - Irkutsk
      - Istanbul
      - Jakarta
      - Jamaica
      - Jayapura
      - Jerusalem
      - Johannesburg
      - Juba
      - Jujuy
      - Juneau
      - Kabul
      - Kaliningrad
      - Kamchatka
      - Kanton
      - Karachi
      - Kathmandu
      - Khandyga
      - Khartoum
      - Kiritimati
      - Kirov
      - Knox
      - Kolkata
      - Kosrae
      - Krasnoyarsk
      - Kuching
      - Kwajalein
      - Kyiv
      - La_Paz
      - La_Rioja
      - Lagos
      - Lima
      - Lindeman
      - Lisbon
      - London
      - Lord_Howe
      - Los_Angeles
      - Louisville
      - Macau
      - Maceio
      - Macquarie
      - Madeira
      - Madrid
      - Magadan
      - Makassar
      - Maldives
      - Malta
      - Managua
      - Manaus
      - Manila
      - Maputo
      - Marengo
      - Marquesas
      - Martinique
      - Matamoros
      - Mauritius
      - Mawson
      - Mazatlan
      - Melbourne
      - Mendoza
      - Menominee
      - Merida
      - Metlakatla
      - Mexico_City
      - Minsk
      - Miquelon
      - Moncton
      - Monrovia
      - Monterrey
      - Montevideo
      - Monticello
      - Moscow
      - Nairobi
      - Nauru
      - Ndjamena
      - New_Salem
      - New_York
      - Nicosia
      - Niue
      - Nome
      - Norfolk
      - Noronha
      - Noumea
      - Novokuznetsk
      - Novosibirsk
      - Nuuk
      - Ojinaga
      - Omsk
      - Oral
      - Pago_Pago
      - Palau
      - Palmer
      - Panama
      - Paramaribo
      - Paris
      - Perth
      - Petersburg
      - Phoenix
      - Pitcairn
      - Pontianak
      - Port-au-Prince
      - Port_Moresby
      - Porto_Velho
      - Prague
      - Puerto_Rico
      - Punta_Arenas
      - Pyongyang
      - Qatar
      - Qostanay
      - Qyzylorda
      - Rankin_Inlet
      - Rarotonga
      - Recife
      - Regina
      - Rel
      - Resolute
      - Riga
      - Rio_Branco
      - Rio_Gallegos
      - Riyadh
      - Rome
      - Rothera
      - Sakhalin
      - Salta
      - Samara
      - Samarkand
      - San_Juan
      - San_Luis
      - Santarem
      - Santiago
      - Santo_Domingo
      - Sao_Paulo
      - Sao_Tome
      - Saratov
      - Scoresbysund
      - Seoul
      - Shanghai
      - Simferopol
      - Singapore
      - Sitka
      - Sofia
      - South_Georgia
      - Srednekolymsk
      - St_Johns
      - Stanley
      - Swift_Current
      - Sydney
      - Tahiti
      - Taipei
      - Tallinn
      - Tarawa
      - Tashkent
      - Tbilisi
      - Tegucigalpa
      - Tehran
      - Tell_City
      - Thimphu
      - Thule
      - Tijuana
      - Tirane
      - Tokyo
      - Tomsk
      - Tongatapu
      - Toronto
      - Tripoli
      - Troll
      - Tucuman
      - Tunis
      - UTC
      - Ulaanbaatar
      - Ulyanovsk
      - Urumqi
      - Ushuaia
      - Ust-Nera
      - Vancouver
      - Vevay
      - Vienna
      - Vilnius
      - Vincennes
      - Vladivostok
      - Volgograd
      - Vostok
      - Warsaw
      - Whitehorse
      - Winamac
      - Windhoek
      - Winnipeg
      - Yakutat
      - Yakutsk
      - Yangon
      - Yekaterinburg
      - Yerevan
      - Zurich
      description: 'Timezone identifier from standard timezone database. Documentation: https://project-haystack.org/doc/lib-ph/tz'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#tz
    unit:
      type: string
      enum:
      - '%'
      - '%RH'
      - px
      - db
      - pf
      - pH
      - gH₂O/kgAir
      - V/K
      - °daysC
      - °daysF
      - '%obsc/ft'
      - '%obsc/m'
      - psi/°F
      - m²/N
      - W/m²K
      - dBmV
      - dBµV
      - ppu
      - ppm
      - ppb
      - g/kg
      - rad
      - deg
      - degPh
      - sr
      - ntu
      - fnu
      - PUE
      - DCIE
      - Af
      - DZD
      - ARS
      - Դ
      - ƒ
      - AUD
      - ман
      - BSD
      - BHD
      - ฿
      - PAB
      - BBD
      - Br
      - BZD
      - BMD
      - VEF
      - BOB
      - R$
      - BND
      - лв
      - BIF
      - CAD
      - CVE
      - KYD
      - ₵
      - XAF
      - XPF
      - CLP
      - 元
      - CDF
      - C$
      - ₡
      - Kn
      - CUP
      - Kč
      - GMD
      - kr
      - ден
      - DJF
      - Db
      - DOP
      - ₫
      - XCD
      - EGP
      - ETB
      - €
      - FKP
      - FJD
      - HUF
      - GIP
      - HTG
      - ₲
      - GNF
      - GYD
      - HKD
      - ₴
      - Kr
      - ₹
      - IRR
      - IQD
      - JMD
      - JOD
      - Sh
      - PGK
      - ₭
      - КМ
      - KWD
      - MK
      - Kz
      - MMK
      - ლ
      - LBP
      - ALL
      - HNL
      - Le
      - RON
      - LRD
      - LYD
      - SZL
      - LSL
      - MGA
      - RM
      - TMT
      - MUR
      - MTn
      - MXN
      - MDL
      - MAD
      - ₦
      - Nfk
      - NAD
      - NPR
      - ₪
      - NZD
      - BTN
      - KPW
      - NOK
      - PEN
      - UM
      - ₨
      - MOP
      - UYU
      - ₱
      - £
      - BWP
      - zł
      - QAR
      - GTQ
      - ZAR
      - OMR
      - KHR
      - MVR
      - Rp
      - RUB
      - RWF
      - SHP
      - SAR
      - din
      - SCR
      - SGD
      - SBD
      - KGS
      - SOS
      - ЅМ
      - ₩
      - Rs
      - SDG
      - SRD
      - SEK
      - SFr
      - SYP
      - TWD
      - ৳
      - WST
      - TZS
      - 〒
      - TTD
      - ₮
      - TND
      - ₤
      - AED
      - UGX
      - $
      - UZS
      - Vt
      - YER
      - ¥
      - ZK
      - ZWL
      - m/s²
      - rad/s²
      - Js
      - rad/s
      - rpm
      - m²
      - mm²
      - cm²
      - km²
      - in²
      - ft²
      - yd²
      - mile²
      - acre
      - F
      - COP
      - EER
      - kW/ton
      - kg/m³
      - g/m³
      - mg/m³
      - µg/m³
      - kg/L
      - mg/L
      - C
      - Ah
      - S
      - A
      - mA
      - Am²
      - A/m²
      - V/m
      - V
      - mV
      - kV
      - MV
      - Ω
      - kΩ
      - MΩ
      - mΩ
      - S/m
      - Ωm
      - J
      - kJ
      - Wh
      - kWh
      - MWh
      - GWh
      - BTU
      - kBTU
      - MMBTU
      - hph
      - cal
      - therm
      - tonrefh
      - MJ
      - GJ
      - Nm
      - m³_gas
      - ft³_gas
      - Hcf_natural_gas
      - Ccf_natural_gas
      - Mcf_natural_gas
      - MMcf_natural_gas
      - VAh
      - kVAh
      - MVAh
      - VARh
      - kVARh
      - MVARh
      - J/m²
      - Wh/m²
      - Wh/ft²
      - kWh/m²
      - kWh/ft²
      - MWh/m²
      - MWh/ft²
      - MJ/m²
      - MJ/ft²
      - BTU/ft²
      - kBTU/ft²
      - MBTU/ft²
      - J/m³
      - GJ/m³
      - kWh/m³
      - J/g
      - J/kg
      - J/kg_dry
      - BTU/lb
      - btu/lb_dry
      - kJ/kg
      - kJ/kg_dry
      - MJ/kg_dry
      - cal/g
      - J/°K
      - kJ/°K
      - MJ/°K
      - N
      - lbf
      - Hz
      - kHz
      - cph
      - cpm
      - MHz
      - /min
      - /s
      - /h
      - '%/s'
      - ACH
      - kg/m²
      - g/m²
      - K/s
      - °C/h
      - °C/min
      - °F/h
      - °F/min
      - K/h
      - K/min
      - lx
      - fc
      - phot
      - H
      - W/m²_irr
      - W/ft²_irr
      - m
      - µm
      - mm
      - cm
      - km
      - in
      - ft
      - yd
      - mile
      - cd/m²
      - cd/ft²
      - lm
      - cd
      - A/m
      - Wb
      - T
      - kg
      - mg
      - g
      - oz
      - lb
      - klb
      - ton
      - t
      - kg/s
      - kg/min
      - kg/h
      - lb/min
      - lb/h
      - lb/s
      - klb/h
      - g/s
      - g/min
      - ton/h
      - Ns
      - W
      - mW
      - kW
      - MW
      - GW
      - BTU/h
      - therm/h
      - hp
      - ftlbs/sec
      - tonref
      - kBTU/h
      - MMBTU/h
      - J/h
      - kJ/h
      - MJ/h
      - GJ/h
      - W/m²
      - W/ft²
      - kW/m²
      - kW/ft²
      - kBTU/h/ft²
      - W/m³/s
      - W/cfm
      - kW/kcfm
      - kW/gal/min
      - VA
      - kVA
      - mVA
      - VAR
      - kVAR
      - MVAR
      - Pa
      - kPa
      - bar
      - atm
      - psi
      - cmH₂O
      - inH₂O
      - mmHg
      - cmHg
      - inHg
      - hPa
      - mbar
      - J/kg°K
      - N/m
      - °F
      - °C
      - K
      - Δ°F
      - Δ°C
      - ΔK
      - W/m°K
      - ns
      - µs
      - ms
      - cs
      - ds
      - sec
      - min
      - hr
      - day
      - wk
      - mo
      - yr
      - m/s
      - km/s
      - km/h
      - mph
      - ft/s
      - ft/min
      - in/h
      - mm/s
      - mm/min
      - mm/h
      - m/min
      - m/h
      - knot
      - cfm/ft²
      - m³
      - mm³
      - cm³
      - mL
      - hL
      - L
      - kL
      - in³
      - ft³
      - yd³
      - gal
      - kgal
      - qt
      - pt
      - fl_oz
      - galUK
      - hft³
      - Hcf
      - Ccf
      - Mcf
      - MMcf
      - m³/s
      - mL/s
      - hL/s
      - L/s
      - cfs
      - cfm
      - cfh
      - kcfm
      - galUK/min
      - L/min
      - gal/min
      - gph
      - L/h
      - m³/min
      - m³/h
      - byte
      - kB
      - MB
      - GB
      - TB
      - PB
      description: 'Unit identifier from standard unit database. Documentation: https://project-haystack.org/doc/lib-ph/unit'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#unit
    weatherStationRef:
      type: string
      format: uri
      description: 'Reference to weather station for to use this entity. Points to a WeatherStation entity. Applies to point entities of type weather-point. Documentation: https://project-haystack.org/doc/lib-phIoT/weatherStationRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#weatherStationRef
    writeErr:
      type: string
      description: 'Error description when ''writeStatus'' indicates error condition. Applies to point entities of type writable-point. Documentation: https://project-haystack.org/doc/lib-phIoT/writeErr'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#writeErr
    writeLevel:
      type: integer
      minimum: 1
      maximum: 17
      description: 'Current priority level for ''writeVal'' as number between 1 and 17. The value 17 indicates the relinquish default value. Applies to point entities of type writable-point. Documentation: https://project-haystack.org/doc/lib-phIoT/writeLevel'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#writeLevel
    writeStatus:
      type: string
      enum:
      - unbound
      - ok
      - down
      - fault
      - disabled
      - unknown
      description: 'Current status of a writable point output. Values: unbound: writable point is not bound to any output; ok: last write was successful; down: connectivity/networking problem - see `writeErr`; fault: configuration or hardware error - see `writeErr`; disabled: manual disable of the point or connector; unknown: we don''t know anything (typically boot state). Applies to point entities of type writable-point. Documentation: https://project-haystack.org/doc/lib-phIoT/writeStatus'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#writeStatus
    writeVal:
      anyOf:
      - type: number
      - type: boolean
      - type: string
      description: 'Current desired value to write to output. This is the current winning value of the priority array indicated by ''writeLevel''. If this tag is missing then the winning value is null/auto. Number values are in the point''s ''unit''. Applies to point entities of type writable-point. Documentation: https://project-haystack.org/doc/lib-phIoT/writeVal'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#writeVal
  type: object
  description: Data point such as a sensor or actuator. See the Haystack 'Points' chapter chapter. (Project Haystack 4.0.0 entity 'point', Xeto spec ph::Point. Tag names verbatim; marker tags in hasTag.)
  required:
  - id
  - type
  - hasTag
  x-version: 0.0.1
  x-model-tags: ProjectHaystack,Haystack4,SmartBuildings,BuildingAutomation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Point/schema.json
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

#### Point NGSI-v2 key-values Example

Here is an example of a Point in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Point:bravo-b-00c9",
  "type": "Point",
  "hasTag": [
    "air",
    "cur",
    "discharge",
    "his",
    "point",
    "sensor",
    "temp"
  ],
  "dis": "Bravo RTU-1 Supply Air Temperature",
  "equipRef": "urn:ngsi-ld:Equip:bravo-b-00ac",
  "kind": "Number",
  "siteRef": "urn:ngsi-ld:Site:bravo-b-0000",
  "spaceRef": "urn:ngsi-ld:Space:bravo-b-0135",
  "tz": "Chicago",
  "unit": "°F",
  "pointFunction": "sensor",
  "pointQuantity": "temp",
  "pointSubject": "air",
  "source": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-00c9), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out."
}
```

</details>

#### Point NGSI-v2 normalized Example

Here is an example of a Point in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Point:bravo-b-00c9",
  "type": "Point",
  "hasTag": {
    "type": "StructuredValue",
    "value": [
      "air",
      "cur",
      "discharge",
      "his",
      "point",
      "sensor",
      "temp"
    ]
  },
  "dis": {
    "type": "Text",
    "value": "Bravo RTU-1 Supply Air Temperature"
  },
  "equipRef": {
    "type": "URL",
    "value": "urn:ngsi-ld:Equip:bravo-b-00ac"
  },
  "kind": {
    "type": "Text",
    "value": "Number"
  },
  "siteRef": {
    "type": "URL",
    "value": "urn:ngsi-ld:Site:bravo-b-0000"
  },
  "spaceRef": {
    "type": "URL",
    "value": "urn:ngsi-ld:Space:bravo-b-0135"
  },
  "tz": {
    "type": "Text",
    "value": "Chicago"
  },
  "unit": {
    "type": "Text",
    "value": "°F"
  },
  "pointFunction": {
    "type": "Text",
    "value": "sensor"
  },
  "pointQuantity": {
    "type": "Text",
    "value": "temp"
  },
  "pointSubject": {
    "type": "Text",
    "value": "air"
  },
  "source": {
    "type": "Text",
    "value": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-00c9), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out."
  }
}
```

</details>

#### Point NGSI-LD key-values Example

Here is an example of a Point in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Point:bravo-b-00c9",
  "type": "Point",
  "hasTag": [
    "air",
    "cur",
    "discharge",
    "his",
    "point",
    "sensor",
    "temp"
  ],
  "dis": "Bravo RTU-1 Supply Air Temperature",
  "equipRef": "urn:ngsi-ld:Equip:bravo-b-00ac",
  "kind": "Number",
  "siteRef": "urn:ngsi-ld:Site:bravo-b-0000",
  "spaceRef": "urn:ngsi-ld:Space:bravo-b-0135",
  "tz": "Chicago",
  "unit": "°F",
  "pointFunction": "sensor",
  "pointQuantity": "temp",
  "pointSubject": "air",
  "source": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-00c9), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Point/context.jsonld"
  ]
}
```

</details>

#### Point NGSI-LD normalized Example

Here is an example of a Point in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Point:bravo-b-00c9",
  "type": "Point",
  "hasTag": {
    "type": "Property",
    "value": [
      "air",
      "cur",
      "discharge",
      "his",
      "point",
      "sensor",
      "temp"
    ]
  },
  "dis": {
    "type": "Property",
    "value": "Bravo RTU-1 Supply Air Temperature"
  },
  "equipRef": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Equip:bravo-b-00ac"
  },
  "kind": {
    "type": "Property",
    "value": "Number"
  },
  "siteRef": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Site:bravo-b-0000"
  },
  "spaceRef": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Space:bravo-b-0135"
  },
  "tz": {
    "type": "Property",
    "value": "Chicago"
  },
  "unit": {
    "type": "Property",
    "value": "°F"
  },
  "pointFunction": {
    "type": "Property",
    "value": "sensor"
  },
  "pointQuantity": {
    "type": "Property",
    "value": "temp"
  },
  "pointSubject": {
    "type": "Property",
    "value": "air"
  },
  "source": {
    "type": "Property",
    "value": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-00c9), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Point/context.jsonld"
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

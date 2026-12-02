<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Equip
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/AFL-3.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Equipment asset. See the Haystack 'Equips' chapter chapter. (Project Haystack 4.0.0 entity 'equip', Xeto spec ph::Equip. Tag names verbatim; marker tags in hasTag.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Stands for the Haystack 'id' Ref tag.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Equip'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasTag[array]`: The marker tags of the entity, verbatim Haystack tag names, as Haystack's own RDF export encodes markers (ph:hasTag). Must contain 'equip'. It carries the entity subtype markers (e.g. actuator, airHandlingEquip, airTerminalUnit, ates, battery, boiler), the options chosen for Haystack choices and any other marker such as his, cur, writable or hvac. Values expand to the Haystack def IRIs in JSON-LD. Documentation: https://project-haystack.org/doc/docHaystack/Rdf#instances. Marker tags that Haystack declares on equip: vfd. Model: [https://project-haystack.org/def/ph/4.0.0#hasTag](https://project-haystack.org/def/ph/4.0.0#hasTag)
- `dis[string]`: Display name for an entity. See the Haystack 'Ontology' chapter chapter. Documentation: https://project-haystack.org/doc/lib-ph/dis. Model: [https://project-haystack.org/def/ph/4.0.0#dis](https://project-haystack.org/def/ph/4.0.0#dis)
- `ahuZoneDelivery[string]`: AHU delivery method of conditioned air to the zone. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type airHandlingEquip. Documentation: https://project-haystack.org/doc/lib-phIoT/ahuZoneDelivery. Model: [https://project-haystack.org/def/phIoT/4.0.0#ahuZoneDelivery](https://project-haystack.org/def/phIoT/4.0.0#ahuZoneDelivery)
- `airRef[uri]`: Air flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'air-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/airRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#airRef](https://project-haystack.org/def/phIoT/4.0.0#airRef)
- `airVolumeAdjustability[string]`: Ability of air handling equip to adjust volume of air flow. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type airHandlingEquip. Documentation: https://project-haystack.org/doc/lib-phIoT/airVolumeAdjustability. Model: [https://project-haystack.org/def/phIoT/4.0.0#airVolumeAdjustability](https://project-haystack.org/def/phIoT/4.0.0#airVolumeAdjustability)
- `atesDesign[string]`: Design type of the ATES underground system. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type ates. Documentation: https://project-haystack.org/doc/lib-phIoT/atesDesign. Model: [https://project-haystack.org/def/phIoT/4.0.0#atesDesign](https://project-haystack.org/def/phIoT/4.0.0#atesDesign)
- `blowdownWaterRef[uri]`: Blowdown water flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'blowdown-water-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/blowdownWaterRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#blowdownWaterRef](https://project-haystack.org/def/phIoT/4.0.0#blowdownWaterRef)
- `chilledWaterRef[uri]`: Chilled water flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'chilled-water-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/chilledWaterRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#chilledWaterRef](https://project-haystack.org/def/phIoT/4.0.0#chilledWaterRef)
- `chillerMechanism[string]`: Primary mechanism of chiller. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type chiller. Documentation: https://project-haystack.org/doc/lib-phIoT/chillerMechanism. Model: [https://project-haystack.org/def/phIoT/4.0.0#chillerMechanism](https://project-haystack.org/def/phIoT/4.0.0#chillerMechanism)
- `condensateRef[uri]`: Condensate flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'condensate-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/condensateRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#condensateRef](https://project-haystack.org/def/phIoT/4.0.0#condensateRef)
- `condenserLoop[string]`: Open or closed loop for condenser working fluid. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type chilled-water-plant. Documentation: https://project-haystack.org/doc/lib-phIoT/condenserLoop. Model: [https://project-haystack.org/def/phIoT/4.0.0#condenserLoop](https://project-haystack.org/def/phIoT/4.0.0#condenserLoop)
- `condenserWaterRef[uri]`: Condenser water flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'condenser-water-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/condenserWaterRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#condenserWaterRef](https://project-haystack.org/def/phIoT/4.0.0#condenserWaterRef)
- `coolingCapacity[number]`: Measurement of a chiller ability to remove heat measured. (Haystack Numbers carry their own unit; prefUnit tonref, BTU/h, kW. Smart Data Models fixes the SI unit.) Applies to equip entities of type chiller. Documentation: https://project-haystack.org/doc/lib-phIoT/coolingCapacity. Model: [https://project-haystack.org/def/phIoT/4.0.0#coolingCapacity](https://project-haystack.org/def/phIoT/4.0.0#coolingCapacity)
- `coolingProcess[string]`: Processed used to cool a substance. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type airHandlingEquip, chilledBeam, coolingCoil. Documentation: https://project-haystack.org/doc/lib-phIoT/coolingProcess. Model: [https://project-haystack.org/def/phIoT/4.0.0#coolingProcess](https://project-haystack.org/def/phIoT/4.0.0#coolingProcess)
- `domesticWaterRef[uri]`: Domestic water flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'domestic-water-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/domesticWaterRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#domesticWaterRef](https://project-haystack.org/def/phIoT/4.0.0#domesticWaterRef)
- `ductConfig[string]`: Ductwork configuration. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type airHandlingEquip, airTerminalUnit. Documentation: https://project-haystack.org/doc/lib-phIoT/ductConfig. Model: [https://project-haystack.org/def/phIoT/4.0.0#ductConfig](https://project-haystack.org/def/phIoT/4.0.0#ductConfig)
- `ductDeck[string]`: Cold, hot, or neutral deck. Can be applied to 'ahu' equip if the AHU is part of a 'dualDuct' or 'tripleDuct' system but only serves a single deck type. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type duct, airHandlingEquip. Documentation: https://project-haystack.org/doc/lib-phIoT/ductDeck. Model: [https://project-haystack.org/def/phIoT/4.0.0#ductDeck](https://project-haystack.org/def/phIoT/4.0.0#ductDeck)
- `ductSection[string]`: Equipment section of ductwork. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type duct, damper-actuator, fan-motor. Documentation: https://project-haystack.org/doc/lib-phIoT/ductSection. Model: [https://project-haystack.org/def/phIoT/4.0.0#ductSection](https://project-haystack.org/def/phIoT/4.0.0#ductSection)
- `elecRef[uri]`: Electricity flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'elec-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/elecRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#elecRef](https://project-haystack.org/def/phIoT/4.0.0#elecRef)
- `equipRef[uri]`: Reference to equip which contains this entity. Points to a Equip entity. Documentation: https://project-haystack.org/doc/lib-phIoT/equipRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#equipRef](https://project-haystack.org/def/phIoT/4.0.0#equipRef)
- `evseCableType[string]`: Physical type of 'evse-cable'. Values: ccs1: CCS1 charging cable; ccs2: CCS2 charging cable; chademo: CHAdeMO charging cable; saeJ3400: SAE J3400 charging cable; saeJ1772: SAE J1772 charging cable; saeJ3068: SAE J3068 charging cable; iecType2: IEC 62196 Type 2 charging cable; mcs: Megawatt Charging System charging cable; gbt: GB/T charging cable. Applies to equip entities of type evse-cable. Documentation: https://project-haystack.org/doc/lib-phIoT/evseCableType. Model: [https://project-haystack.org/def/phIoT/4.0.0#evseCableType](https://project-haystack.org/def/phIoT/4.0.0#evseCableType)
- `fuelOilRef[uri]`: Fuel oil flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'fuelOil-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/fuelOilRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#fuelOilRef](https://project-haystack.org/def/phIoT/4.0.0#fuelOilRef)
- `gasolineRef[uri]`: Gasoline flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'gasoline-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/gasolineRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#gasolineRef](https://project-haystack.org/def/phIoT/4.0.0#gasolineRef)
- `heatingProcess[string]`: Processed used to heat a substance. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type airHandlingEquip, boiler, chilledBeam, heatingCoil, radiator, radiantFloor, vav. Documentation: https://project-haystack.org/doc/lib-phIoT/heatingProcess. Model: [https://project-haystack.org/def/phIoT/4.0.0#heatingProcess](https://project-haystack.org/def/phIoT/4.0.0#heatingProcess)
- `hotWaterRef[uri]`: Hot water flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'hot-water-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/hotWaterRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#hotWaterRef](https://project-haystack.org/def/phIoT/4.0.0#hotWaterRef)
- `makeupWaterRef[uri]`: Makeup water flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'makeup-water-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/makeupWaterRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#makeupWaterRef](https://project-haystack.org/def/phIoT/4.0.0#makeupWaterRef)
- `meterScope[string]`: Classifies a meter as a main site meter or submeter. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type meter. Documentation: https://project-haystack.org/doc/lib-phIoT/meterScope. Model: [https://project-haystack.org/def/phIoT/4.0.0#meterScope](https://project-haystack.org/def/phIoT/4.0.0#meterScope)
- `naturalGasRef[uri]`: Natural gas flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'naturalGas-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/naturalGasRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#naturalGasRef](https://project-haystack.org/def/phIoT/4.0.0#naturalGasRef)
- `phaseCount[string]`: Number of phases for an AC electrical power system or connected equipment: single-phase, split-phase, two-phase, or three-phase. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type ac-elec-meter, motor. Documentation: https://project-haystack.org/doc/lib-phIoT/phaseCount. Model: [https://project-haystack.org/def/phIoT/4.0.0#phaseCount](https://project-haystack.org/def/phIoT/4.0.0#phaseCount)
- `pipeFluid[string]`: Type of fluid conveyed by piping. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type pipe, valve-actuator, pump-motor. Documentation: https://project-haystack.org/doc/lib-phIoT/pipeFluid. Model: [https://project-haystack.org/def/phIoT/4.0.0#pipeFluid](https://project-haystack.org/def/phIoT/4.0.0#pipeFluid)
- `pipeSection[string]`: Equipment section of piping. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type pipe, valve-actuator, pump-motor. Documentation: https://project-haystack.org/doc/lib-phIoT/pipeSection. Model: [https://project-haystack.org/def/phIoT/4.0.0#pipeSection](https://project-haystack.org/def/phIoT/4.0.0#pipeSection)
- `plantLoop[string]`: Plant piping loop: primary, secondary, or tertiary. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type pipe. Documentation: https://project-haystack.org/doc/lib-phIoT/plantLoop. Model: [https://project-haystack.org/def/phIoT/4.0.0#plantLoop](https://project-haystack.org/def/phIoT/4.0.0#plantLoop)
- `refrigRef[uri]`: Refrigerant flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'refrig-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/refrigRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#refrigRef](https://project-haystack.org/def/phIoT/4.0.0#refrigRef)
- `siteRef[uri]`: Reference to site which contains the entity. Points to a Site entity. Documentation: https://project-haystack.org/doc/lib-phIoT/siteRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#siteRef](https://project-haystack.org/def/phIoT/4.0.0#siteRef)
- `spaceRef[uri]`: Reference to space which contains this entity. Points to a Space entity. Documentation: https://project-haystack.org/doc/lib-phIoT/spaceRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#spaceRef](https://project-haystack.org/def/phIoT/4.0.0#spaceRef)
- `steamRef[uri]`: Steam flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged 'steam-output'). Documentation: https://project-haystack.org/doc/lib-phIoT/steamRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#steamRef](https://project-haystack.org/def/phIoT/4.0.0#steamRef)
- `submeterOf[uri]`: Reference to parent meter which is immediately upstream of this meter. Points to a Haystack 'meter' entity (not modelled in this candidate). Applies to equip entities of type meter. Documentation: https://project-haystack.org/doc/lib-phIoT/submeterOf. Model: [https://project-haystack.org/def/phIoT/4.0.0#submeterOf](https://project-haystack.org/def/phIoT/4.0.0#submeterOf)
- `systemRef[uri]`: Reference to system. Points to a System entity. Documentation: https://project-haystack.org/doc/lib-phIoT/systemRef. Model: [https://project-haystack.org/def/phIoT/4.0.0#systemRef](https://project-haystack.org/def/phIoT/4.0.0#systemRef)
- `tankSubstance[string]`: Substance stored by a tank. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type tank. Documentation: https://project-haystack.org/doc/lib-phIoT/tankSubstance. Model: [https://project-haystack.org/def/phIoT/4.0.0#tankSubstance](https://project-haystack.org/def/phIoT/4.0.0#tankSubstance)
- `vavAirCircuit[string]`: How does the VAV pull in air. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type vav. Documentation: https://project-haystack.org/doc/lib-phIoT/vavAirCircuit. Model: [https://project-haystack.org/def/phIoT/4.0.0#vavAirCircuit](https://project-haystack.org/def/phIoT/4.0.0#vavAirCircuit)
- `vavModulation[string]`: How does VAV modulate the temp based on duct pressure. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type vav. Documentation: https://project-haystack.org/doc/lib-phIoT/vavModulation. Model: [https://project-haystack.org/def/phIoT/4.0.0#vavModulation](https://project-haystack.org/def/phIoT/4.0.0#vavModulation)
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
Equip:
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
      - Equip
      description: NGSI-LD Entity type. It must be equal to 'Equip'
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
        const: equip
      description: 'The marker tags of the entity, verbatim Haystack tag names, as Haystack''s own RDF export encodes markers (ph:hasTag). Must contain ''equip''. It carries the entity subtype markers (e.g. actuator, airHandlingEquip, airTerminalUnit, ates, battery, boiler), the options chosen for Haystack choices and any other marker such as his, cur, writable or hvac. Values expand to the Haystack def IRIs in JSON-LD. Documentation: https://project-haystack.org/doc/docHaystack/Rdf#instances. Marker tags that Haystack declares on equip: vfd'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#hasTag
    dis:
      type: string
      description: 'Display name for an entity. See the Haystack ''Ontology'' chapter chapter. Documentation: https://project-haystack.org/doc/lib-ph/dis'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/ph/4.0.0#dis
    ahuZoneDelivery:
      type: string
      enum:
      - chilledBeamZone
      - directZone
      - multiZone
      - vavZone
      description: 'AHU delivery method of conditioned air to the zone. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type airHandlingEquip. Documentation: https://project-haystack.org/doc/lib-phIoT/ahuZoneDelivery'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#ahuZoneDelivery
    airRef:
      type: string
      format: uri
      description: 'Air flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''air-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/airRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#airRef
    airVolumeAdjustability:
      type: string
      enum:
      - constantAirVolume
      - variableAirVolume
      description: 'Ability of air handling equip to adjust volume of air flow. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type airHandlingEquip. Documentation: https://project-haystack.org/doc/lib-phIoT/airVolumeAdjustability'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#airVolumeAdjustability
    atesDesign:
      type: string
      enum:
      - atesClosedLoop
      - atesDoublet
      - atesDoubletPaired
      - atesMono
      - atesUnidirectional
      description: 'Design type of the ATES underground system. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type ates. Documentation: https://project-haystack.org/doc/lib-phIoT/atesDesign'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#atesDesign
    blowdownWaterRef:
      type: string
      format: uri
      description: 'Blowdown water flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''blowdown-water-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/blowdownWaterRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#blowdownWaterRef
    chilledWaterRef:
      type: string
      format: uri
      description: 'Chilled water flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''chilled-water-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/chilledWaterRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#chilledWaterRef
    chillerMechanism:
      type: string
      enum:
      - chiller-absorption
      - chiller-centrifugal
      - chiller-reciprocal
      - chiller-rotaryScrew
      description: 'Primary mechanism of chiller. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type chiller. Documentation: https://project-haystack.org/doc/lib-phIoT/chillerMechanism'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#chillerMechanism
    condensateRef:
      type: string
      format: uri
      description: 'Condensate flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''condensate-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/condensateRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#condensateRef
    condenserLoop:
      type: string
      enum:
      - condenserClosedLoop
      - condenserOpenLoop
      description: 'Open or closed loop for condenser working fluid. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type chilled-water-plant. Documentation: https://project-haystack.org/doc/lib-phIoT/condenserLoop'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#condenserLoop
    condenserWaterRef:
      type: string
      format: uri
      description: 'Condenser water flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''condenser-water-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/condenserWaterRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#condenserWaterRef
    coolingCapacity:
      type: number
      description: 'Measurement of a chiller ability to remove heat measured. (Haystack Numbers carry their own unit; prefUnit tonref, BTU/h, kW. Smart Data Models fixes the SI unit.) Applies to equip entities of type chiller. Documentation: https://project-haystack.org/doc/lib-phIoT/coolingCapacity'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#coolingCapacity
        units: kW
    coolingProcess:
      type: string
      enum:
      - airCooling
      - chilledWaterCooling
      - condenserCooling
      - dxCooling
      - waterCooling
      description: 'Processed used to cool a substance. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type airHandlingEquip, chilledBeam, coolingCoil. Documentation: https://project-haystack.org/doc/lib-phIoT/coolingProcess'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#coolingProcess
    domesticWaterRef:
      type: string
      format: uri
      description: 'Domestic water flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''domestic-water-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/domesticWaterRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#domesticWaterRef
    ductConfig:
      type: string
      enum:
      - dualDuct
      - singleDuct
      - tripleDuct
      description: 'Ductwork configuration. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type airHandlingEquip, airTerminalUnit. Documentation: https://project-haystack.org/doc/lib-phIoT/ductConfig'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#ductConfig
    ductDeck:
      type: string
      enum:
      - coldDeck
      - hotDeck
      - neutralDeck
      description: 'Cold, hot, or neutral deck. Can be applied to ''ahu'' equip if the AHU is part of a ''dualDuct'' or ''tripleDuct'' system but only serves a single deck type. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type duct, airHandlingEquip. Documentation: https://project-haystack.org/doc/lib-phIoT/ductDeck'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#ductDeck
    ductSection:
      type: string
      enum:
      - discharge
      - economizer
      - exhaust
      - flue
      - inlet
      - mixed
      - outside
      - return
      - ventilation
      description: 'Equipment section of ductwork. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type duct, damper-actuator, fan-motor. Documentation: https://project-haystack.org/doc/lib-phIoT/ductSection'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#ductSection
    elecRef:
      type: string
      format: uri
      description: 'Electricity flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''elec-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/elecRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#elecRef
    equipRef:
      type: string
      format: uri
      description: 'Reference to equip which contains this entity. Points to a Equip entity. Documentation: https://project-haystack.org/doc/lib-phIoT/equipRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#equipRef
    evseCableType:
      type: string
      enum:
      - ccs1
      - ccs2
      - chademo
      - saeJ3400
      - saeJ1772
      - saeJ3068
      - iecType2
      - mcs
      - gbt
      description: 'Physical type of ''evse-cable''. Values: ccs1: CCS1 charging cable; ccs2: CCS2 charging cable; chademo: CHAdeMO charging cable; saeJ3400: SAE J3400 charging cable; saeJ1772: SAE J1772 charging cable; saeJ3068: SAE J3068 charging cable; iecType2: IEC 62196 Type 2 charging cable; mcs: Megawatt Charging System charging cable; gbt: GB/T charging cable. Applies to equip entities of type evse-cable. Documentation: https://project-haystack.org/doc/lib-phIoT/evseCableType'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#evseCableType
    fuelOilRef:
      type: string
      format: uri
      description: 'Fuel oil flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''fuelOil-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/fuelOilRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#fuelOilRef
    gasolineRef:
      type: string
      format: uri
      description: 'Gasoline flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''gasoline-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/gasolineRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#gasolineRef
    heatingProcess:
      type: string
      enum:
      - biomassHeating
      - coalHeating
      - dxHeating
      - elecHeating
      - fuelOilHeating
      - hotWaterHeating
      - naturalGasHeating
      - propaneHeating
      - steamHeating
      description: 'Processed used to heat a substance. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type airHandlingEquip, boiler, chilledBeam, heatingCoil, radiator, radiantFloor, vav. Documentation: https://project-haystack.org/doc/lib-phIoT/heatingProcess'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#heatingProcess
    hotWaterRef:
      type: string
      format: uri
      description: 'Hot water flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''hot-water-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/hotWaterRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#hotWaterRef
    makeupWaterRef:
      type: string
      format: uri
      description: 'Makeup water flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''makeup-water-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/makeupWaterRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#makeupWaterRef
    meterScope:
      type: string
      enum:
      - siteMeter
      - submeter
      description: 'Classifies a meter as a main site meter or submeter. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type meter. Documentation: https://project-haystack.org/doc/lib-phIoT/meterScope'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#meterScope
    naturalGasRef:
      type: string
      format: uri
      description: 'Natural gas flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''naturalGas-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/naturalGasRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#naturalGasRef
    phaseCount:
      type: string
      enum:
      - singlePhase
      - splitPhase
      - threePhase
      - twoPhase
      description: 'Number of phases for an AC electrical power system or connected equipment: single-phase, split-phase, two-phase, or three-phase. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type ac-elec-meter, motor. Documentation: https://project-haystack.org/doc/lib-phIoT/phaseCount'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#phaseCount
    pipeFluid:
      type: string
      enum:
      - air
      - blowdown-water
      - ch2o
      - ch4
      - chilled-water
      - co
      - co2
      - cold-water
      - condensate
      - condenser-water
      - cool-water
      - diesel
      - domestic-water
      - fuelOil
      - gas
      - gasoline
      - ground-water
      - hfc
      - hot-water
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
      - propane
      - purge-water
      - refrig
      - sf6
      - steam
      - tvoc
      - warm-water
      - water
      description: 'Type of fluid conveyed by piping. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type pipe, valve-actuator, pump-motor. Documentation: https://project-haystack.org/doc/lib-phIoT/pipeFluid'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#pipeFluid
    pipeSection:
      type: string
      enum:
      - bypass
      - circ
      - entering
      - header
      - leaving
      description: 'Equipment section of piping. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type pipe, valve-actuator, pump-motor. Documentation: https://project-haystack.org/doc/lib-phIoT/pipeSection'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#pipeSection
    plantLoop:
      type: string
      enum:
      - primaryLoop
      - secondaryLoop
      - tertiaryLoop
      description: 'Plant piping loop: primary, secondary, or tertiary. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type pipe. Documentation: https://project-haystack.org/doc/lib-phIoT/plantLoop'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#plantLoop
    refrigRef:
      type: string
      format: uri
      description: 'Refrigerant flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''refrig-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/refrigRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#refrigRef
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
    steamRef:
      type: string
      format: uri
      description: 'Steam flows from the referent to this entity. Points to the entity (typically an Equip) that produces it (tagged ''steam-output''). Documentation: https://project-haystack.org/doc/lib-phIoT/steamRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#steamRef
    submeterOf:
      type: string
      format: uri
      description: 'Reference to parent meter which is immediately upstream of this meter. Points to a Haystack ''meter'' entity (not modelled in this candidate). Applies to equip entities of type meter. Documentation: https://project-haystack.org/doc/lib-phIoT/submeterOf'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#submeterOf
    systemRef:
      type: string
      format: uri
      description: 'Reference to system. Points to a System entity. Documentation: https://project-haystack.org/doc/lib-phIoT/systemRef'
      x-ngsi:
        type: Relationship
        model: https://project-haystack.org/def/phIoT/4.0.0#systemRef
    tankSubstance:
      type: string
      enum:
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
      - diesel
      - domestic-water
      - fluid
      - fuelOil
      - gas
      - gasoline
      - ground-water
      - hfc
      - hot-water
      - ice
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
      - solid
      - steam
      - tvoc
      - warm-water
      - water
      description: 'Substance stored by a tank. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type tank. Documentation: https://project-haystack.org/doc/lib-phIoT/tankSubstance'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#tankSubstance
    vavAirCircuit:
      type: string
      enum:
      - vav-parallel
      - vav-series
      description: 'How does the VAV pull in air. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type vav. Documentation: https://project-haystack.org/doc/lib-phIoT/vavAirCircuit'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#vavAirCircuit
    vavModulation:
      type: string
      enum:
      - pressureDependent
      - pressureIndependent
      description: 'How does VAV modulate the temp based on duct pressure. Haystack choice: the value is one of its options, which is also a marker tag of the entity (listed in hasTag). Values are Haystack def names; in JSON-LD they expand to the def IRIs. Applies to equip entities of type vav. Documentation: https://project-haystack.org/doc/lib-phIoT/vavModulation'
      x-ngsi:
        type: Property
        model: https://project-haystack.org/def/phIoT/4.0.0#vavModulation
  type: object
  description: Equipment asset. See the Haystack 'Equips' chapter chapter. (Project Haystack 4.0.0 entity 'equip', Xeto spec ph::Equip. Tag names verbatim; marker tags in hasTag.)
  required:
  - id
  - type
  - hasTag
  x-version: 0.0.1
  x-model-tags: ProjectHaystack,Haystack4,SmartBuildings,BuildingAutomation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Equip/schema.json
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

#### Equip NGSI-v2 key-values Example

Here is an example of a Equip in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Equip:bravo-b-00ac",
  "type": "Equip",
  "hasTag": [
    "ahu",
    "chilledWaterCooling",
    "equip",
    "hotWaterHeating",
    "hvac",
    "rtu",
    "singleDuct",
    "vavZone"
  ],
  "dis": "Bravo RTU-1",
  "siteRef": "urn:ngsi-ld:Site:bravo-b-0000",
  "spaceRef": "urn:ngsi-ld:Space:bravo-b-0135",
  "ahuZoneDelivery": "vavZone",
  "coolingProcess": "chilledWaterCooling",
  "ductConfig": "singleDuct",
  "heatingProcess": "hotWaterHeating",
  "source": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-00ac), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out."
}
```

</details>

#### Equip NGSI-v2 normalized Example

Here is an example of a Equip in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Equip:bravo-b-00ac",
  "type": "Equip",
  "hasTag": {
    "type": "StructuredValue",
    "value": [
      "ahu",
      "chilledWaterCooling",
      "equip",
      "hotWaterHeating",
      "hvac",
      "rtu",
      "singleDuct",
      "vavZone"
    ]
  },
  "dis": {
    "type": "Text",
    "value": "Bravo RTU-1"
  },
  "siteRef": {
    "type": "URL",
    "value": "urn:ngsi-ld:Site:bravo-b-0000"
  },
  "spaceRef": {
    "type": "URL",
    "value": "urn:ngsi-ld:Space:bravo-b-0135"
  },
  "ahuZoneDelivery": {
    "type": "Text",
    "value": "vavZone"
  },
  "coolingProcess": {
    "type": "Text",
    "value": "chilledWaterCooling"
  },
  "ductConfig": {
    "type": "Text",
    "value": "singleDuct"
  },
  "heatingProcess": {
    "type": "Text",
    "value": "hotWaterHeating"
  },
  "source": {
    "type": "Text",
    "value": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-00ac), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out."
  }
}
```

</details>

#### Equip NGSI-LD key-values Example

Here is an example of a Equip in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Equip:bravo-b-00ac",
  "type": "Equip",
  "hasTag": [
    "ahu",
    "chilledWaterCooling",
    "equip",
    "hotWaterHeating",
    "hvac",
    "rtu",
    "singleDuct",
    "vavZone"
  ],
  "dis": "Bravo RTU-1",
  "siteRef": "urn:ngsi-ld:Site:bravo-b-0000",
  "spaceRef": "urn:ngsi-ld:Space:bravo-b-0135",
  "ahuZoneDelivery": "vavZone",
  "coolingProcess": "chilledWaterCooling",
  "ductConfig": "singleDuct",
  "heatingProcess": "hotWaterHeating",
  "source": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-00ac), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Equip/context.jsonld"
  ]
}
```

</details>

#### Equip NGSI-LD normalized Example

Here is an example of a Equip in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Equip:bravo-b-00ac",
  "type": "Equip",
  "hasTag": {
    "type": "Property",
    "value": [
      "ahu",
      "chilledWaterCooling",
      "equip",
      "hotWaterHeating",
      "hvac",
      "rtu",
      "singleDuct",
      "vavZone"
    ]
  },
  "dis": {
    "type": "Property",
    "value": "Bravo RTU-1"
  },
  "siteRef": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Site:bravo-b-0000"
  },
  "spaceRef": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Space:bravo-b-0135"
  },
  "ahuZoneDelivery": {
    "type": "Property",
    "value": "vavZone"
  },
  "coolingProcess": {
    "type": "Property",
    "value": "chilledWaterCooling"
  },
  "ductConfig": {
    "type": "Property",
    "value": "singleDuct"
  },
  "heatingProcess": {
    "type": "Property",
    "value": "hotWaterHeating"
  },
  "source": {
    "type": "Property",
    "value": "Project Haystack example site 'Bravo' (https://project-haystack.org/example/bravo, record @b-00ac), a real hospital building donated by Sitton and anonymized by Project Haystack; Academic Free License 3.0. Converted from Haystack JSON: Haystack 'custom' (non-standard) tags left out."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/project-haystack/models/Equip/context.jsonld"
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

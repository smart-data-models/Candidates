<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VehicleTypeConfigParameterSet
=====================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-eratv)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Vehicle type configuration parameter set (era:VehicleTypeConfigParameterSet's own definition, verbatim, in the source ontology): Stub class linking a VehicleTypeConfiguration (`era:forConfiguration`) with parameters of the VehicleType that depend on that configuration.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VehicleTypeConfigParameterSet'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `assessedCantDeficiency[integer]`: Cant deficiency (maximum uncompensated lateral acceleration) for which the vehicle has been assessed. For dual gauge vehicles values for each gauge have to be indicated.
- `axleSpacingDistance[object]`: Position of the axles along the unit. a: Distance between axles; b: Distance from end axle to the end of the nearest coupling plane; c: distance between two inside axles. Embeds era:AxleSpacing (source 'stub' value class, not separately identified).
  - `axleSpacingDistanceA[number]`: Position of the axles along the unit: a: Distance between axles
  - `axleSpacingDistanceB[number]`: Position of the axles along the unit: b: Distance from end axle to the end of the nearest coupling plane
  - `axleSpacingDistanceC[number]`: Position of the axles along the unit: c: distance between two inside axles.
  - `axleSpacingExplanation[string]`: Explanation of the values for a, b and c
- `catenaryMaxRatedCurrent[integer]`: Maximum rated current from the catenary (to be indicated for each electrical energy supply system the vehicle is equipped for), given in A.
- `contactStripMaterial[uri]`: Indication of which contact strip materials are permitted to be used on the infrastructure or with which the vehicles (of the VehicleType) may be equipped with. (RINF/ERATV register parameter index: 1.1.1.2.3.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Contact strip materials' SKOS concept scheme (http://data.europa.eu/949/concepts/contact-strip-materials/ContactStripMaterials), 52 concepts, enumerated below from era-skos.
- `emergencyBrakeProfile[object]`: Emergency Brake: Stopping distance and deceleration profile for each load condition per design maximum speed. Embeds era:BrakingProfile (source 'stub' value class, not separately identified).
  - `profileDeceleration[number]`: Maximum train deceleration given in m/s² for a certain braking profile, at design maximum speed.
  - `profileLoadConditionMass[integer]`: Load Condition mass defining the braking profile, at design maximum speed.
  - `profileStoppingDistance[integer]`: Maximum train stopping distance given in m for a certain braking profile, at design maximum speed.
- `energySupplyMaxPower[number]`: Maximum power (to be indicated for each energy supply system the vehicle is equipped for), given in kW.
- `etcsBaselineCompatibility[uri]`: If the ETCS Baseline.Version is not fully compatible, it shall be indicated (use era:etcsBaselineIncompleteCompatibility for textual). Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `forConfiguration[uri]`: The configuration for which the ParameterSet or Restriction is valid.
- `hasAutomaticDroppingDevice[boolean]`: Automatic dropping device (ADD) fitted (to be indicated for each energy supply system the vehicle is equipped for).
- `hasBrakingPerformance[object]`: Braking performance of a vehicle type (configuration). Embeds era:BrakingPerformance (source 'stub' value class, not separately identified).
  - `serviceBrakingProfile[uri]`: Service Brake: Stopping distance and deceleration profile for specific load condition at design maximum speed.
  - `withBrakedMass[number]`: Braked mass.
  - `withBrakedMassPercentage[number]`: Braked mass percentage (lambda).
- `hasCurrentLimitation[boolean]`: Electric units equipped with power or current limitation function.
- `hasOCLChargeableTractionStorage[boolean]`: Vehicle equipped with electric energy storage for traction purposes and with the function of charging with OCL at standstill.
- `hasOnboardEnergyMeasurement[boolean]`: TSI conform energy meter for billing purposes installed on board.
- `hasParkingBrake[boolean]`: Indicates if a vehicle type (configuration) has a parking brake.
- `hasVehicleTypeConfiguration[uri]`: It is used to link a vehicle type configuration set with a vehicle type configuration
- `hasWheelSlideProtectionSystem[boolean]`: Indicates the presence of a wheel slide protection system.
- `massPerWheel[number]`: Mass per wheel, given in kg.
- `maxCurrentStandstillPantograph[number]`: Indication of the maximum allowable train current at standstill expressed in amperes. (RINF/ERATV register parameter index: 1.1.1.2.2.3, 1.2.2.0.6.1)
- `maximumBrakeThermalEnergyCapacity[number]`: Maximum brake thermal energy capacity given in kJ
- `maximumDesignSpeed[number]`: Maximum design speed.
- `maximumLocomotivesCoupled[integer]`: Maximum number of trainsets or locomotives coupled together in multiple operation.
- `minVehicleImpedance[string]`: Impedance as defined in the specification referenced in Appendix A-1, index [D] (RINF/ERATV register parameter index: 1.1.1.3.4.2.2, 1.2.1.1.3.2.2)
- `minimumContactWireHeight[number]`: Indication of the minimum contact wire height expressed in metres. (RINF/ERATV register parameter index: 1.1.1.2.2.6)
- `numberOfPantographsInContactWithOCL[integer]`: Number of pantographs in contact with the overhead contact line (OCL) (to be indicated for each energy supply system the vehicle is equipped for).
- `quasiStaticGuidingForce[number]`: Quasi-static guiding force (if exceeds the limit defined in TSI or not defined in the TSI), given in kN.
- `railInclination[uri]`: An angle defining the inclination of the head of a rail relative to the running surface. (RINF/ERATV register parameter index: 1.1.1.1.4.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Rail Inclinations' SKOS concept scheme (http://data.europa.eu/949/concepts/rail-inclinations/RailInclinations), 22 concepts, enumerated below from era-skos.
- `shortestDistanceBetweenPantographsInContactWithOCL[string]`: Shortest distance between two pantographs in contact with the OCL (to be indicated for each energy supply system the vehicle is equipped for; to be indicated for single and, if applicable, multiple operation) (only if number of raised pantographs is more than 1).
- `totalVehicleMass[integer]`: Total vehicle mass (for each vehicle of the unit), given in kg.
- `vehicleContactForce[number]`: Mean contact force.
- `vehicleContactForceFormula[string]`: Contact force formula.
- `vehiclePantographHead[uri]`: Pantograph head geometry (to be indicated for each energy supply system the vehicle is equipped for). Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'CompliantPantograph Heads' SKOS concept scheme (http://data.europa.eu/949/concepts/compliant-pantograph-heads/CompliantPantographHeads), 6 concepts, enumerated below from era-skos.
- `vehicleTypeMaximumSpeedAndCantDeficiency[object]`: Relates the vehicle type with its values of maximum speed and cant deficiency. Embeds era:MaximumSpeedAndCantDeficiency (source 'stub' value class, not separately identified).
  - `vehicleTypeMaximumCantDeficiency[integer]`: Part of the combination of maximum speed and maximum cant deficiency for which the vehicle was assessed. Corresponds to the maximum cant deficiency.
  - `vehicleTypeMaximumSpeed[integer]`: Part of the combination of maximum speed and maximum cant deficiency for which the vehicle was assessed. Corresponds to the maximum speed.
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
VehicleTypeConfigParameterSet:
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
      - VehicleTypeConfigParameterSet
      description: NGSI-LD Entity type. It must be equal to 'VehicleTypeConfigParameterSet'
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
    assessedCantDeficiency:
      type: integer
      description: Cant deficiency (maximum uncompensated lateral acceleration) for which the vehicle has been assessed. For dual gauge vehicles values for each gauge have to be indicated.
      x-ngsi:
        type: Property
    axleSpacingDistance:
      type: object
      description: 'Position of the axles along the unit. a: Distance between axles; b: Distance from end axle to the end of the nearest coupling plane; c: distance between two inside axles. Embeds era:AxleSpacing (source ''stub'' value class, not separately identified).'
      x-ngsi:
        type: Property
      properties:
        axleSpacingDistanceA:
          type: number
          description: 'Position of the axles along the unit: a: Distance between axles'
          x-ngsi:
            type: Property
        axleSpacingDistanceB:
          type: number
          description: 'Position of the axles along the unit: b: Distance from end axle to the end of the nearest coupling plane'
          x-ngsi:
            type: Property
        axleSpacingDistanceC:
          type: number
          description: 'Position of the axles along the unit: c: distance between two inside axles.'
          x-ngsi:
            type: Property
        axleSpacingExplanation:
          type: string
          description: Explanation of the values for a, b and c
          x-ngsi:
            type: Property
    catenaryMaxRatedCurrent:
      type: integer
      description: Maximum rated current from the catenary (to be indicated for each electrical energy supply system the vehicle is equipped for), given in A.
      x-ngsi:
        type: Property
    contactStripMaterial:
      type: string
      format: uri
      description: 'Indication of which contact strip materials are permitted to be used on the infrastructure or with which the vehicles (of the VehicleType) may be equipped with. (RINF/ERATV register parameter index: 1.1.1.2.3.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Contact strip materials'' SKOS concept scheme (http://data.europa.eu/949/concepts/contact-strip-materials/ContactStripMaterials), 52 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/contact-strip-materials/10
      - http://data.europa.eu/949/concepts/contact-strip-materials/20
      - http://data.europa.eu/949/concepts/contact-strip-materials/30
      - http://data.europa.eu/949/concepts/contact-strip-materials/40
      - http://data.europa.eu/949/concepts/contact-strip-materials/50
      - http://data.europa.eu/949/concepts/contact-strip-materials/60
      - http://data.europa.eu/949/concepts/contact-strip-materials/70
      - http://data.europa.eu/949/concepts/contact-strip-materials/80
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/1950-mm-sk-carbon-with-additive-material-1450-mm-it-si-carbon-with-additive-material-and-coated-with-copper
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/1950-mm-sk-carbon-with-additive-material-1450-mm-si-carbon-with-additive-material-and-coated-with-copper
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/and-coated-with-copper
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-and-copper-kasperowsy-type
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-and-steel
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-bh424c
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-loaded-copper-called-high-intensity
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-sk-85-cu
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-steel-grease
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-additive-material
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-additive-material-and-coated-with-copper
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-additive-material-sk01acu
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-cladded-copper
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-cladded-copper-kasperowski-type-
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-cladded-copper-steel-winter
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-copper-inserts
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbon-with-metal
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/carbone-con-inserti-in-rame
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/composite-carbon
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/copper
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/copper-and-steel
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/copper-steel
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/copper-the-locomotive-shall-be-equipped-with-carbon-contact-strips-before-13-06-2021
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/copper-with-additive-material
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/en-gjl-200
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/gemetalliseerd-kool
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/graphite
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/graphite-carbon
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/if-permitted-by-rinf-impregnated-carbon-with-cladded-copper-are-allowed
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/impregnated-carbon-with-additive-material
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/metalized-carbon
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/metallised-carbon-sk85-cu
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/metallized-carbon
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/mixed-material-kasperosky-type-
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/n-a-shoegear
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/n-a-third-rail-shoegear
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/none
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/not-applicable
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/plain-carbon
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/rh85m6
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/sk85acu
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/spheroidal-graphite-cast-iron
      - http://data.europa.eu/949/concepts/contact-strip-materials/eratv/steel-winter-
    emergencyBrakeProfile:
      type: object
      description: 'Emergency Brake: Stopping distance and deceleration profile for each load condition per design maximum speed. Embeds era:BrakingProfile (source ''stub'' value class, not separately identified).'
      x-ngsi:
        type: Relationship
      properties:
        profileDeceleration:
          type: number
          description: Maximum train deceleration given in m/s² for a certain braking profile, at design maximum speed.
          x-ngsi:
            type: Property
        profileLoadConditionMass:
          type: integer
          description: Load Condition mass defining the braking profile, at design maximum speed.
          x-ngsi:
            type: Property
        profileStoppingDistance:
          type: integer
          description: Maximum train stopping distance given in m for a certain braking profile, at design maximum speed.
          x-ngsi:
            type: Property
    energySupplyMaxPower:
      type: number
      description: Maximum power (to be indicated for each energy supply system the vehicle is equipped for), given in kW.
      x-ngsi:
        type: Property
    etcsBaselineCompatibility:
      type: string
      format: uri
      description: 'If the ETCS Baseline.Version is not fully compatible, it shall be indicated (use era:etcsBaselineIncompleteCompatibility for textual). Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    forConfiguration:
      type: string
      format: uri
      description: The configuration for which the ParameterSet or Restriction is valid.
      x-ngsi:
        type: Relationship
    hasAutomaticDroppingDevice:
      type: boolean
      description: Automatic dropping device (ADD) fitted (to be indicated for each energy supply system the vehicle is equipped for).
      x-ngsi:
        type: Property
    hasBrakingPerformance:
      type: object
      description: Braking performance of a vehicle type (configuration). Embeds era:BrakingPerformance (source 'stub' value class, not separately identified).
      x-ngsi:
        type: Property
      properties:
        serviceBrakingProfile:
          type: string
          format: uri
          description: 'Service Brake: Stopping distance and deceleration profile for specific load condition at design maximum speed.'
          x-ngsi:
            type: Relationship
        withBrakedMass:
          type: number
          description: Braked mass.
          x-ngsi:
            type: Property
        withBrakedMassPercentage:
          type: number
          description: Braked mass percentage (lambda).
          x-ngsi:
            type: Property
    hasCurrentLimitation:
      type: boolean
      description: Electric units equipped with power or current limitation function.
      x-ngsi:
        type: Property
    hasOCLChargeableTractionStorage:
      type: boolean
      description: Vehicle equipped with electric energy storage for traction purposes and with the function of charging with OCL at standstill.
      x-ngsi:
        type: Property
    hasOnboardEnergyMeasurement:
      type: boolean
      description: TSI conform energy meter for billing purposes installed on board.
      x-ngsi:
        type: Property
    hasParkingBrake:
      type: boolean
      description: Indicates if a vehicle type (configuration) has a parking brake.
      x-ngsi:
        type: Property
    hasVehicleTypeConfiguration:
      type: string
      format: uri
      description: It is used to link a vehicle type configuration set with a vehicle type configuration
      x-ngsi:
        type: Relationship
    hasWheelSlideProtectionSystem:
      type: boolean
      description: Indicates the presence of a wheel slide protection system.
      x-ngsi:
        type: Property
    massPerWheel:
      type: number
      description: Mass per wheel, given in kg.
      x-ngsi:
        type: Property
    maxCurrentStandstillPantograph:
      type: number
      description: 'Indication of the maximum allowable train current at standstill expressed in amperes. (RINF/ERATV register parameter index: 1.1.1.2.2.3, 1.2.2.0.6.1)'
      x-ngsi:
        type: Property
    maximumBrakeThermalEnergyCapacity:
      type: number
      description: Maximum brake thermal energy capacity given in kJ
      x-ngsi:
        type: Property
    maximumDesignSpeed:
      type: number
      description: Maximum design speed.
      x-ngsi:
        type: Property
    maximumLocomotivesCoupled:
      type: integer
      description: Maximum number of trainsets or locomotives coupled together in multiple operation.
      x-ngsi:
        type: Property
    minVehicleImpedance:
      type: string
      description: 'Impedance as defined in the specification referenced in Appendix A-1, index [D] (RINF/ERATV register parameter index: 1.1.1.3.4.2.2, 1.2.1.1.3.2.2)'
      x-ngsi:
        type: Property
    minimumContactWireHeight:
      type: number
      description: 'Indication of the minimum contact wire height expressed in metres. (RINF/ERATV register parameter index: 1.1.1.2.2.6)'
      x-ngsi:
        type: Property
    numberOfPantographsInContactWithOCL:
      type: integer
      description: Number of pantographs in contact with the overhead contact line (OCL) (to be indicated for each energy supply system the vehicle is equipped for).
      x-ngsi:
        type: Property
    quasiStaticGuidingForce:
      type: number
      description: Quasi-static guiding force (if exceeds the limit defined in TSI or not defined in the TSI), given in kN.
      x-ngsi:
        type: Property
    railInclination:
      type: string
      format: uri
      description: 'An angle defining the inclination of the head of a rail relative to the running surface. (RINF/ERATV register parameter index: 1.1.1.1.4.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Rail Inclinations'' SKOS concept scheme (http://data.europa.eu/949/concepts/rail-inclinations/RailInclinations), 22 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/rail-inclinations/0
      - http://data.europa.eu/949/concepts/rail-inclinations/10
      - http://data.europa.eu/949/concepts/rail-inclinations/20
      - http://data.europa.eu/949/concepts/rail-inclinations/25
      - http://data.europa.eu/949/concepts/rail-inclinations/30
      - http://data.europa.eu/949/concepts/rail-inclinations/40
      - http://data.europa.eu/949/concepts/rail-inclinations/50
      - http://data.europa.eu/949/concepts/rail-inclinations/60
      - http://data.europa.eu/949/concepts/rail-inclinations/70
      - http://data.europa.eu/949/concepts/rail-inclinations/80
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/100
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/110
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/120
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/130
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/140
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/150
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/160
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/170
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/180
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/20-30-40
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/20-40
      - http://data.europa.eu/949/concepts/rail-inclinations/eratv/40-20
    shortestDistanceBetweenPantographsInContactWithOCL:
      type: string
      description: Shortest distance between two pantographs in contact with the OCL (to be indicated for each energy supply system the vehicle is equipped for; to be indicated for single and, if applicable, multiple operation) (only if number of raised pantographs is more than 1).
      x-ngsi:
        type: Property
    totalVehicleMass:
      type: integer
      description: Total vehicle mass (for each vehicle of the unit), given in kg.
      x-ngsi:
        type: Property
    vehicleContactForce:
      type: number
      description: Mean contact force.
      x-ngsi:
        type: Property
    vehicleContactForceFormula:
      type: string
      description: Contact force formula.
      x-ngsi:
        type: Property
    vehiclePantographHead:
      type: string
      format: uri
      description: 'Pantograph head geometry (to be indicated for each energy supply system the vehicle is equipped for). Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''CompliantPantograph Heads'' SKOS concept scheme (http://data.europa.eu/949/concepts/compliant-pantograph-heads/CompliantPantographHeads), 6 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/compliant-pantograph-heads/10
      - http://data.europa.eu/949/concepts/compliant-pantograph-heads/20
      - http://data.europa.eu/949/concepts/compliant-pantograph-heads/30
      - http://data.europa.eu/949/concepts/compliant-pantograph-heads/40
      - http://data.europa.eu/949/concepts/compliant-pantograph-heads/50
      - http://data.europa.eu/949/concepts/compliant-pantograph-heads/eratv/40
    vehicleTypeMaximumSpeedAndCantDeficiency:
      type: object
      description: Relates the vehicle type with its values of maximum speed and cant deficiency. Embeds era:MaximumSpeedAndCantDeficiency (source 'stub' value class, not separately identified).
      x-ngsi:
        type: Property
      properties:
        vehicleTypeMaximumCantDeficiency:
          type: integer
          description: Part of the combination of maximum speed and maximum cant deficiency for which the vehicle was assessed. Corresponds to the maximum cant deficiency.
          x-ngsi:
            type: Property
        vehicleTypeMaximumSpeed:
          type: integer
          description: Part of the combination of maximum speed and maximum cant deficiency for which the vehicle was assessed. Corresponds to the maximum speed.
          x-ngsi:
            type: Property
  type: object
  description: 'Vehicle type configuration parameter set (era:VehicleTypeConfigParameterSet''s own definition, verbatim, in the source ontology): Stub class linking a VehicleTypeConfiguration (`era:forConfiguration`) with parameters of the VehicleType that depend on that configuration.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,ERATV,Railway,VehicleType
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeConfigParameterSet/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-eratv
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### VehicleTypeConfigParameterSet NGSI-v2 key-values Example

Here is an example of a VehicleTypeConfigParameterSet in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeConfigParameterSet:vtcps1",
  "type": "VehicleTypeConfigParameterSet",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "assessedCantDeficiency": 153,
  "axleSpacingDistance": {
    "axleSpacingDistanceA": 2500.0,
    "axleSpacingDistanceB": 2200.0,
    "axleSpacingDistanceC": 17500.0,
    "axleSpacingExplanation": "Standard bogie spacing"
  },
  "catenaryMaxRatedCurrent": 500,
  "contactStripMaterial": "http://data.europa.eu/949/concepts/contact-strip-materials/10",
  "emergencyBrakeProfile": {
    "profileDeceleration": 0.9,
    "profileLoadConditionMass": 48000,
    "profileStoppingDistance": 1100
  },
  "energySupplyMaxPower": 4000.0,
  "etcsBaselineCompatibility": "http://data.europa.eu/949/concepts/etcs-baseline-compatibility/Baseline3Release2",
  "forConfiguration": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1",
  "hasAutomaticDroppingDevice": true,
  "hasBrakingPerformance": {
    "serviceBrakingProfile": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
    "withBrakedMass": 56700.0,
    "withBrakedMassPercentage": 135.0
  },
  "hasCurrentLimitation": true,
  "hasOCLChargeableTractionStorage": true,
  "hasOnboardEnergyMeasurement": true,
  "hasParkingBrake": true,
  "hasVehicleTypeConfiguration": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1",
  "hasWheelSlideProtectionSystem": true,
  "massPerWheel": 850.0,
  "maxCurrentStandstillPantograph": 200.0,
  "maximumBrakeThermalEnergyCapacity": 3600.0,
  "maximumDesignSpeed": 160.0,
  "maximumLocomotivesCoupled": 2,
  "minVehicleImpedance": "Min Vehicle Impedance",
  "minimumContactWireHeight": 5.0,
  "numberOfPantographsInContactWithOCL": 2,
  "quasiStaticGuidingForce": 45.0,
  "railInclination": "http://data.europa.eu/949/concepts/rail-inclinations/0",
  "shortestDistanceBetweenPantographsInContactWithOCL": "200",
  "totalVehicleMass": 84000,
  "vehicleContactForce": 90.0,
  "vehicleContactForceFormula": "0.00097v + 70 (N), v in km/h",
  "vehiclePantographHead": "http://data.europa.eu/949/concepts/compliant-pantograph-heads/10",
  "vehicleTypeMaximumSpeedAndCantDeficiency": {
    "vehicleTypeMaximumCantDeficiency": 153,
    "vehicleTypeMaximumSpeed": 160
  }
}
```

</details>

#### VehicleTypeConfigParameterSet NGSI-v2 normalized Example

Here is an example of a VehicleTypeConfigParameterSet in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeConfigParameterSet:vtcps1",
  "type": "VehicleTypeConfigParameterSet",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "European Union Agency for Railways (ERA)"
  },
  "assessedCantDeficiency": {
    "type": "Number",
    "value": 153
  },
  "axleSpacingDistance": {
    "type": "StructuredValue",
    "value": {
      "axleSpacingDistanceA": 2500.0,
      "axleSpacingDistanceB": 2200.0,
      "axleSpacingDistanceC": 17500.0,
      "axleSpacingExplanation": "Standard bogie spacing"
    }
  },
  "catenaryMaxRatedCurrent": {
    "type": "Number",
    "value": 500
  },
  "contactStripMaterial": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/contact-strip-materials/10"
  },
  "emergencyBrakeProfile": {
    "type": "StructuredValue",
    "value": {
      "profileDeceleration": 0.9,
      "profileLoadConditionMass": 48000,
      "profileStoppingDistance": 1100
    }
  },
  "energySupplyMaxPower": {
    "type": "Number",
    "value": 4000.0
  },
  "etcsBaselineCompatibility": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-baseline-compatibility/Baseline3Release2"
  },
  "forConfiguration": {
    "type": "URL",
    "value": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1"
  },
  "hasAutomaticDroppingDevice": {
    "type": "Boolean",
    "value": true
  },
  "hasBrakingPerformance": {
    "type": "StructuredValue",
    "value": {
      "serviceBrakingProfile": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
      "withBrakedMass": 56700.0,
      "withBrakedMassPercentage": 135.0
    }
  },
  "hasCurrentLimitation": {
    "type": "Boolean",
    "value": true
  },
  "hasOCLChargeableTractionStorage": {
    "type": "Boolean",
    "value": true
  },
  "hasOnboardEnergyMeasurement": {
    "type": "Boolean",
    "value": true
  },
  "hasParkingBrake": {
    "type": "Boolean",
    "value": true
  },
  "hasVehicleTypeConfiguration": {
    "type": "URL",
    "value": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1"
  },
  "hasWheelSlideProtectionSystem": {
    "type": "Boolean",
    "value": true
  },
  "massPerWheel": {
    "type": "Number",
    "value": 850.0
  },
  "maxCurrentStandstillPantograph": {
    "type": "Number",
    "value": 200.0
  },
  "maximumBrakeThermalEnergyCapacity": {
    "type": "Number",
    "value": 3600.0
  },
  "maximumDesignSpeed": {
    "type": "Number",
    "value": 160.0
  },
  "maximumLocomotivesCoupled": {
    "type": "Number",
    "value": 2
  },
  "minVehicleImpedance": {
    "type": "Text",
    "value": "Min Vehicle Impedance"
  },
  "minimumContactWireHeight": {
    "type": "Number",
    "value": 5.0
  },
  "numberOfPantographsInContactWithOCL": {
    "type": "Number",
    "value": 2
  },
  "quasiStaticGuidingForce": {
    "type": "Number",
    "value": 45.0
  },
  "railInclination": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/rail-inclinations/0"
  },
  "shortestDistanceBetweenPantographsInContactWithOCL": {
    "type": "Text",
    "value": "200"
  },
  "totalVehicleMass": {
    "type": "Number",
    "value": 84000
  },
  "vehicleContactForce": {
    "type": "Number",
    "value": 90.0
  },
  "vehicleContactForceFormula": {
    "type": "Text",
    "value": "0.00097v + 70 (N), v in km/h"
  },
  "vehiclePantographHead": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/compliant-pantograph-heads/10"
  },
  "vehicleTypeMaximumSpeedAndCantDeficiency": {
    "type": "StructuredValue",
    "value": {
      "vehicleTypeMaximumCantDeficiency": 153,
      "vehicleTypeMaximumSpeed": 160
    }
  }
}
```

</details>

#### VehicleTypeConfigParameterSet NGSI-LD key-values Example

Here is an example of a VehicleTypeConfigParameterSet in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeConfigParameterSet:vtcps1",
  "type": "VehicleTypeConfigParameterSet",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "assessedCantDeficiency": 153,
  "axleSpacingDistance": {
    "axleSpacingDistanceA": 2500.0,
    "axleSpacingDistanceB": 2200.0,
    "axleSpacingDistanceC": 17500.0,
    "axleSpacingExplanation": "Standard bogie spacing"
  },
  "catenaryMaxRatedCurrent": 500,
  "contactStripMaterial": "http://data.europa.eu/949/concepts/contact-strip-materials/10",
  "emergencyBrakeProfile": {
    "profileDeceleration": 0.9,
    "profileLoadConditionMass": 48000,
    "profileStoppingDistance": 1100
  },
  "energySupplyMaxPower": 4000.0,
  "etcsBaselineCompatibility": "http://data.europa.eu/949/concepts/etcs-baseline-compatibility/Baseline3Release2",
  "forConfiguration": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1",
  "hasAutomaticDroppingDevice": true,
  "hasBrakingPerformance": {
    "serviceBrakingProfile": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
    "withBrakedMass": 56700.0,
    "withBrakedMassPercentage": 135.0
  },
  "hasCurrentLimitation": true,
  "hasOCLChargeableTractionStorage": true,
  "hasOnboardEnergyMeasurement": true,
  "hasParkingBrake": true,
  "hasVehicleTypeConfiguration": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1",
  "hasWheelSlideProtectionSystem": true,
  "massPerWheel": 850.0,
  "maxCurrentStandstillPantograph": 200.0,
  "maximumBrakeThermalEnergyCapacity": 3600.0,
  "maximumDesignSpeed": 160.0,
  "maximumLocomotivesCoupled": 2,
  "minVehicleImpedance": "Min Vehicle Impedance",
  "minimumContactWireHeight": 5.0,
  "numberOfPantographsInContactWithOCL": 2,
  "quasiStaticGuidingForce": 45.0,
  "railInclination": "http://data.europa.eu/949/concepts/rail-inclinations/0",
  "shortestDistanceBetweenPantographsInContactWithOCL": "200",
  "totalVehicleMass": 84000,
  "vehicleContactForce": 90.0,
  "vehicleContactForceFormula": "0.00097v + 70 (N), v in km/h",
  "vehiclePantographHead": "http://data.europa.eu/949/concepts/compliant-pantograph-heads/10",
  "vehicleTypeMaximumSpeedAndCantDeficiency": {
    "vehicleTypeMaximumCantDeficiency": 153,
    "vehicleTypeMaximumSpeed": 160
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeConfigParameterSet/context.jsonld"
  ]
}
```

</details>

#### VehicleTypeConfigParameterSet NGSI-LD normalized Example

Here is an example of a VehicleTypeConfigParameterSet in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeConfigParameterSet:vtcps1",
  "type": "VehicleTypeConfigParameterSet",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "European Union Agency for Railways (ERA)"
  },
  "assessedCantDeficiency": {
    "type": "Property",
    "value": 153
  },
  "axleSpacingDistance": {
    "type": "Property",
    "value": {
      "axleSpacingDistanceA": 2500.0,
      "axleSpacingDistanceB": 2200.0,
      "axleSpacingDistanceC": 17500.0,
      "axleSpacingExplanation": "Standard bogie spacing"
    }
  },
  "catenaryMaxRatedCurrent": {
    "type": "Property",
    "value": 500
  },
  "contactStripMaterial": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/contact-strip-materials/10"
  },
  "emergencyBrakeProfile": {
    "type": "Property",
    "value": {
      "profileDeceleration": 0.9,
      "profileLoadConditionMass": 48000,
      "profileStoppingDistance": 1100
    }
  },
  "energySupplyMaxPower": {
    "type": "Property",
    "value": 4000.0
  },
  "etcsBaselineCompatibility": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-baseline-compatibility/Baseline3Release2"
  },
  "forConfiguration": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1"
  },
  "hasAutomaticDroppingDevice": {
    "type": "Property",
    "value": true
  },
  "hasBrakingPerformance": {
    "type": "Property",
    "value": {
      "serviceBrakingProfile": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
      "withBrakedMass": 56700.0,
      "withBrakedMassPercentage": 135.0
    }
  },
  "hasCurrentLimitation": {
    "type": "Property",
    "value": true
  },
  "hasOCLChargeableTractionStorage": {
    "type": "Property",
    "value": true
  },
  "hasOnboardEnergyMeasurement": {
    "type": "Property",
    "value": true
  },
  "hasParkingBrake": {
    "type": "Property",
    "value": true
  },
  "hasVehicleTypeConfiguration": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1"
  },
  "hasWheelSlideProtectionSystem": {
    "type": "Property",
    "value": true
  },
  "massPerWheel": {
    "type": "Property",
    "value": 850.0
  },
  "maxCurrentStandstillPantograph": {
    "type": "Property",
    "value": 200.0
  },
  "maximumBrakeThermalEnergyCapacity": {
    "type": "Property",
    "value": 3600.0
  },
  "maximumDesignSpeed": {
    "type": "Property",
    "value": 160.0
  },
  "maximumLocomotivesCoupled": {
    "type": "Property",
    "value": 2
  },
  "minVehicleImpedance": {
    "type": "Property",
    "value": "Min Vehicle Impedance"
  },
  "minimumContactWireHeight": {
    "type": "Property",
    "value": 5.0
  },
  "numberOfPantographsInContactWithOCL": {
    "type": "Property",
    "value": 2
  },
  "quasiStaticGuidingForce": {
    "type": "Property",
    "value": 45.0
  },
  "railInclination": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/rail-inclinations/0"
  },
  "shortestDistanceBetweenPantographsInContactWithOCL": {
    "type": "Property",
    "value": "200"
  },
  "totalVehicleMass": {
    "type": "Property",
    "value": 84000
  },
  "vehicleContactForce": {
    "type": "Property",
    "value": 90.0
  },
  "vehicleContactForceFormula": {
    "type": "Property",
    "value": "0.00097v + 70 (N), v in km/h"
  },
  "vehiclePantographHead": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/compliant-pantograph-heads/10"
  },
  "vehicleTypeMaximumSpeedAndCantDeficiency": {
    "type": "Property",
    "value": {
      "vehicleTypeMaximumCantDeficiency": 153,
      "vehicleTypeMaximumSpeed": 160
    }
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeConfigParameterSet/context.jsonld"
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

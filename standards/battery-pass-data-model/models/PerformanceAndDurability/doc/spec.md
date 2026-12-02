<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PerformanceAndDurability
================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Battery performance and durability data model (Battery Pass Data Model aspect urn:samm:io.BatteryPass.Performance:1.2.1#PerformanceAndDurability. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Built as urn:ngsi-ld:&lt;type&gt;:&lt;battery passport id&gt;, the same suffix for every aspect of one passport.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PerformanceAndDurability'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `refGeneralProductInformation[uri]`: Not a Battery Pass term (Smart Data Models addition). Reference to the GeneralProductInformation entity of the same battery passport, which carries the product and passport identifiers. The Battery Pass aspects themselves have no shared identifier field; in the source they are tied together by the passport that contains them.
- `batteryTechnicalProperties[object]`: This property covers all perfromance related properties. Model: [urn:samm:io.BatteryPass.Performance:1.2.1#batteryTechnicalProperties](urn:samm:io.BatteryPass.Performance:1.2.1#batteryTechnicalProperties)
  - `originalPowerCapability[array]`: Pre-use power capability: Definition of power capability as given in Battery Regulation. Annex IV Part B, point 4 --&gt; measurement at 80 % and 20 % SoC required. This requirement may not be implementable for remaining power capability and power fade(see below). It, thus, should be reviewed together with SoC definition. DIN DKE Spec 99100 chapter reference: 6.7.3.2
  - `ratedMaximumPower[number]`: This data point describes the value of maximum permitted power the battery is rated for and reflects the data relevant for power limits. DIN DKE Spec 99100 chapter reference: 6.7.3.2 Units: 'kilowatt' (SAMM unit, as declared in the source).
  - `powerCapabilityRatio[number]`: Provides information on nominal/recommended charge rate (C-rate); equal to regulation definition
  - `ratedEnergy[number]`: The certified usable battery energy is the usable battery energy according to the procedure in the UN GTR No 22 as determined during the certification of the vehicle. DIN DKE Spec 99100 chapter reference: 6.7.2.5 Units: 'kilowattHour' (SAMM unit, as declared in the source).
  - `expectedNumberOfCycles[number]`: Expected battery lifetime expressed in cycles. The exception for non-cycle applications in Article 10 appears sensible, but is not included in the Annex XIII provision. The data attribute is defined by measurement conditions of the cycle-life test such as the C-Rate (see below) and the depth of discharge in the cycle-life test DIN DKE Spec 99100 chapter reference: 6.7.6.3 Units: 'cycle' (SAMM unit, as declared in the source).
  - `initialSelfDischarge[number]`: Initial self-discharge in % of capacity per unit of time in defined conditions (temperature range etc) as pre-use metric. DIN DKE Spec 99100 chapter reference: 6.7.4.6 Units: 'percentPerMonth' (SAMM unit, as declared in the source).
  - `roundtripEfficiency[number]`: Energy round trip efficiency is the ratio of the net energy delivered by a battery during a discharge test to the total energy required to restore the initial state of charge by a standard charge (see BattReg Annex IV (6)). DIN DKE Spec 99100 chapter reference: 6.7.4.2 Units: 'percent' (SAMM unit, as declared in the source).
  - `ratedCapacity[number]`: Rated capacity is the total number of ampere-hours (Ah) that can be withdrawn from a fully charged battery under reference conditions (see BattReg Annex IV (1)). DIN DKE Spec 99100 chapter reference: 6.7.2.2 Units: 'ampereHour' (SAMM unit, as declared in the source).
  - `initialInternalResistance[array]`: The battery passport can include additional information about the initial internal resistance on battery module level, if available. It should be defined and calculated analogously as the requirements on battery pack level above. DIN DKE Spec 99100 chapter reference: 6.7.5.2
  - `expectedLifetime[number]`: The battery passport must include information about the expected battery lifetime in calendar years. The update interval must be upon placement on the market and upon change of the battery status. DIN DKE Spec 99100 chapter reference: 6.7.6.2 Units: 'year' (SAMM unit, as declared in the source).
  - `cRate[number]`: As a non-mandatory data point the battery passport should include the ratio between nominal battery power in W and battery energy in Wh. It aims to provide an indication of the applicable discharge and charge rate in terms of rated capacity (C-rate) (see BattReg Annex IV Part B(2)). The update interval should be upon placement on the market and upon change of the battery status. DIN DKE Spec 99100 chapter reference: 6.7.3.6 Units: 'C' (SAMM unit, as declared in the source).
  - `nominalVoltage[number]`: Nominal voltage the battery is rated for. DIN DKE Spec 99100 chapter reference: 6.7.2.11 Units: 'volt' (SAMM unit, as declared in the source).
  - `minimumVoltage[number]`: Minimum voltage the battery is rated for. DIN DKE Spec 99100 chapter reference: 6.7.2.9 Units: 'volt' (SAMM unit, as declared in the source).
  - `maximumVoltage[number]`: Maximum voltage the battery is rated for. DIN DKE Spec 99100 chapter reference: 6.7.2.10 Units: 'volt' (SAMM unit, as declared in the source).
  - `capacityThresholdForExhaustion[number]`: The percentage of SOCE, above which the battery is still considered operational as EV battery in its current life, as provided by the economic operator. DIN DKE Spec 99100 chapter reference: 6.7.6.9 Units: 'percent' (SAMM unit, as declared in the source).
  - `lifetimeReferenceTest[uri]`: The exception for non-cycle applications as mentioned in Expected lifetime: Number of charge-discharge cycles should apply to this data attribute as well. DIN DKE Spec 99100 chapter reference: 6.7.6.5
  - `cRateLifeCycleTest[number]`: The C-rate should be provided separately for both the charge and discharge of the battery, if applicable. The exception for non-cycle applications as mentioned in Expected lifetime: Number of charge-discharge cycles should apply to this data attribute as well. DIN DKE Spec 99100 chapter reference: 6.7.6.6 Units: 'C' (SAMM unit, as declared in the source).
  - `temperatureRangeIdleState[object]`: Upper an lower boundary of the surrounding temperature range, which the battery can safely withstand. DIN DKE Spec 99100 chapter reference: 6.7.6.3-4
  - `roundTripEfficiencyAt50PercentCycleLife[number]`: Initial round trip energy efficiency shall be measured at reference conditions that include the specification of 50 % of cycle-life. Test methods and reference conditions should separately consider non-cycle applications and batteries with very long cycle-life. DIN DKE Spec 99100 chapter reference: 6.7.4.3 Units: 'percent' (SAMM unit, as declared in the source).
  - `roundTripEfficiencyFade[number]`: Energy round trip efficiency fade should be calculated using the initial round trip energy efficiency and remaining round trip energy efficiency following the formula below: RTEfade (x) = (1-RTE(x)) / RTEBOL 100 % where x is the aging parameter (e.g. storage time, number of cycles, etc.); RTE(x) is the round trip energy efficiency at aging parameter x; RTEBOL is the round trip energy efficiency at begin of life. DIN DKE Spec 99100 chapter reference: 6.7.4.5 Units: 'percent' (SAMM unit, as declared in the source).
  - `powerFade[number]`: Power fade (in %) means the decrease over time and upon usage in the amount of power that a battery can deliver at the rated voltage. (see BattReg Annex IV (4)). Power fade should be calculated using original and remaining power capability following the formula below: Pfade(x) = (1-P(x)) / PBOL 100 % where x is the aging parameter (e.g. storage time, number of cycles, etc.); P(x) is the power capability at aging parameter x; PBOL is the power capability at begin of life. DIN DKE Spec 99100 chapter reference: 6.7.3.4 Units: 'percent' (SAMM unit, as declared in the source).
- `batteryCondition[object]`: '- Expected battery lifetime expressed in cycles, and reference test used. - Their expected life-time under the reference conditions for which they have been designed in terms of cycles, except for non-cycle applications, and calendar years. Model: [urn:samm:io.BatteryPass.Performance:1.2.1#batteryCondition](urn:samm:io.BatteryPass.Performance:1.2.1#batteryCondition)
  - `energyThroughput[object]`: The data attribute should be reported as measured for further potential processing. In addition, the normalisation by capacity may add a further useful value that ensures comparability among battery sizes. DIN DKE Spec 99100 chapter reference: 6.7.6.7
  - `capacityThroughput[object]`: The data attribute should be reported as measured for further potential processing. In addition, the normalisation by capacity may add a further useful value that ensures comparability among battery sizes. DIN DKE Spec 99100 chapter reference: 6.7.6.8
  - `numberOfFullCycles[object]`: Number of (full) charging and discharging cycles. DIN DKE Spec 99100 chapter reference: 6.7.6.4
  - `stateOfCertifiedEnergy[object]`: Definition based on UNECE GTR 22: The measured or on-board UBE performance at a specific point in its lifetime, expressed as a percentage of the certified usable battery energy. DIN DKE Spec 99100 chapter reference: 6.7.2.7
  - `capacityFade[object]`: The capacity fade is the Decrease over time and upon usage in the amount of charge that a battery can deliver at the rated voltage, with respect to the original rated capacity (see BattReg Annex IV (2)) as declared by the manufacturer. DIN DKE Spec 99100 chapter reference: 6.7.2.4
  - `remainingEnergy[object]`: Definition from UNECE GTR 22, applicable only to EVs. The energy supplied by the battery from the beginning of the test procedure used for certification until the applicable break-off criterion of the test procedure used for certification is reached. DIN DKE Spec 99100 chapter reference: 6.7.2.6
  - `remainingCapacity[object]`: The in-use data attribute on capacity, corresponding with the definition of rated capacity. DIN DKE Spec 99100 chapter reference: 6.7.2.3
  - `negativeEvents[array]`: The battery passport must contain information and data resulting from its use such as accidents. DIN DKE Spec 99100 chapter reference: 6.7.8.4
  - `temperatureInformation[object]`: The battery passport must include periodically recorded information on the operating environmental conditions, including temperature. DIN DKE Spec 99100 chapter reference: 6.7.7.5 - 8
  - `remainingPowerCapability[object]`: '- Original power capability (in Watts) and limits, with temperature range when relevant. - The amount of energy that a battery is capable to provide over a given period of time under reference conditions. - Power capability at 80% and 20% state of charge. DIN DKE Spec 99100 chapter reference: 6.7.3.3
  - `evolutionOfSelfDischarge[object]`: Evolution of self-discharge rates is the change of self-discharge over time and usage, as percentage calculated from the initial and current self-discharge rate. DIN DKE Spec 99100 chapter reference: 6.7.4.8
  - `currentSelfDischargingRate[object]`: The current self-discharge rate is the change of the self-discharge rate in an idle state of the battery in reference conditions (temperature etc.) at aging parameter x, e.g. after a certain amount of storage time or, number of cycles. DIN DKE Spec 99100 chapter reference: 6.7.4.7
  - `internalResistanceIncrease[array]`: The internal resistance increase over time and upon usage should be defined based on the ratio of current and initial values as follows: Rincrease(x) = (R(x) - RBOL) / RBOL 100 % where x is the aging parameter (e.g. storage time, number of cycles, etc.;); R(x) is the internal resistance at the aging parameter x; and RBOL is the internal resistance at begin of life. The battery passport can include additional information about the internal resistance increase on battery cell and battery module level, if available. It should be defined and calculated analogously to the requirements on battery pack level above. DIN DKE Spec 99100 chapter reference: 6.7.5.3
  - `remainingRoundTripEnergyEfficiency[object]`: The battery passport shall include information, where possible, about the remaining round trip energy efficiency as information on the state of health of the battery The update frequency of remaining round trip energy efficiency should be aligned with the update frequency of round trip energy efficiency fade and should be provided upon change of the battery status. DIN DKE Spec 99100 chapter reference: 6.7.4.4
  - `stateOfCharge[object]`: The Battery Pass consortium proposes to change the definition to: available capacity in a battery expressed as a percentage of remaining capacity to reflect use of SoC in practice. DIN DKE Spec 99100 chapter reference: 6.7.2.8
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `batteryCondition`
- `batteryTechnicalProperties`
- `id`
- `refGeneralProductInformation`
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
PerformanceAndDurability:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity. Built as urn:ngsi-ld:<type>:<battery passport id>, the same suffix for every aspect of one passport.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PerformanceAndDurability
      description: NGSI-LD Entity type. It must be equal to 'PerformanceAndDurability'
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
    refGeneralProductInformation:
      type: string
      format: uri
      description: Not a Battery Pass term (Smart Data Models addition). Reference to the GeneralProductInformation entity of the same battery passport, which carries the product and passport identifiers. The Battery Pass aspects themselves have no shared identifier field; in the source they are tied together by the passport that contains them.
      x-ngsi:
        type: Relationship
    batteryTechnicalProperties:
      type: object
      description: This property covers all perfromance related properties
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.Performance:1.2.1#batteryTechnicalProperties
      properties:
        originalPowerCapability:
          type: array
          items:
            type: object
            properties:
              atSoC:
                type: number
                description: ''
                x-ngsi:
                  units: percent (SAMM unit, as declared in the source).
              powerCapabilityAt:
                type: number
                description: ''
                x-ngsi:
                  units: percent (SAMM unit, as declared in the source).
            required:
            - atSoC
            - powerCapabilityAt
          description: "Pre-use power capability: Definition of power capability as given in Battery Regulation. \nAnnex IV Part B, point 4 --> measurement at 80 % and 20 % SoC required. This requirement may not be implementable for remaining power capability and power fade(see below). It, thus, should be reviewed together with SoC definition.\n\nDIN DKE Spec 99100 chapter reference: 6.7.3.2"
        ratedMaximumPower:
          type: number
          description: |-
            This data point describes the value of maximum permitted power the battery is rated for and reflects the data relevant for power limits.

            DIN DKE Spec 99100 chapter reference: 6.7.3.2 Units: 'kilowatt' (SAMM unit, as declared in the source).
        powerCapabilityRatio:
          type: number
          description: Provides information on nominal/recommended charge rate (C-rate); equal to regulation definition
          x-ngsi:
            units: percent (SAMM unit, as declared in the source).
        ratedEnergy:
          type: number
          description: |-
            The certified usable battery energy is the usable battery energy according to the procedure in the UN GTR No 22 as determined during the certification of the vehicle.

            DIN DKE Spec 99100 chapter reference: 6.7.2.5 Units: 'kilowattHour' (SAMM unit, as declared in the source).
        expectedNumberOfCycles:
          type: number
          minimum: -9223372036854775808
          maximum: 9223372036854775807
          description: |-
            Expected battery lifetime expressed in cycles.
            The exception for non-cycle applications in Article 10 appears sensible, but is not included in the Annex XIII provision.
            The data attribute is defined by measurement conditions of the cycle-life test such as the C-Rate (see below) and the depth of discharge in the cycle-life test

            DIN DKE Spec 99100 chapter reference: 6.7.6.3 Units: 'cycle' (SAMM unit, as declared in the source).
        initialSelfDischarge:
          type: number
          description: "Initial self-discharge in % of capacity per unit of time in defined conditions (temperature range etc) as pre-use metric. \n\nDIN DKE Spec 99100 chapter reference: 6.7.4.6 Units: 'percentPerMonth' (SAMM unit, as declared in the source)."
        roundtripEfficiency:
          type: number
          description: |-
            Energy round trip efficiency is the ratio of the net energy delivered by a battery during a discharge test to the total energy required to restore the initial state of charge by a standard charge (see BattReg Annex IV (6)).

            DIN DKE Spec 99100 chapter reference: 6.7.4.2 Units: 'percent' (SAMM unit, as declared in the source).
        ratedCapacity:
          type: number
          description: |-
            Rated capacity is the total number of ampere-hours (Ah) that can be withdrawn from a fully charged battery under reference conditions (see BattReg Annex IV (1)).

            DIN DKE Spec 99100 chapter reference: 6.7.2.2 Units: 'ampereHour' (SAMM unit, as declared in the source).
        initialInternalResistance:
          type: array
          items:
            description: The internal resistance is ´┐¢a quotient of change of voltage of a battery by the corresponding change in discharge current under specified conditions´┐¢ (IEV 482 03 36).
            type: object
            properties:
              ohmicResistance:
                type: number
                description: "Initial (Pre-Use) internal resistance on battery pack level. \n\nDefinition of internal resistance should differ from regulation definition, as opposition is not an electrotechnical term and may be based on IEV 131-12-04: internal resistance means the absolute value of the quotient of the voltage drop between the terminals by the electric current increase in the battery circuit during a current pulse Units: 'ohm' (SAMM unit, as declared in the source)."
              batteryComponent:
                type: string
                enum:
                - pack
                - module
                - cell
            required:
            - ohmicResistance
            - batteryComponent
          description: |-
            The battery passport can include additional information about the initial internal resistance on battery module level, if available. It should be defined and calculated analogously as the requirements on battery pack level above.

            DIN DKE Spec 99100 chapter reference: 6.7.5.2
        expectedLifetime:
          type: number
          minimum: -32768
          maximum: 32767
          description: |-
            The battery passport must include information about the expected battery lifetime in calendar years.

            The update interval must be upon placement on the market and upon change of the battery status.

            DIN DKE Spec 99100 chapter reference: 6.7.6.2 Units: 'year' (SAMM unit, as declared in the source).
        cRate:
          type: number
          description: |-
            As a non-mandatory data point the battery passport should include the ratio between nominal battery power in W and battery energy in Wh. It aims to provide an indication of the applicable discharge and charge rate in terms of rated capacity (C-rate) (see BattReg Annex IV Part B(2)).

            The update interval should be upon placement on the market and upon change of the battery status.

            DIN DKE Spec 99100 chapter reference: 6.7.3.6 Units: 'C' (SAMM unit, as declared in the source).
        nominalVoltage:
          type: number
          description: |-
            Nominal voltage the battery is rated for.

            DIN DKE Spec 99100 chapter reference: 6.7.2.11 Units: 'volt' (SAMM unit, as declared in the source).
        minimumVoltage:
          type: number
          description: |-
            Minimum voltage the battery is rated for.

            DIN DKE Spec 99100 chapter reference: 6.7.2.9 Units: 'volt' (SAMM unit, as declared in the source).
        maximumVoltage:
          type: number
          description: |-
            Maximum voltage the battery is rated for.

            DIN DKE Spec 99100 chapter reference: 6.7.2.10 Units: 'volt' (SAMM unit, as declared in the source).
        capacityThresholdForExhaustion:
          type: number
          description: |-
            The percentage of SOCE, above which the battery is still considered operational as EV battery in its current life, as provided by the economic operator.

            DIN DKE Spec 99100 chapter reference: 6.7.6.9 Units: 'percent' (SAMM unit, as declared in the source).
        lifetimeReferenceTest:
          type: string
          format: uri
          description: |-
            The exception for non-cycle applications as mentioned in Expected lifetime: Number of charge-discharge cycles should apply to this data attribute as well.

            DIN DKE Spec 99100 chapter reference: 6.7.6.5
        cRateLifeCycleTest:
          type: number
          description: |-
            The C-rate should be provided separately for both the charge and discharge of the battery, if applicable.

            The exception for non-cycle applications as mentioned in Expected lifetime: Number of charge-discharge cycles should apply to this data attribute as well.

            DIN DKE Spec 99100 chapter reference: 6.7.6.6 Units: 'C' (SAMM unit, as declared in the source).
        temperatureRangeIdleState:
          type: object
          properties:
            minimum:
              type: number
              maximum: 200.0
              minimum: -100.0
              description: lower temperature range
              x-ngsi:
                units: degreeCelsius (SAMM unit, as declared in the source).
            maximum:
              type: number
              maximum: 200.0
              minimum: -100.0
              description: upper temperature range
              x-ngsi:
                units: degreeCelsius (SAMM unit, as declared in the source).
          required:
          - minimum
          - maximum
          description: "Upper an lower boundary of the surrounding temperature range, which the battery can safely withstand. \n\nDIN DKE Spec 99100 chapter reference: 6.7.6.3-4"
        roundTripEfficiencyAt50PercentCycleLife:
          type: number
          description: |-
            Initial round trip energy efficiency shall be measured at reference conditions that include the specification of 50 % of cycle-life.

            Test methods and reference conditions should separately consider non-cycle applications and batteries with very long cycle-life.

            DIN DKE Spec 99100 chapter reference: 6.7.4.3 Units: 'percent' (SAMM unit, as declared in the source).
        roundTripEfficiencyFade:
          type: number
          description: "Energy round trip efficiency fade should be calculated using the initial round trip energy efficiency and remaining round trip energy efficiency following the formula below:\n\nRTEfade (x) = (1-RTE(x)) / RTEBOL  100 % \nwhere\nx \tis the aging parameter (e.g. storage time, number of cycles, etc.);\nRTE(x) \tis the round trip energy efficiency at aging parameter x;\nRTEBOL \tis the round trip energy efficiency at begin of life.\n\nDIN DKE Spec 99100 chapter reference: 6.7.4.5 Units: 'percent' (SAMM unit, as declared in the source)."
        powerFade:
          type: number
          description: "Power fade (in %) means the decrease over time and upon usage in the amount of power that a battery can deliver at the rated voltage. (see BattReg Annex IV (4)).\n\nPower fade should be calculated using original and remaining power capability following the formula below:\nPfade(x) = (1-P(x)) / PBOL 100 % \nwhere\nx \tis the aging parameter (e.g. storage time, number of cycles, etc.);\nP(x) \tis the power capability at aging parameter x;\nPBOL \tis the power capability at begin of life.\n\nDIN DKE Spec 99100 chapter reference: 6.7.3.4 Units: 'percent' (SAMM unit, as declared in the source)."
      required:
      - originalPowerCapability
      - ratedMaximumPower
      - powerCapabilityRatio
      - ratedEnergy
      - expectedNumberOfCycles
      - initialSelfDischarge
      - roundtripEfficiency
      - ratedCapacity
      - initialInternalResistance
      - expectedLifetime
      - nominalVoltage
      - minimumVoltage
      - maximumVoltage
      - capacityThresholdForExhaustion
      - lifetimeReferenceTest
      - cRateLifeCycleTest
      - temperatureRangeIdleState
      - roundTripEfficiencyAt50PercentCycleLife
      - roundTripEfficiencyFade
      - powerFade
    batteryCondition:
      description: |-
        '- Expected battery lifetime expressed in cycles, and reference test used.
        - Their expected life-time under the reference conditions for which they have been designed in terms of cycles, except for non-cycle applications, and calendar years.
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.Performance:1.2.1#batteryCondition
      type: object
      properties:
        energyThroughput:
          type: object
          properties:
            energyThroughputValue:
              type: number
              description: ''
              x-ngsi:
                units: kilowattHour (SAMM unit, as declared in the source).
            lastUpdate:
              type: string
              pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
              description: Timestamp for dynamic data attributes show the last update time.
          required:
          - energyThroughputValue
          - lastUpdate
          description: |-
            The data attribute should be reported as measured for further potential processing. In addition, the normalisation by capacity may add a further useful value that ensures comparability among battery sizes.

            DIN DKE Spec 99100 chapter reference: 6.7.6.7
        capacityThroughput:
          description: |-
            The data attribute should be reported as measured for further potential processing. In addition, the normalisation by capacity may add a further useful value that ensures comparability among battery sizes.

            DIN DKE Spec 99100 chapter reference: 6.7.6.8
          type: object
          properties:
            capacityThroughputValue:
              type: number
              description: ''
              x-ngsi:
                units: ampereHour (SAMM unit, as declared in the source).
            lastUpdate:
              type: string
              pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
              description: Timestamp for dynamic data attributes show the last update time.
          required:
          - capacityThroughputValue
          - lastUpdate
        numberOfFullCycles:
          description: |-
            Number of (full) charging and discharging cycles.

            DIN DKE Spec 99100 chapter reference: 6.7.6.4
          type: object
          properties:
            numberOfFullCyclesValue:
              type: number
              description: ''
              x-ngsi:
                units: cycle (SAMM unit, as declared in the source).
            lastUpdate:
              type: string
              pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
              description: Timestamp for dynamic data attributes show the last update time.
          required:
          - numberOfFullCyclesValue
          - lastUpdate
        stateOfCertifiedEnergy:
          type: object
          properties:
            stateOfCertifiedEnergyValue:
              type: number
              description: ''
              x-ngsi:
                units: percent (SAMM unit, as declared in the source).
            lastUpdate:
              type: string
              pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
              description: Timestamp for dynamic data attributes show the last update time.
          required:
          - stateOfCertifiedEnergyValue
          - lastUpdate
          description: |-
            Definition based on UNECE GTR 22: The measured or on-board UBE performance at a specific point in its lifetime, expressed as a percentage of the certified usable battery energy.

            DIN DKE Spec 99100 chapter reference: 6.7.2.7
        capacityFade:
          type: object
          properties:
            capacityFadeValue:
              type: number
              description: ''
              x-ngsi:
                units: percent (SAMM unit, as declared in the source).
            lastUpdate:
              type: string
              pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
              description: Timestamp for dynamic data attributes show the last update time.
          required:
          - capacityFadeValue
          - lastUpdate
          description: |-
            The capacity fade is the Decrease over time and upon usage in the amount of charge that a battery can deliver at the rated voltage, with respect to the original rated capacity (see BattReg Annex IV (2)) as declared by the manufacturer.

            DIN DKE Spec 99100 chapter reference: 6.7.2.4
        remainingEnergy:
          type: object
          properties:
            remainingEnergyValue:
              type: number
              description: ''
              x-ngsi:
                units: kilowattHour (SAMM unit, as declared in the source).
            lastUpdate:
              type: string
              pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
              description: Timestamp for dynamic data attributes show the last update time.
          required:
          - remainingEnergyValue
          - lastUpdate
          description: |-
            Definition from UNECE GTR 22, applicable only to EVs.
            The energy supplied by the battery from the beginning of the test procedure used for certification until the applicable break-off criterion of the test procedure used for certification is reached.

            DIN DKE Spec 99100 chapter reference: 6.7.2.6
        remainingCapacity:
          type: object
          properties:
            remainingCapacityValue:
              type: number
              description: ''
              x-ngsi:
                units: kilowattHour (SAMM unit, as declared in the source).
            lastUpdate:
              type: string
              pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
              description: Timestamp for dynamic data attributes show the last update time.
          required:
          - remainingCapacityValue
          - lastUpdate
          description: |-
            The in-use data attribute on capacity, corresponding with the definition of rated capacity.

            DIN DKE Spec 99100 chapter reference: 6.7.2.3
        negativeEvents:
          type: array
          items:
            type: object
            properties:
              negativeEvent:
                type: string
                description: Negative event, such as an accident. No further definition provided by regulation.
              lastUpdate:
                type: string
                pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
                description: Timestamp for dynamic data attributes show the last update time.
            required:
            - negativeEvent
            - lastUpdate
          description: "The battery passport must contain information and data resulting from its use such as accidents. \n\nDIN DKE Spec 99100 chapter reference: 6.7.8.4"
        temperatureInformation:
          type: object
          properties:
            timeExtremeHighTemp:
              type: number
              description: Cumulated time spent above the given upper boundary of temperature
              x-ngsi:
                units: minuteUnitOfTime (SAMM unit, as declared in the source).
            timeExtremeLowTemp:
              type: number
              description: Cumulated time spent below the given lower boundary of temperature
              x-ngsi:
                units: minuteUnitOfTime (SAMM unit, as declared in the source).
            timeExtremeHighTempCharging:
              type: number
              description: Cumulated time spent above the given upper boundary of temperature during Charging
              x-ngsi:
                units: minuteUnitOfTime (SAMM unit, as declared in the source).
            timeExtremeLowTempCharging:
              type: number
              description: Cumulated time spent below the given lower boundary of temperature during charging
              x-ngsi:
                units: minuteUnitOfTime (SAMM unit, as declared in the source).
            lastUpdate:
              type: string
              pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
              description: Timestamp for dynamic data attributes show the last update time.
          required:
          - timeExtremeHighTemp
          - timeExtremeLowTemp
          - timeExtremeHighTempCharging
          - timeExtremeLowTempCharging
          - lastUpdate
          description: |-
            The battery passport must include periodically recorded information on the operating environmental conditions, including temperature.

            DIN DKE Spec 99100 chapter reference: 6.7.7.5 - 8
        remainingPowerCapability:
          type: object
          properties:
            remainingPowerCapabilityValue:
              type: object
              properties:
                atSoC:
                  type: number
                  description: ''
                  x-ngsi:
                    units: percent (SAMM unit, as declared in the source).
                powerCapabilityAt:
                  type: number
                  description: ''
                  x-ngsi:
                    units: percent (SAMM unit, as declared in the source).
              required:
              - atSoC
              - powerCapabilityAt
            lastUpdate:
              type: string
              pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
              description: Timestamp for dynamic data attributes show the last update time.
          required:
          - remainingPowerCapabilityValue
          - lastUpdate
          description: |-
            '- Original power capability (in Watts) and limits, with temperature range when relevant.
            - The amount of energy that a battery is capable to provide over a given period of time under reference conditions.
            - Power capability at 80% and 20% state of charge.

            DIN DKE Spec 99100 chapter reference: 6.7.3.3
        evolutionOfSelfDischarge:
          type: object
          properties:
            evolutionOfSelfDischargeValue:
              type: number
              description: ''
              x-ngsi:
                units: percent (SAMM unit, as declared in the source).
            lastUpdate:
              type: string
              pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
              description: Timestamp for dynamic data attributes show the last update time.
          required:
          - evolutionOfSelfDischargeValue
          - lastUpdate
          description: |-
            Evolution of self-discharge rates is the change of self-discharge over time and usage, as percentage calculated from the initial and current self-discharge rate.

            DIN DKE Spec 99100 chapter reference: 6.7.4.8
        currentSelfDischargingRate:
          type: object
          properties:
            currentSelfDischargingRateValue:
              type: number
              description: ''
              x-ngsi:
                units: percent (SAMM unit, as declared in the source).
            lastUpdate:
              type: string
              pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
              description: Timestamp for dynamic data attributes show the last update time.
          required:
          - currentSelfDischargingRateValue
          - lastUpdate
          description: |-
            The current self-discharge rate is the change of the self-discharge rate in an idle state of the battery in reference conditions (temperature etc.) at aging parameter x, e.g. after a certain amount of storage time or, number of cycles.

            DIN DKE Spec 99100 chapter reference: 6.7.4.7
        internalResistanceIncrease:
          type: array
          items:
            type: object
            properties:
              internalResistanceIncreaseValue:
                type: number
                description: ''
                x-ngsi:
                  units: percent (SAMM unit, as declared in the source).
              lastUpdate:
                type: string
                pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
                description: Timestamp for dynamic data attributes show the last update time.
              batteryComponent:
                type: string
                enum:
                - pack
                - module
                - cell
            required:
            - internalResistanceIncreaseValue
            - lastUpdate
            - batteryComponent
          description: "The internal resistance increase over time and upon usage should be defined based on the ratio of current and initial values as follows:\nRincrease(x) = (R(x)  - RBOL) / RBOL  100 %\nwhere\nx \tis the aging parameter (e.g. storage time, number of cycles, etc.;);\nR(x)\tis the internal resistance at the aging parameter x; and\nRBOL\tis the internal resistance at begin of life.\n\nThe battery passport can include additional information about the internal resistance increase on battery cell and battery module level, if available. It should be defined and calculated analogously to the requirements on battery pack level above.\n\nDIN DKE Spec 99100 chapter reference: 6.7.5.3"
        remainingRoundTripEnergyEfficiency:
          type: object
          properties:
            remainingRoundTripEnergyEfficiencyValue:
              type: number
              description: ''
              x-ngsi:
                units: percent (SAMM unit, as declared in the source).
            lastUpdate:
              type: string
              pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
              description: Timestamp for dynamic data attributes show the last update time.
          required:
          - remainingRoundTripEnergyEfficiencyValue
          - lastUpdate
          description: "The battery passport shall include information, where possible, about the remaining round trip energy efficiency as information on the state of health of the battery \n\nThe update frequency of remaining round trip energy efficiency should be aligned with the update frequency of round trip energy efficiency fade and should be provided upon change of the battery status.\n\nDIN DKE Spec 99100 chapter reference: 6.7.4.4"
        stateOfCharge:
          type: object
          properties:
            stateOfChargeValue:
              type: number
              description: ''
              x-ngsi:
                units: percent (SAMM unit, as declared in the source).
            lastUpdate:
              type: string
              pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
              description: Timestamp for dynamic data attributes show the last update time.
          required:
          - stateOfChargeValue
          - lastUpdate
          description: "The Battery Pass consortium proposes to change the definition to: available capacity in a battery expressed as a percentage of remaining capacity to reflect use of SoC in practice.  \n\nDIN DKE Spec 99100 chapter reference: 6.7.2.8"
      required:
      - energyThroughput
      - capacityThroughput
      - numberOfFullCycles
      - stateOfCertifiedEnergy
      - capacityFade
      - remainingEnergy
      - remainingCapacity
      - negativeEvents
      - temperatureInformation
      - remainingPowerCapability
      - evolutionOfSelfDischarge
      - currentSelfDischargingRate
      - internalResistanceIncrease
      - remainingRoundTripEnergyEfficiency
      - stateOfCharge
  type: object
  description: Battery performance and durability data model (Battery Pass Data Model aspect urn:samm:io.BatteryPass.Performance:1.2.1#PerformanceAndDurability. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)
  required:
  - id
  - type
  - batteryTechnicalProperties
  - batteryCondition
  - refGeneralProductInformation
  x-version: 0.0.1
  x-model-tags: BatteryPass,BatteryPassport,DigitalProductPassport,EUBatteryRegulation,SAMM,DIN-DKE-SPEC-99100
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/PerformanceAndDurability/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### PerformanceAndDurability NGSI-v2 key-values Example

Here is an example of a PerformanceAndDurability in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PerformanceAndDurability:bmwk-123456687678",
  "type": "PerformanceAndDurability",
  "refGeneralProductInformation": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "batteryTechnicalProperties": {
    "ratedCapacity": 240.0,
    "ratedEnergy": 95.0,
    "nominalVoltage": 396.0,
    "minimumVoltage": 302.0,
    "maximumVoltage": 453.0,
    "ratedMaximumPower": 250.0,
    "powerCapabilityRatio": 100.0,
    "originalPowerCapability": [
      {
        "atSoC": 80.0,
        "powerCapabilityAt": 100.0
      },
      {
        "atSoC": 20.0,
        "powerCapabilityAt": 72.0
      }
    ],
    "expectedNumberOfCycles": 2000,
    "expectedLifetime": 10,
    "cRate": 1.0,
    "cRateLifeCycleTest": 0.33,
    "initialSelfDischarge": 2.0,
    "roundtripEfficiency": 95.0,
    "roundTripEfficiencyAt50PercentCycleLife": 93.0,
    "roundTripEfficiencyFade": 2.1,
    "powerFade": 3.0,
    "initialInternalResistance": [
      {
        "batteryComponent": "pack",
        "ohmicResistance": 0.085
      },
      {
        "batteryComponent": "cell",
        "ohmicResistance": 0.0007
      }
    ],
    "capacityThresholdForExhaustion": 70.0,
    "lifetimeReferenceTest": "https://www.example.com/battery-passport/123456687678/lifetime-reference-test.pdf",
    "temperatureRangeIdleState": {
      "minimum": -20.0,
      "maximum": 45.0
    }
  },
  "batteryCondition": {
    "stateOfCharge": {
      "stateOfChargeValue": 64.0,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "stateOfCertifiedEnergy": {
      "stateOfCertifiedEnergyValue": 96.5,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "remainingEnergy": {
      "remainingEnergyValue": 91.7,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "remainingCapacity": {
      "remainingCapacityValue": 91.7,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "capacityFade": {
      "capacityFadeValue": 3.4,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "energyThroughput": {
      "energyThroughputValue": 21470.0,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "capacityThroughput": {
      "capacityThroughputValue": 54220.0,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "numberOfFullCycles": {
      "numberOfFullCyclesValue": 226,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "remainingPowerCapability": {
      "remainingPowerCapabilityValue": {
        "atSoC": 80.0,
        "powerCapabilityAt": 96.0
      },
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "remainingRoundTripEnergyEfficiency": {
      "remainingRoundTripEnergyEfficiencyValue": 93.8,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "evolutionOfSelfDischarge": {
      "evolutionOfSelfDischargeValue": 0.3,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "currentSelfDischargingRate": {
      "currentSelfDischargingRateValue": 2.3,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "internalResistanceIncrease": [
      {
        "batteryComponent": "pack",
        "internalResistanceIncreaseValue": 6.5,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      }
    ],
    "temperatureInformation": {
      "timeExtremeHighTemp": 42,
      "timeExtremeLowTemp": 310,
      "timeExtremeHighTempCharging": 5,
      "timeExtremeLowTempCharging": 18,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "negativeEvents": [
      {
        "negativeEvent": "Deep discharge: cell voltage below 2.5 V after 5 months parked; BMS isolated the pack",
        "lastUpdate": "2026-10-12T07:15:00+02:00"
      }
    ]
  },
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (temperatureRangeIdleState minimum/maximum bounds only); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
}
```

</details>

#### PerformanceAndDurability NGSI-v2 normalized Example

Here is an example of a PerformanceAndDurability in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PerformanceAndDurability:bmwk-123456687678",
  "type": "PerformanceAndDurability",
  "refGeneralProductInformation": {
    "type": "URL",
    "value": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678"
  },
  "batteryTechnicalProperties": {
    "type": "StructuredValue",
    "value": {
      "ratedCapacity": 240.0,
      "ratedEnergy": 95.0,
      "nominalVoltage": 396.0,
      "minimumVoltage": 302.0,
      "maximumVoltage": 453.0,
      "ratedMaximumPower": 250.0,
      "powerCapabilityRatio": 100.0,
      "originalPowerCapability": [
        {
          "atSoC": 80.0,
          "powerCapabilityAt": 100.0
        },
        {
          "atSoC": 20.0,
          "powerCapabilityAt": 72.0
        }
      ],
      "expectedNumberOfCycles": 2000,
      "expectedLifetime": 10,
      "cRate": 1.0,
      "cRateLifeCycleTest": 0.33,
      "initialSelfDischarge": 2.0,
      "roundtripEfficiency": 95.0,
      "roundTripEfficiencyAt50PercentCycleLife": 93.0,
      "roundTripEfficiencyFade": 2.1,
      "powerFade": 3.0,
      "initialInternalResistance": [
        {
          "batteryComponent": "pack",
          "ohmicResistance": 0.085
        },
        {
          "batteryComponent": "cell",
          "ohmicResistance": 0.0007
        }
      ],
      "capacityThresholdForExhaustion": 70.0,
      "lifetimeReferenceTest": "https://www.example.com/battery-passport/123456687678/lifetime-reference-test.pdf",
      "temperatureRangeIdleState": {
        "minimum": -20.0,
        "maximum": 45.0
      }
    }
  },
  "batteryCondition": {
    "type": "StructuredValue",
    "value": {
      "stateOfCharge": {
        "stateOfChargeValue": 64.0,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "stateOfCertifiedEnergy": {
        "stateOfCertifiedEnergyValue": 96.5,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "remainingEnergy": {
        "remainingEnergyValue": 91.7,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "remainingCapacity": {
        "remainingCapacityValue": 91.7,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "capacityFade": {
        "capacityFadeValue": 3.4,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "energyThroughput": {
        "energyThroughputValue": 21470.0,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "capacityThroughput": {
        "capacityThroughputValue": 54220.0,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "numberOfFullCycles": {
        "numberOfFullCyclesValue": 226,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "remainingPowerCapability": {
        "remainingPowerCapabilityValue": {
          "atSoC": 80.0,
          "powerCapabilityAt": 96.0
        },
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "remainingRoundTripEnergyEfficiency": {
        "remainingRoundTripEnergyEfficiencyValue": 93.8,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "evolutionOfSelfDischarge": {
        "evolutionOfSelfDischargeValue": 0.3,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "currentSelfDischargingRate": {
        "currentSelfDischargingRateValue": 2.3,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "internalResistanceIncrease": [
        {
          "batteryComponent": "pack",
          "internalResistanceIncreaseValue": 6.5,
          "lastUpdate": "2026-11-01T09:30:00+01:00"
        }
      ],
      "temperatureInformation": {
        "timeExtremeHighTemp": 42,
        "timeExtremeLowTemp": 310,
        "timeExtremeHighTempCharging": 5,
        "timeExtremeLowTempCharging": 18,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "negativeEvents": [
        {
          "negativeEvent": "Deep discharge: cell voltage below 2.5 V after 5 months parked; BMS isolated the pack",
          "lastUpdate": "2026-10-12T07:15:00+02:00"
        }
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (temperatureRangeIdleState minimum/maximum bounds only); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain."
  },
  "dataProvider": {
    "type": "Text",
    "value": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
  }
}
```

</details>

#### PerformanceAndDurability NGSI-LD key-values Example

Here is an example of a PerformanceAndDurability in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PerformanceAndDurability:bmwk-123456687678",
  "type": "PerformanceAndDurability",
  "refGeneralProductInformation": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "batteryTechnicalProperties": {
    "ratedCapacity": 240.0,
    "ratedEnergy": 95.0,
    "nominalVoltage": 396.0,
    "minimumVoltage": 302.0,
    "maximumVoltage": 453.0,
    "ratedMaximumPower": 250.0,
    "powerCapabilityRatio": 100.0,
    "originalPowerCapability": [
      {
        "atSoC": 80.0,
        "powerCapabilityAt": 100.0
      },
      {
        "atSoC": 20.0,
        "powerCapabilityAt": 72.0
      }
    ],
    "expectedNumberOfCycles": 2000,
    "expectedLifetime": 10,
    "cRate": 1.0,
    "cRateLifeCycleTest": 0.33,
    "initialSelfDischarge": 2.0,
    "roundtripEfficiency": 95.0,
    "roundTripEfficiencyAt50PercentCycleLife": 93.0,
    "roundTripEfficiencyFade": 2.1,
    "powerFade": 3.0,
    "initialInternalResistance": [
      {
        "batteryComponent": "pack",
        "ohmicResistance": 0.085
      },
      {
        "batteryComponent": "cell",
        "ohmicResistance": 0.0007
      }
    ],
    "capacityThresholdForExhaustion": 70.0,
    "lifetimeReferenceTest": "https://www.example.com/battery-passport/123456687678/lifetime-reference-test.pdf",
    "temperatureRangeIdleState": {
      "minimum": -20.0,
      "maximum": 45.0
    }
  },
  "batteryCondition": {
    "stateOfCharge": {
      "stateOfChargeValue": 64.0,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "stateOfCertifiedEnergy": {
      "stateOfCertifiedEnergyValue": 96.5,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "remainingEnergy": {
      "remainingEnergyValue": 91.7,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "remainingCapacity": {
      "remainingCapacityValue": 91.7,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "capacityFade": {
      "capacityFadeValue": 3.4,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "energyThroughput": {
      "energyThroughputValue": 21470.0,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "capacityThroughput": {
      "capacityThroughputValue": 54220.0,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "numberOfFullCycles": {
      "numberOfFullCyclesValue": 226,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "remainingPowerCapability": {
      "remainingPowerCapabilityValue": {
        "atSoC": 80.0,
        "powerCapabilityAt": 96.0
      },
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "remainingRoundTripEnergyEfficiency": {
      "remainingRoundTripEnergyEfficiencyValue": 93.8,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "evolutionOfSelfDischarge": {
      "evolutionOfSelfDischargeValue": 0.3,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "currentSelfDischargingRate": {
      "currentSelfDischargingRateValue": 2.3,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "internalResistanceIncrease": [
      {
        "batteryComponent": "pack",
        "internalResistanceIncreaseValue": 6.5,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      }
    ],
    "temperatureInformation": {
      "timeExtremeHighTemp": 42,
      "timeExtremeLowTemp": 310,
      "timeExtremeHighTempCharging": 5,
      "timeExtremeLowTempCharging": 18,
      "lastUpdate": "2026-11-01T09:30:00+01:00"
    },
    "negativeEvents": [
      {
        "negativeEvent": "Deep discharge: cell voltage below 2.5 V after 5 months parked; BMS isolated the pack",
        "lastUpdate": "2026-10-12T07:15:00+02:00"
      }
    ]
  },
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (temperatureRangeIdleState minimum/maximum bounds only); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/PerformanceAndDurability/context.jsonld"
  ]
}
```

</details>

#### PerformanceAndDurability NGSI-LD normalized Example

Here is an example of a PerformanceAndDurability in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PerformanceAndDurability:bmwk-123456687678",
  "type": "PerformanceAndDurability",
  "refGeneralProductInformation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678"
  },
  "batteryTechnicalProperties": {
    "type": "Property",
    "value": {
      "ratedCapacity": 240.0,
      "ratedEnergy": 95.0,
      "nominalVoltage": 396.0,
      "minimumVoltage": 302.0,
      "maximumVoltage": 453.0,
      "ratedMaximumPower": 250.0,
      "powerCapabilityRatio": 100.0,
      "originalPowerCapability": [
        {
          "atSoC": 80.0,
          "powerCapabilityAt": 100.0
        },
        {
          "atSoC": 20.0,
          "powerCapabilityAt": 72.0
        }
      ],
      "expectedNumberOfCycles": 2000,
      "expectedLifetime": 10,
      "cRate": 1.0,
      "cRateLifeCycleTest": 0.33,
      "initialSelfDischarge": 2.0,
      "roundtripEfficiency": 95.0,
      "roundTripEfficiencyAt50PercentCycleLife": 93.0,
      "roundTripEfficiencyFade": 2.1,
      "powerFade": 3.0,
      "initialInternalResistance": [
        {
          "batteryComponent": "pack",
          "ohmicResistance": 0.085
        },
        {
          "batteryComponent": "cell",
          "ohmicResistance": 0.0007
        }
      ],
      "capacityThresholdForExhaustion": 70.0,
      "lifetimeReferenceTest": "https://www.example.com/battery-passport/123456687678/lifetime-reference-test.pdf",
      "temperatureRangeIdleState": {
        "minimum": -20.0,
        "maximum": 45.0
      }
    }
  },
  "batteryCondition": {
    "type": "Property",
    "value": {
      "stateOfCharge": {
        "stateOfChargeValue": 64.0,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "stateOfCertifiedEnergy": {
        "stateOfCertifiedEnergyValue": 96.5,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "remainingEnergy": {
        "remainingEnergyValue": 91.7,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "remainingCapacity": {
        "remainingCapacityValue": 91.7,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "capacityFade": {
        "capacityFadeValue": 3.4,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "energyThroughput": {
        "energyThroughputValue": 21470.0,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "capacityThroughput": {
        "capacityThroughputValue": 54220.0,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "numberOfFullCycles": {
        "numberOfFullCyclesValue": 226,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "remainingPowerCapability": {
        "remainingPowerCapabilityValue": {
          "atSoC": 80.0,
          "powerCapabilityAt": 96.0
        },
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "remainingRoundTripEnergyEfficiency": {
        "remainingRoundTripEnergyEfficiencyValue": 93.8,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "evolutionOfSelfDischarge": {
        "evolutionOfSelfDischargeValue": 0.3,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "currentSelfDischargingRate": {
        "currentSelfDischargingRateValue": 2.3,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "internalResistanceIncrease": [
        {
          "batteryComponent": "pack",
          "internalResistanceIncreaseValue": 6.5,
          "lastUpdate": "2026-11-01T09:30:00+01:00"
        }
      ],
      "temperatureInformation": {
        "timeExtremeHighTemp": 42,
        "timeExtremeLowTemp": 310,
        "timeExtremeHighTempCharging": 5,
        "timeExtremeLowTempCharging": 18,
        "lastUpdate": "2026-11-01T09:30:00+01:00"
      },
      "negativeEvents": [
        {
          "negativeEvent": "Deep discharge: cell voltage below 2.5 V after 5 months parked; BMS isolated the pack",
          "lastUpdate": "2026-10-12T07:15:00+02:00"
        }
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (temperatureRangeIdleState minimum/maximum bounds only); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain."
  },
  "dataProvider": {
    "type": "Property",
    "value": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/PerformanceAndDurability/context.jsonld"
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

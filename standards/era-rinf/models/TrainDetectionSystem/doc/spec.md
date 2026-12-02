<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: TrainDetectionSystem
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Train Detection System (era:TrainDetectionSystem's own definition, verbatim, in the source ontology): Safety system used to detect the presence of vehicles on the railway track.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'TrainDetectionSystem'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `frequencyBandsForDetection[uri]`: Bands of the frequency management of the train detection systems as defined in the TSI CCS, and in the specific cases or technical documents referred to in Article 13 of TSI CCS when they are available. (RINF register parameter index: 1.1.1.3.4.2, 1.2.1.1.3.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Frequency bands for detection, one collection for axle counters, one for track circuits.' SKOS concept scheme (http://data.europa.eu/949/concepts/train-detection/FrequencyBandsForDetection), 29 concepts, enumerated below from era-skos.
- `maximumInterferenceCurrent[number]`: Maximum interference current limits allowed for track circuits for a defined frequency band. (RINF register parameter index: 1.1.1.3.4.2.1, 1.2.1.1.3.2.1)
- `maximumInterferenceCurrentEvaluation[string]`: Maximum interference current limits allowed for track circuits for a defined frequency band. (RINF register parameter index: 1.1.1.3.4.2.1, 1.2.1.1.3.2.1)
- `minVehicleImpedance[object]`: Impedance as defined in the specification referenced in Appendix A-1, index [D] (RINF register parameter index: 1.1.1.3.4.2.2, 1.2.1.1.3.2.2) Embeds era:MinVehicleImpedance (source 'stub' value class, not separately identified).
  - `minImpedanceFrequency[number]`: 
  - `minImpedanceResistance[number]`: 
  - `minVehicleImpedanceVoltages[uri]`: Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
  - `minVehicleInputCapacitance[number]`: 
  - `minVehicleInputImpedance[number]`: 
- `tdsFrenchTrainDetectionSystemLimitation[object]`: Specific for route compatibility check on French network. (RINF register parameter index: 1.1.1.3.7.1.4, 1.2.1.1.6.3) Embeds era:FrenchTrainDetectionSystemLimitation (source 'stub' value class, not separately identified).
  - `frenchTrainDetectionSystemLimitationApplicable[boolean]`: Part of the section with train detection limitation that indicates if it is applicable. Only for the French network.
  - `frenchTrainDetectionSystemLimitationNumber[uri]`: Part of the section with train detection limitation that indicates the type of train detection limitation. Specific for route compatibility check on French network. Sections with: [1] Tonnage circulated per track is inferior to 15000 tons/day/track [2] Directional Interlocking [3] 45-second delay for directional interlocking [4] Installation with track circuit announcement [5] Absence of a shunting assistance pedal in the normal direction of circulation for non-reversible double track lines [6] Absence of a shunting assistance pedal regardless of the direction of traffic for single track lines and tracks for two way working [7] Absence of a pedal announcement mechanism [8] 45-second delay for specific announcement reset devices Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `tdsMaximumMagneticField[object]`: The maximum magnetic field limits allowed for axle counters (in dB µA/m) for a defined frequency band. It should be provided in 3 directions. (RINF register parameter index: 1.1.1.3.4.2.3, 1.2.1.1.3.2.3) Embeds era:MaximumMagneticField (source 'stub' value class, not separately identified).
  - `maximumMagneticFieldDirectionX[integer]`: The maximum magnetic field limits allowed for axle counters (in dB µA/m) for a defined frequency band. Direction X.
  - `maximumMagneticFieldDirectionY[integer]`: The maximum magnetic field limits allowed for axle counters (in dB µA/m) for a defined frequency band. Direction Y.
  - `maximumMagneticFieldDirectionZ[integer]`: The maximum magnetic field limits allowed for axle counters (in dB µA/m) for a defined frequency band. Direction Z.
- `trainDetectionSystemSpecificCheck[uri]`: Reference to the technical specification of train detection system, in accordance with the specification referenced in Appendix A-1, index [D] (RINF register parameter index: 1.1.1.3.7.1.2, 1.2.1.1.6.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Train Detection Systems Specific Checks' SKOS concept scheme (http://data.europa.eu/949/concepts/train-detection-specific-checks/TrainDetectionSystemsSpecificChecks), 278 concepts, enumerated below from era-skos.
- `trainDetectionSystemSpecificCheckDocument[uri]`: Electronic document from the IM stored by the Agency with precise values in accordance with TSI CCS Article13 and the specification referenced in Appendix A-1, index [D], for the specific check to be performed for train detection systems identified in parameter Type of track circuits or axle counters to which specific checks are needed. (RINF register parameter index: 1.1.1.3.7.1.3, 1.2.1.1.6.2)
- `trainDetectionSystemType[uri]`: Indication of types of train detection systems installed. (RINF register parameter index: 1.1.1.3.7.1.1, 1.2.1.1.3.1.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Train Detection Systems' SKOS concept scheme (http://data.europa.eu/949/concepts/train-detection/TrainDetectionSystems), 4 concepts, enumerated below from era-skos.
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
TrainDetectionSystem:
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
      - TrainDetectionSystem
      description: NGSI-LD Entity type. It must be equal to 'TrainDetectionSystem'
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
    frequencyBandsForDetection:
      type: string
      format: uri
      description: 'Bands of the frequency management of the train detection systems as defined in the TSI CCS, and in the specific cases or technical documents referred to in Article 13 of TSI CCS when they are available. (RINF register parameter index: 1.1.1.3.4.2, 1.2.1.1.3.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Frequency bands for detection, one collection for axle counters, one for track circuits.'' SKOS concept scheme (http://data.europa.eu/949/concepts/train-detection/FrequencyBandsForDetection), 29 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/train-detection/A0_TC
      - http://data.europa.eu/949/concepts/train-detection/A10_TC
      - http://data.europa.eu/949/concepts/train-detection/A11_TC
      - http://data.europa.eu/949/concepts/train-detection/A1_AC
      - http://data.europa.eu/949/concepts/train-detection/A1_TC
      - http://data.europa.eu/949/concepts/train-detection/A2_AC
      - http://data.europa.eu/949/concepts/train-detection/A2_TC
      - http://data.europa.eu/949/concepts/train-detection/A3_AC
      - http://data.europa.eu/949/concepts/train-detection/A3_TC
      - http://data.europa.eu/949/concepts/train-detection/A4_TC
      - http://data.europa.eu/949/concepts/train-detection/A5_TC
      - http://data.europa.eu/949/concepts/train-detection/A6_TC
      - http://data.europa.eu/949/concepts/train-detection/A7_TC
      - http://data.europa.eu/949/concepts/train-detection/A8_TC
      - http://data.europa.eu/949/concepts/train-detection/A9_TC
      - http://data.europa.eu/949/concepts/train-detection/B1_TC
      - http://data.europa.eu/949/concepts/train-detection/B2_TC
      - http://data.europa.eu/949/concepts/train-detection/B3_TC
      - http://data.europa.eu/949/concepts/train-detection/C10_TC
      - http://data.europa.eu/949/concepts/train-detection/C11_TC
      - http://data.europa.eu/949/concepts/train-detection/C1_TC
      - http://data.europa.eu/949/concepts/train-detection/C2_TC
      - http://data.europa.eu/949/concepts/train-detection/C3_TC
      - http://data.europa.eu/949/concepts/train-detection/C4_TC
      - http://data.europa.eu/949/concepts/train-detection/C5_TC
      - http://data.europa.eu/949/concepts/train-detection/C6_TC
      - http://data.europa.eu/949/concepts/train-detection/C7_TC
      - http://data.europa.eu/949/concepts/train-detection/C8_TC
      - http://data.europa.eu/949/concepts/train-detection/C9_TC
    maximumInterferenceCurrent:
      type: number
      description: 'Maximum interference current limits allowed for track circuits for a defined frequency band. (RINF register parameter index: 1.1.1.3.4.2.1, 1.2.1.1.3.2.1)'
      x-ngsi:
        type: Property
    maximumInterferenceCurrentEvaluation:
      type: string
      description: 'Maximum interference current limits allowed for track circuits for a defined frequency band. (RINF register parameter index: 1.1.1.3.4.2.1, 1.2.1.1.3.2.1)'
      x-ngsi:
        type: Property
    minVehicleImpedance:
      type: object
      description: 'Impedance as defined in the specification referenced in Appendix A-1, index [D] (RINF register parameter index: 1.1.1.3.4.2.2, 1.2.1.1.3.2.2) Embeds era:MinVehicleImpedance (source ''stub'' value class, not separately identified).'
      x-ngsi:
        type: Property
      properties:
        minImpedanceFrequency:
          type: number
          description: ''
          x-ngsi:
            type: Property
        minImpedanceResistance:
          type: number
          description: ''
          x-ngsi:
            type: Property
        minVehicleImpedanceVoltages:
          type: string
          format: uri
          description: 'Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
          x-ngsi:
            type: Property
        minVehicleInputCapacitance:
          type: number
          description: ''
          x-ngsi:
            type: Property
        minVehicleInputImpedance:
          type: number
          description: ''
          x-ngsi:
            type: Property
    tdsFrenchTrainDetectionSystemLimitation:
      type: object
      description: 'Specific for route compatibility check on French network. (RINF register parameter index: 1.1.1.3.7.1.4, 1.2.1.1.6.3) Embeds era:FrenchTrainDetectionSystemLimitation (source ''stub'' value class, not separately identified).'
      x-ngsi:
        type: Property
      properties:
        frenchTrainDetectionSystemLimitationApplicable:
          type: boolean
          description: Part of the section with train detection limitation that indicates if it is applicable. Only for the French network.
          x-ngsi:
            type: Property
        frenchTrainDetectionSystemLimitationNumber:
          type: string
          format: uri
          description: |-
            Part of the section with train detection limitation that indicates the type of train detection limitation.

            Specific for route compatibility check on French network.

            Sections with:
            [1] Tonnage circulated per track is inferior to 15000 tons/day/track
            [2] Directional Interlocking
            [3] 45-second delay for directional interlocking
            [4] Installation with track circuit announcement
            [5] Absence of a shunting assistance pedal in the normal direction of circulation for non-reversible double track lines
            [6] Absence of a shunting assistance pedal regardless of the direction of traffic for single track lines and tracks for two way working
            [7] Absence of a pedal announcement mechanism
            [8] 45-second delay for specific announcement reset devices Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
          x-ngsi:
            type: Property
    tdsMaximumMagneticField:
      type: object
      description: |-
        The maximum magnetic field limits allowed for axle counters (in dB µA/m) for a defined frequency band.
        It should be provided in 3 directions. (RINF register parameter index: 1.1.1.3.4.2.3, 1.2.1.1.3.2.3) Embeds era:MaximumMagneticField (source 'stub' value class, not separately identified).
      x-ngsi:
        type: Property
      properties:
        maximumMagneticFieldDirectionX:
          type: integer
          description: The maximum magnetic field limits allowed for axle counters (in dB µA/m) for a defined frequency band. Direction X.
          x-ngsi:
            type: Property
        maximumMagneticFieldDirectionY:
          type: integer
          description: The maximum magnetic field limits allowed for axle counters (in dB µA/m) for a defined frequency band. Direction Y.
          x-ngsi:
            type: Property
        maximumMagneticFieldDirectionZ:
          type: integer
          description: The maximum magnetic field limits allowed for axle counters (in dB µA/m) for a defined frequency band. Direction Z.
          x-ngsi:
            type: Property
    trainDetectionSystemSpecificCheck:
      type: string
      format: uri
      description: 'Reference to the technical specification of train detection system, in accordance with the specification referenced in Appendix A-1, index [D] (RINF register parameter index: 1.1.1.3.7.1.2, 1.2.1.1.6.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Train Detection Systems Specific Checks'' SKOS concept scheme (http://data.europa.eu/949/concepts/train-detection-specific-checks/TrainDetectionSystemsSpecificChecks), 278 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/AT_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/AT_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/AT_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/AT_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/AT_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/AT_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/AT_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BE_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BE_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_AC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_AC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_AC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_AC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_AC_160
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_AC_170
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_AC_180
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_AC_190
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_AC_200
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_AC_210
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_TC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/BG_TC_160
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/CH_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/CH_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/CZ_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/CZ_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/CZ_AC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/CZ_AC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/CZ_AC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_AC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_AC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_AC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_AC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_AC_160
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_AC_170
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_AC_180
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_AC_190
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_AC_200
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_LP_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_LP_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_LP_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_160
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_170
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_180
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_190
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_200
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_210
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_220
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_230
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_240
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_TC_250
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_WS_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_WS_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_WS_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_WS_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_WS_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_WS_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_WS_160
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_WS_170
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_WS_180
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/DE_WS_190
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/EE_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/EE_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/EE_AC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/EE_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/EE_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/EL_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/EL_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/EL_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/EL_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_AC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_AC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_AC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_AC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_AC_160
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_AC_170
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_AC_180
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_160
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_170
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_180
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_190
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_200
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_210
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_220
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_230
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_240
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_250
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_260
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_270
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/ES_TC_280
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/FI_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/FI_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/FI_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/FI_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/FI_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/FR_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/FR_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/FR_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/FR_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/FR_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/FR_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/FR_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_AC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_160
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_170
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_180
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_190
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_200
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_210
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_220
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_230
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_240
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_TC_250
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_WS_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_WS_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HR_WS_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HU_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HU_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HU_AC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HU_AC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HU_AC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HU_AC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HU_LP_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HU_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HU_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/HU_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IE_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IE_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_AC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_160
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_170
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_180
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_190
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_200
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_210
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_220
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_TC_230
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/IT_WS_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LT_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LT_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LT_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LT_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LU_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LU_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LU_LP_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LU_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LU_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LU_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LU_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LU_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LV_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LV_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LV_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LV_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LV_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LV_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/LV_TC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/NL_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/NL_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/NL_AC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/NL_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/NL_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/NL_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/NL_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/NL_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/NotApplicable
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/PL_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/PL_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/PL_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/PL_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/PT_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/PT_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/PT_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/PT_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/PT_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/PT_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/PT_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/PT_TC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_AC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_AC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_AC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_AC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_AC_160
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_TC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_TC_160
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/RO_TC_170
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SE_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SI_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SI_AC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SI_AC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SI_AC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SI_AC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SI_AC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SI_AC_160
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SI_LP_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SI_LP_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SI_LP_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_AC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_150
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_160
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_170
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_180
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_190
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_200
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_210
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_220
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_230
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_240
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_250
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_260
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_270
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_280
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_290
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/SK_TC_300
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/10
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/100
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/110
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/120
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/130
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/140
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/20
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/30
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/40
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/50
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/60
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/70
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/80
      - http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/90
    trainDetectionSystemSpecificCheckDocument:
      type: string
      format: uri
      description: 'Electronic document from the IM stored by the Agency with precise values in accordance with TSI CCS Article13 and the specification referenced in Appendix A-1, index [D], for the specific check to be performed for train detection systems identified in parameter Type of track circuits or axle counters to which specific checks are needed. (RINF register parameter index: 1.1.1.3.7.1.3, 1.2.1.1.6.2)'
      x-ngsi:
        type: Relationship
    trainDetectionSystemType:
      type: string
      format: uri
      description: 'Indication of types of train detection systems installed. (RINF register parameter index: 1.1.1.3.7.1.1, 1.2.1.1.3.1.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Train Detection Systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/train-detection/TrainDetectionSystems), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/train-detection/10
      - http://data.europa.eu/949/concepts/train-detection/20
      - http://data.europa.eu/949/concepts/train-detection/30
      - http://data.europa.eu/949/concepts/train-detection/eratv/axle-counters
  type: object
  description: 'Train Detection System (era:TrainDetectionSystem''s own definition, verbatim, in the source ontology): Safety system used to detect the presence of vehicles on the railway track.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/TrainDetectionSystem/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### TrainDetectionSystem NGSI-v2 key-values Example

Here is an example of a TrainDetectionSystem in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrainDetectionSystem:t1-tds",
  "type": "TrainDetectionSystem",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "frequencyBandsForDetection": "http://data.europa.eu/949/concepts/train-detection/A0_TC",
  "maximumInterferenceCurrent": 200.0,
  "maximumInterferenceCurrentEvaluation": "Maximum Interference Current Evaluation",
  "minVehicleImpedance": {
    "minImpedanceFrequency": 50.0,
    "minImpedanceResistance": 10.0,
    "minVehicleImpedanceVoltages": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
    "minVehicleInputCapacitance": 10.0,
    "minVehicleInputImpedance": 10.0
  },
  "tdsFrenchTrainDetectionSystemLimitation": {
    "frenchTrainDetectionSystemLimitationApplicable": true,
    "frenchTrainDetectionSystemLimitationNumber": "https://rinf.data.era.europa.eu/documents/doc1.pdf"
  },
  "tdsMaximumMagneticField": {
    "maximumMagneticFieldDirectionX": 10,
    "maximumMagneticFieldDirectionY": 10,
    "maximumMagneticFieldDirectionZ": 10
  },
  "trainDetectionSystemSpecificCheck": "http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/10",
  "trainDetectionSystemSpecificCheckDocument": "urn:ngsi-ld:Document:doc1",
  "trainDetectionSystemType": "http://data.europa.eu/949/concepts/train-detection/10"
}
```

</details>

#### TrainDetectionSystem NGSI-v2 normalized Example

Here is an example of a TrainDetectionSystem in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrainDetectionSystem:t1-tds",
  "type": "TrainDetectionSystem",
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
  "frequencyBandsForDetection": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/train-detection/A0_TC"
  },
  "maximumInterferenceCurrent": {
    "type": "Number",
    "value": 200.0
  },
  "maximumInterferenceCurrentEvaluation": {
    "type": "Text",
    "value": "Maximum Interference Current Evaluation"
  },
  "minVehicleImpedance": {
    "type": "StructuredValue",
    "value": {
      "minImpedanceFrequency": 50.0,
      "minImpedanceResistance": 10.0,
      "minVehicleImpedanceVoltages": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
      "minVehicleInputCapacitance": 10.0,
      "minVehicleInputImpedance": 10.0
    }
  },
  "tdsFrenchTrainDetectionSystemLimitation": {
    "type": "StructuredValue",
    "value": {
      "frenchTrainDetectionSystemLimitationApplicable": true,
      "frenchTrainDetectionSystemLimitationNumber": "https://rinf.data.era.europa.eu/documents/doc1.pdf"
    }
  },
  "tdsMaximumMagneticField": {
    "type": "StructuredValue",
    "value": {
      "maximumMagneticFieldDirectionX": 10,
      "maximumMagneticFieldDirectionY": 10,
      "maximumMagneticFieldDirectionZ": 10
    }
  },
  "trainDetectionSystemSpecificCheck": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/10"
  },
  "trainDetectionSystemSpecificCheckDocument": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "trainDetectionSystemType": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/train-detection/10"
  }
}
```

</details>

#### TrainDetectionSystem NGSI-LD key-values Example

Here is an example of a TrainDetectionSystem in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrainDetectionSystem:t1-tds",
  "type": "TrainDetectionSystem",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "frequencyBandsForDetection": "http://data.europa.eu/949/concepts/train-detection/A0_TC",
  "maximumInterferenceCurrent": 200.0,
  "maximumInterferenceCurrentEvaluation": "Maximum Interference Current Evaluation",
  "minVehicleImpedance": {
    "minImpedanceFrequency": 50.0,
    "minImpedanceResistance": 10.0,
    "minVehicleImpedanceVoltages": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
    "minVehicleInputCapacitance": 10.0,
    "minVehicleInputImpedance": 10.0
  },
  "tdsFrenchTrainDetectionSystemLimitation": {
    "frenchTrainDetectionSystemLimitationApplicable": true,
    "frenchTrainDetectionSystemLimitationNumber": "https://rinf.data.era.europa.eu/documents/doc1.pdf"
  },
  "tdsMaximumMagneticField": {
    "maximumMagneticFieldDirectionX": 10,
    "maximumMagneticFieldDirectionY": 10,
    "maximumMagneticFieldDirectionZ": 10
  },
  "trainDetectionSystemSpecificCheck": "http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/10",
  "trainDetectionSystemSpecificCheckDocument": "urn:ngsi-ld:Document:doc1",
  "trainDetectionSystemType": "http://data.europa.eu/949/concepts/train-detection/10",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/TrainDetectionSystem/context.jsonld"
  ]
}
```

</details>

#### TrainDetectionSystem NGSI-LD normalized Example

Here is an example of a TrainDetectionSystem in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrainDetectionSystem:t1-tds",
  "type": "TrainDetectionSystem",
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
  "frequencyBandsForDetection": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/train-detection/A0_TC"
  },
  "maximumInterferenceCurrent": {
    "type": "Property",
    "value": 200.0
  },
  "maximumInterferenceCurrentEvaluation": {
    "type": "Property",
    "value": "Maximum Interference Current Evaluation"
  },
  "minVehicleImpedance": {
    "type": "Property",
    "value": {
      "minImpedanceFrequency": 50.0,
      "minImpedanceResistance": 10.0,
      "minVehicleImpedanceVoltages": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
      "minVehicleInputCapacitance": 10.0,
      "minVehicleInputImpedance": 10.0
    }
  },
  "tdsFrenchTrainDetectionSystemLimitation": {
    "type": "Property",
    "value": {
      "frenchTrainDetectionSystemLimitationApplicable": true,
      "frenchTrainDetectionSystemLimitationNumber": "https://rinf.data.era.europa.eu/documents/doc1.pdf"
    }
  },
  "tdsMaximumMagneticField": {
    "type": "Property",
    "value": {
      "maximumMagneticFieldDirectionX": 10,
      "maximumMagneticFieldDirectionY": 10,
      "maximumMagneticFieldDirectionZ": 10
    }
  },
  "trainDetectionSystemSpecificCheck": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/train-detection-specific-checks/eratv/10"
  },
  "trainDetectionSystemSpecificCheckDocument": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "trainDetectionSystemType": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/train-detection/10"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/TrainDetectionSystem/context.jsonld"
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

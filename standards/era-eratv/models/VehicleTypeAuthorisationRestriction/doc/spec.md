<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VehicleTypeAuthorisationRestriction
===========================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-eratv)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Vehicle Type Authorisation Restriction (era:VehicleTypeAuthorisationRestriction's own definition, verbatim, in the source ontology): Restrictions, like coded and non-coded conditions for use, to be taken into account in the context of a Vehicle (Type) Authorisation. The restrictions are recorded by the Authorising Entities, possibly deduced during underlying verification and certification processes by competent bodies, and if possible are documented with a link to the legal reference and sections therein. In most cases, the Restriction will be dependent of a VehicleTypeConfiguration. Inherits attributes from era:Restriction (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VehicleTypeAuthorisationRestriction'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `isConditionBasedRestriction[boolean]`: The values to be mentioned are the ones defined in the issued vehicle type authorisation and/or vehicle authorisation for placing on the market.
- `isTimeBasedRestriction[boolean]`: Some issued authorisation can include time-limited conditions for use. Time limitation is not a data provided by the applicant but a consequence of an authorisation decision (see Art 46(6) or regulation 2018/545)
- `legacyRadioSystem[uri]`: Indication of radio legacy systems installed. (RINF/ERATV register parameter index: 1.1.1.3.6.1, 1.2.1.1.5.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Legacy Radio Systems' SKOS concept scheme (http://data.europa.eu/949/concepts/legacy-radio-systems/LegacyRadioSystems), 133 concepts, enumerated below from era-skos.
- `nonCodedRestrictions[string]`: Groups the non-coded restrictions, as a set of sentences. Can be used for any subClassOf `era:Restriction`.
- `protectionLegacySystem[uri]`: Indication of which class B system is installed. (RINF/ERATV register parameter index: 1.1.1.3.5.3, 1.2.1.1.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Train Protection Legacy Systems' SKOS concept scheme (http://data.europa.eu/949/concepts/train-protection-legacy-systems/TrainProtectionLegacySystems), 136 concepts, enumerated below from era-skos.
- `trainDetectionSystemType[uri]`: Indication of types of train detection systems installed. (RINF/ERATV register parameter index: 1.1.1.3.7.1.1, 1.2.1.1.3.1.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Train Detection Systems' SKOS concept scheme (http://data.europa.eu/949/concepts/train-detection/TrainDetectionSystems), 4 concepts, enumerated below from era-skos.
- `wheelSetGauge[uri]`: A single value expressed in millimetres that identifies the track gauge. (RINF/ERATV register parameter index: 1.1.1.1.4.1, 1.2.1.0.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Nominal Track Gauges' SKOS concept scheme (http://data.europa.eu/949/concepts/nominal-track-gauges/NominalTrackGauges), 8 concepts, enumerated below from era-skos.
- `etcsEquipmentOnBoardLevel[uri]`: ETCS equipment on-board and its level. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS Equipment Levels' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/ETCSEquipmentLevels), 17 concepts, enumerated below from era-skos.
- `forConfiguration[uri]`: The configuration for which the ParameterSet or Restriction is valid.
- `gaugingProfile[uri]`: Gauges as defined in European standard or other local gauges, including lower or upper part. (RINF/ERATV register parameter index: 1.1.1.1.3.1.1, 1.2.1.0.3.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Gauging Profiles' SKOS concept scheme (http://data.europa.eu/949/concepts/gaugings/GaugingProfiles), 101 concepts, enumerated below from era-skos.
- `hasStrictLocalHistoricalTouristUse[boolean]`: Strictly local, historical or tourist use
- `maximumDesignSpeed[number]`: Maximum design speed.
- `maximumLocomotivesCoupled[integer]`: Maximum number of trainsets or locomotives coupled together in multiple operation.
- `minimumHorizontalRadius[number]`: Radius of the smallest horizontal curve of the track in metres. (RINF/ERATV register parameter index: 1.1.1.1.3.7, 1.2.2.0.3.2)
- `onboardRecordingDevice[uri]`: Onboard equipment - recording device Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Onboard equipment - recording device' SKOS concept scheme (http://data.europa.eu/949/concepts/onboard-recording-devices/OnboardRecording), 4 concepts, enumerated below from era-skos.
- `otherCCSRadioSystemOnboard[uri]`: Other CCS radio systems onboard Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `otherCCSSystemOnboard[uri]`: Other CCS systems onboard Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `quieterRoutesExemptedCountry[uri]`: Country where a vehicle may operate without noise restrictions. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `quieterRoutesNoiseCategory[uri]`: The quieter routes apply only to wagons in the scope of the Wagon TSI (refer to Article 5a of the Noise TSI). Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `regarding[uri]`: belonging to, and when being respected, then also fulfilling Target type (Requirement) is not published as its own SDM model yet.
- `temperatureRange[uri]`: Temperature range for unrestricted access to the line. (RINF/ERATV register parameter index: 1.1.1.1.2.6) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Temperature ranges' SKOS concept scheme (http://data.europa.eu/949/concepts/temperature-ranges/TemperatureRanges), 4 concepts, enumerated below from era-skos.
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
VehicleTypeAuthorisationRestriction:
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
      - VehicleTypeAuthorisationRestriction
      description: NGSI-LD Entity type. It must be equal to 'VehicleTypeAuthorisationRestriction'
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
    isConditionBasedRestriction:
      type: boolean
      description: The values to be mentioned are the ones defined in the issued vehicle type authorisation and/or vehicle authorisation for placing on the market.
      x-ngsi:
        type: Property
    isTimeBasedRestriction:
      type: boolean
      description: Some issued authorisation can include time-limited conditions for use. Time limitation is not a data provided by the applicant but a consequence of an authorisation decision (see Art 46(6) or regulation 2018/545)
      x-ngsi:
        type: Property
    legacyRadioSystem:
      type: string
      format: uri
      description: 'Indication of radio legacy systems installed. (RINF/ERATV register parameter index: 1.1.1.3.6.1, 1.2.1.1.5.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Legacy Radio Systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/legacy-radio-systems/LegacyRadioSystems), 133 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/101
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/102
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/103
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/104
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/105
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/106
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/107
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/108
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/109
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/110
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/111
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/112
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/113
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/114
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/115
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/116
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/117
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/118
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/119
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/120
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/121
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/122
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/123
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/124
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/125
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/26
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/27
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/28
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/29
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/30
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/31
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/32
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/33
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/34
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/35
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/36
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/37
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/38
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/39
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/40
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/41
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/42
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/43
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/44
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/45
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/46
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/47
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/48
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/49
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/50
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/51
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/52
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/53
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/54
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/55
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/56
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/57
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/58
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/59
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/60
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/61
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/62
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/63
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/64
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/65
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/66
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/67
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/68
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/69
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/70
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/71
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/72
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/73
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/74
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/75
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/76
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/77
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/78
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/79
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/80
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/81
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/82
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/83
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/84
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/85
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/86
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/87
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/88
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/89
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/90
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/91
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/92
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/93
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/94
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/95
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/96
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/97
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/98
      - http://data.europa.eu/949/concepts/eratv/legacy-radio-systems/99
      - http://data.europa.eu/949/concepts/legacy-radio-systems/01
      - http://data.europa.eu/949/concepts/legacy-radio-systems/02
      - http://data.europa.eu/949/concepts/legacy-radio-systems/03
      - http://data.europa.eu/949/concepts/legacy-radio-systems/04
      - http://data.europa.eu/949/concepts/legacy-radio-systems/05
      - http://data.europa.eu/949/concepts/legacy-radio-systems/06
      - http://data.europa.eu/949/concepts/legacy-radio-systems/07
      - http://data.europa.eu/949/concepts/legacy-radio-systems/08
      - http://data.europa.eu/949/concepts/legacy-radio-systems/09
      - http://data.europa.eu/949/concepts/legacy-radio-systems/10
      - http://data.europa.eu/949/concepts/legacy-radio-systems/100
      - http://data.europa.eu/949/concepts/legacy-radio-systems/11
      - http://data.europa.eu/949/concepts/legacy-radio-systems/12
      - http://data.europa.eu/949/concepts/legacy-radio-systems/13
      - http://data.europa.eu/949/concepts/legacy-radio-systems/14
      - http://data.europa.eu/949/concepts/legacy-radio-systems/15
      - http://data.europa.eu/949/concepts/legacy-radio-systems/16
      - http://data.europa.eu/949/concepts/legacy-radio-systems/17
      - http://data.europa.eu/949/concepts/legacy-radio-systems/18
      - http://data.europa.eu/949/concepts/legacy-radio-systems/19
      - http://data.europa.eu/949/concepts/legacy-radio-systems/20
      - http://data.europa.eu/949/concepts/legacy-radio-systems/21
      - http://data.europa.eu/949/concepts/legacy-radio-systems/22
      - http://data.europa.eu/949/concepts/legacy-radio-systems/23
      - http://data.europa.eu/949/concepts/legacy-radio-systems/24
      - http://data.europa.eu/949/concepts/legacy-radio-systems/25
      - http://data.europa.eu/949/concepts/legacy-radio-systems/26
      - http://data.europa.eu/949/concepts/legacy-radio-systems/27
      - http://data.europa.eu/949/concepts/legacy-radio-systems/28
      - http://data.europa.eu/949/concepts/legacy-radio-systems/29
      - http://data.europa.eu/949/concepts/legacy-radio-systems/30
      - http://data.europa.eu/949/concepts/legacy-radio-systems/31
      - http://data.europa.eu/949/concepts/legacy-radio-systems/32
      - http://data.europa.eu/949/concepts/legacy-radio-systems/33
    nonCodedRestrictions:
      type: string
      description: Groups the non-coded restrictions, as a set of sentences. Can be used for any subClassOf `era:Restriction`.
      x-ngsi:
        type: Property
    protectionLegacySystem:
      type: string
      format: uri
      description: 'Indication of which class B system is installed. (RINF/ERATV register parameter index: 1.1.1.3.5.3, 1.2.1.1.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Train Protection Legacy Systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/train-protection-legacy-systems/TrainProtectionLegacySystems), 136 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/00
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/01
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/02
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/03
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/04
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/05
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/06
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/07
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/08
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/09
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/10
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/11
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/12
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/13
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/14
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/15
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/16
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/17
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/18
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/19
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/20
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/21
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/22
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/23
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/24
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/25
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/26
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/27
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/28
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/29
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/30
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/31
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/32
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/33
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/34
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/35
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/36
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/37
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/38
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/39
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/40
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/41
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/42
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/43
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/44
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/45
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/46
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/47
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/48
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/49
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/50
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/51
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/52
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/53
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/54
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/55
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/56
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/57
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/58
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/59
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/60
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/61
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/2-Systeme-ZBS-mit-Fahrzeuggerat-Zub242t-der-Siemens-AG-und-mechanische-Fahrsperre
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/3SL-2M
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ALSN-KLUB-U
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ALSN-KPD-3PV
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ALSN-and-EPV-KPD-3PA
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATB-ATB-EG-met-Vv-functionaliteit
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATC
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATESS
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATESS-BRS
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATF
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATP-RSDD-SCMT
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ATP00-9G016AF-Baseline-1-2-8
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/AWS
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/BL3-version-2-4-0A
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/CA
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Crocodile-Ebicab
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/DK-STM-ZUB-123
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/EBULA
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/EDA-3100-ELM-2003
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ETCS-L1-LS-KVB
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Ebicab-500
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Ebicab-500-600
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Ebicab-600
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Ebicab-700
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Ebicab-900
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/EuroSIGNUM
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/EuroZUB
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/GNT-Geschwindigkeitsuberwachung-fur-NeiTech-ZugeZub-262
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/GNT-ZUB-262
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/GSMR
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/INDUSI-PZB
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Indusi-PZB-PZB-90-I60R
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Integra-Signum
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Integra-ZUB-262
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/KARM
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/LZB-LZB-L72-and-LZB-L72-CE-I
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/LZB80E
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/MEMOR
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/MIREL-RM2
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/MIREL-VZ1
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Mirel
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/No-Class-B-train-radio-systems-fitted-AWS-trainborne-equipment-is-fitted-TPWS-train-sub-system-is-provided
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/PZB
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/PZB-I60R
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/PZB-LZB80E
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/RS
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Radio-Stop
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/SA
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/SCMT-07-02
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/SIFA
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/SSB--SCMT-SSC-BL3
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/SSC-BL3
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/SSC-SCMT-BL3
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/STM
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/STM-A-KVB
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/STM-ATC-2
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/STM-LZB
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/STM1N-3R2
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/STM2N-ATP-VR-RHK
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Systeme-SACEM-et-KCVB-ligne-A-du-RER
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/TACHYMETRIE
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/TBL1
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/TBL2
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/TPWS
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/Tripcock
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/VAD
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/VEPS
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/VEPS-V-1-5-1-6
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ZSL90
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ZUB-262
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ZUB-262-ct-Bistandard-TRAINGUARD200-Signum
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ZUB-262ct
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/ZUB-262ct-Integra
      - http://data.europa.eu/949/concepts/train-protection-legacy-systems/eratv/nav-informacijas
    trainDetectionSystemType:
      type: string
      format: uri
      description: 'Indication of types of train detection systems installed. (RINF/ERATV register parameter index: 1.1.1.3.7.1.1, 1.2.1.1.3.1.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Train Detection Systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/train-detection/TrainDetectionSystems), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/train-detection/10
      - http://data.europa.eu/949/concepts/train-detection/20
      - http://data.europa.eu/949/concepts/train-detection/30
      - http://data.europa.eu/949/concepts/train-detection/eratv/axle-counters
    wheelSetGauge:
      type: string
      format: uri
      description: 'A single value expressed in millimetres that identifies the track gauge. (RINF/ERATV register parameter index: 1.1.1.1.4.1, 1.2.1.0.4.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Nominal Track Gauges'' SKOS concept scheme (http://data.europa.eu/949/concepts/nominal-track-gauges/NominalTrackGauges), 8 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/nominal-track-gauges/10
      - http://data.europa.eu/949/concepts/nominal-track-gauges/20
      - http://data.europa.eu/949/concepts/nominal-track-gauges/30
      - http://data.europa.eu/949/concepts/nominal-track-gauges/40
      - http://data.europa.eu/949/concepts/nominal-track-gauges/50
      - http://data.europa.eu/949/concepts/nominal-track-gauges/60
      - http://data.europa.eu/949/concepts/nominal-track-gauges/70
      - http://data.europa.eu/949/concepts/nominal-track-gauges/80
    etcsEquipmentOnBoardLevel:
      type: string
      format: uri
      description: 'ETCS equipment on-board and its level. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS Equipment Levels'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/ETCSEquipmentLevels), 17 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_860_EC_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2008_386_EC_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2012_463_EU_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2012_696_EU_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2012_696_EU_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2015_14_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2015_14_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation_EU_2019_776_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation_EU_2019_776_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation_EU_2020_420_Only_German_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation_EU_2020_420_Only_German_Set_3
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation__EU_2020_387_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Regulation_2016_919_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Regulation_2016_919_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Regulation_2016_919_Set_3
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/eratv/Regulation_2020_387_Set_3
    forConfiguration:
      type: string
      format: uri
      description: The configuration for which the ParameterSet or Restriction is valid.
      x-ngsi:
        type: Relationship
    gaugingProfile:
      type: string
      format: uri
      description: 'Gauges as defined in European standard or other local gauges, including lower or upper part. (RINF/ERATV register parameter index: 1.1.1.1.3.1.1, 1.2.1.0.3.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Gauging Profiles'' SKOS concept scheme (http://data.europa.eu/949/concepts/gaugings/GaugingProfiles), 101 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/gaugings/10
      - http://data.europa.eu/949/concepts/gaugings/100
      - http://data.europa.eu/949/concepts/gaugings/110
      - http://data.europa.eu/949/concepts/gaugings/120
      - http://data.europa.eu/949/concepts/gaugings/130
      - http://data.europa.eu/949/concepts/gaugings/140
      - http://data.europa.eu/949/concepts/gaugings/150
      - http://data.europa.eu/949/concepts/gaugings/160
      - http://data.europa.eu/949/concepts/gaugings/170
      - http://data.europa.eu/949/concepts/gaugings/180
      - http://data.europa.eu/949/concepts/gaugings/190
      - http://data.europa.eu/949/concepts/gaugings/20
      - http://data.europa.eu/949/concepts/gaugings/200
      - http://data.europa.eu/949/concepts/gaugings/210
      - http://data.europa.eu/949/concepts/gaugings/220
      - http://data.europa.eu/949/concepts/gaugings/230
      - http://data.europa.eu/949/concepts/gaugings/240
      - http://data.europa.eu/949/concepts/gaugings/250
      - http://data.europa.eu/949/concepts/gaugings/260
      - http://data.europa.eu/949/concepts/gaugings/270
      - http://data.europa.eu/949/concepts/gaugings/280
      - http://data.europa.eu/949/concepts/gaugings/290
      - http://data.europa.eu/949/concepts/gaugings/30
      - http://data.europa.eu/949/concepts/gaugings/300
      - http://data.europa.eu/949/concepts/gaugings/310
      - http://data.europa.eu/949/concepts/gaugings/320
      - http://data.europa.eu/949/concepts/gaugings/330
      - http://data.europa.eu/949/concepts/gaugings/340
      - http://data.europa.eu/949/concepts/gaugings/341
      - http://data.europa.eu/949/concepts/gaugings/342
      - http://data.europa.eu/949/concepts/gaugings/350
      - http://data.europa.eu/949/concepts/gaugings/360
      - http://data.europa.eu/949/concepts/gaugings/370
      - http://data.europa.eu/949/concepts/gaugings/380
      - http://data.europa.eu/949/concepts/gaugings/389
      - http://data.europa.eu/949/concepts/gaugings/390
      - http://data.europa.eu/949/concepts/gaugings/40
      - http://data.europa.eu/949/concepts/gaugings/400
      - http://data.europa.eu/949/concepts/gaugings/410
      - http://data.europa.eu/949/concepts/gaugings/411
      - http://data.europa.eu/949/concepts/gaugings/412
      - http://data.europa.eu/949/concepts/gaugings/413
      - http://data.europa.eu/949/concepts/gaugings/414
      - http://data.europa.eu/949/concepts/gaugings/415
      - http://data.europa.eu/949/concepts/gaugings/416
      - http://data.europa.eu/949/concepts/gaugings/417
      - http://data.europa.eu/949/concepts/gaugings/418
      - http://data.europa.eu/949/concepts/gaugings/419
      - http://data.europa.eu/949/concepts/gaugings/420
      - http://data.europa.eu/949/concepts/gaugings/421
      - http://data.europa.eu/949/concepts/gaugings/422
      - http://data.europa.eu/949/concepts/gaugings/423
      - http://data.europa.eu/949/concepts/gaugings/424
      - http://data.europa.eu/949/concepts/gaugings/425
      - http://data.europa.eu/949/concepts/gaugings/426
      - http://data.europa.eu/949/concepts/gaugings/427
      - http://data.europa.eu/949/concepts/gaugings/428
      - http://data.europa.eu/949/concepts/gaugings/429
      - http://data.europa.eu/949/concepts/gaugings/430
      - http://data.europa.eu/949/concepts/gaugings/431
      - http://data.europa.eu/949/concepts/gaugings/432
      - http://data.europa.eu/949/concepts/gaugings/433
      - http://data.europa.eu/949/concepts/gaugings/434
      - http://data.europa.eu/949/concepts/gaugings/435
      - http://data.europa.eu/949/concepts/gaugings/436
      - http://data.europa.eu/949/concepts/gaugings/437
      - http://data.europa.eu/949/concepts/gaugings/438
      - http://data.europa.eu/949/concepts/gaugings/50
      - http://data.europa.eu/949/concepts/gaugings/510
      - http://data.europa.eu/949/concepts/gaugings/520
      - http://data.europa.eu/949/concepts/gaugings/530
      - http://data.europa.eu/949/concepts/gaugings/540
      - http://data.europa.eu/949/concepts/gaugings/541
      - http://data.europa.eu/949/concepts/gaugings/60
      - http://data.europa.eu/949/concepts/gaugings/70
      - http://data.europa.eu/949/concepts/gaugings/80
      - http://data.europa.eu/949/concepts/gaugings/90
      - http://data.europa.eu/949/concepts/gaugings/eratv/csn-28-0312
      - http://data.europa.eu/949/concepts/gaugings/eratv/de3-lower-parts-gi2
      - http://data.europa.eu/949/concepts/gaugings/eratv/dk1
      - http://data.europa.eu/949/concepts/gaugings/eratv/g1-gi1
      - http://data.europa.eu/949/concepts/gaugings/eratv/g1-gi2
      - http://data.europa.eu/949/concepts/gaugings/eratv/g1-gl1
      - http://data.europa.eu/949/concepts/gaugings/eratv/g1-up-and-gi2-down
      - http://data.europa.eu/949/concepts/gaugings/eratv/g1-with-gic2-upper-parts
      - http://data.europa.eu/949/concepts/gaugings/eratv/g2-gl1-with-timber-casette-20-feet
      - http://data.europa.eu/949/concepts/gaugings/eratv/galibo-renfe-01-10-86
      - http://data.europa.eu/949/concepts/gaugings/eratv/gb-gi2
      - http://data.europa.eu/949/concepts/gaugings/eratv/gb-m6
      - http://data.europa.eu/949/concepts/gaugings/eratv/gc-gl1
      - http://data.europa.eu/949/concepts/gaugings/eratv/gl1
      - http://data.europa.eu/949/concepts/gaugings/eratv/n01
      - http://data.europa.eu/949/concepts/gaugings/eratv/nl-dutch-network
      - http://data.europa.eu/949/concepts/gaugings/eratv/nntr-bek-1465-bilag-3
      - http://data.europa.eu/949/concepts/gaugings/eratv/ocf-02
      - http://data.europa.eu/949/concepts/gaugings/eratv/per-altesse-greater-3250-mm-previsto-505-1
      - http://data.europa.eu/949/concepts/gaugings/eratv/per-altesse-less-3250-mm-rispetta-uic-505-1
      - http://data.europa.eu/949/concepts/gaugings/eratv/uic-505-1
      - http://data.europa.eu/949/concepts/gaugings/eratv/uic-505-1-excluding-doorsteps
      - http://data.europa.eu/949/concepts/gaugings/eratv/w6a-uk-network
      - http://data.europa.eu/949/concepts/gaugings/eratv/w6a-upper-lower-sectors-uk-network
    hasStrictLocalHistoricalTouristUse:
      type: boolean
      description: Strictly local, historical or tourist use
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
    minimumHorizontalRadius:
      type: number
      description: 'Radius of the smallest horizontal curve of the track in metres. (RINF/ERATV register parameter index: 1.1.1.1.3.7, 1.2.2.0.3.2)'
      x-ngsi:
        type: Property
    onboardRecordingDevice:
      type: string
      format: uri
      description: 'Onboard equipment - recording device Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Onboard equipment - recording device'' SKOS concept scheme (http://data.europa.eu/949/concepts/onboard-recording-devices/OnboardRecording), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/onboard-recording-devices/01
      - http://data.europa.eu/949/concepts/onboard-recording-devices/02
      - http://data.europa.eu/949/concepts/onboard-recording-devices/03
      - http://data.europa.eu/949/concepts/onboard-recording-devices/04
    otherCCSRadioSystemOnboard:
      type: string
      format: uri
      description: 'Other CCS radio systems onboard Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    otherCCSSystemOnboard:
      type: string
      format: uri
      description: 'Other CCS systems onboard Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    quieterRoutesExemptedCountry:
      type: string
      format: uri
      description: 'Country where a vehicle may operate without noise restrictions. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    quieterRoutesNoiseCategory:
      type: string
      format: uri
      description: 'The quieter routes apply only to wagons in the scope of the Wagon TSI (refer to Article 5a of the Noise TSI). Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    regarding:
      type: string
      format: uri
      description: belonging to, and when being respected, then also fulfilling Target type (Requirement) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    temperatureRange:
      type: string
      format: uri
      description: 'Temperature range for unrestricted access to the line. (RINF/ERATV register parameter index: 1.1.1.1.2.6) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Temperature ranges'' SKOS concept scheme (http://data.europa.eu/949/concepts/temperature-ranges/TemperatureRanges), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/temperature-ranges/10
      - http://data.europa.eu/949/concepts/temperature-ranges/20
      - http://data.europa.eu/949/concepts/temperature-ranges/30
      - http://data.europa.eu/949/concepts/temperature-ranges/40
  type: object
  description: |-
    Vehicle Type Authorisation Restriction (era:VehicleTypeAuthorisationRestriction's own definition, verbatim, in the source ontology): Restrictions, like coded and non-coded conditions for use, to be taken into account in the context of a Vehicle (Type) Authorisation.

    The restrictions are recorded by the Authorising Entities, possibly deduced during underlying verification and certification processes by competent bodies, and if possible are documented with a link
    to the legal reference and sections therein.

    In most cases, the Restriction will be dependent of a VehicleTypeConfiguration. Inherits attributes from era:Restriction (inlined here rather than via schema $ref, per this repo's convention).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,ERATV,Railway,VehicleType
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeAuthorisationRestriction/schema.json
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

#### VehicleTypeAuthorisationRestriction NGSI-v2 key-values Example

Here is an example of a VehicleTypeAuthorisationRestriction in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisationRestriction:vtar1",
  "type": "VehicleTypeAuthorisationRestriction",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "isConditionBasedRestriction": true,
  "isTimeBasedRestriction": true,
  "legacyRadioSystem": "http://data.europa.eu/949/concepts/legacy-radio-systems/01",
  "nonCodedRestrictions": "None beyond those listed in the authorisation decision.",
  "protectionLegacySystem": "http://data.europa.eu/949/concepts/train-protection-legacy-systems/00",
  "trainDetectionSystemType": "http://data.europa.eu/949/concepts/train-detection/10",
  "wheelSetGauge": "http://data.europa.eu/949/concepts/nominal-track-gauges/30",
  "etcsEquipmentOnBoardLevel": "http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1",
  "forConfiguration": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1",
  "gaugingProfile": "http://data.europa.eu/949/concepts/gaugings/10",
  "hasStrictLocalHistoricalTouristUse": true,
  "maximumDesignSpeed": 160.0,
  "maximumLocomotivesCoupled": 2,
  "minimumHorizontalRadius": 150.0,
  "onboardRecordingDevice": "http://data.europa.eu/949/concepts/onboard-recording-devices/01",
  "otherCCSRadioSystemOnboard": "http://data.europa.eu/949/concepts/other-c-c-s-radio-system-onboard/1",
  "otherCCSSystemOnboard": "http://data.europa.eu/949/concepts/other-c-c-s-system-onboard/1",
  "quieterRoutesExemptedCountry": "http://data.europa.eu/949/concepts/quieter-routes-exempted-country/1",
  "quieterRoutesNoiseCategory": "http://data.europa.eu/949/concepts/quieter-routes-noise-category/1",
  "regarding": "urn:ngsi-ld:Requirement:ref1",
  "temperatureRange": "http://data.europa.eu/949/concepts/temperature-ranges/10"
}
```

</details>

#### VehicleTypeAuthorisationRestriction NGSI-v2 normalized Example

Here is an example of a VehicleTypeAuthorisationRestriction in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisationRestriction:vtar1",
  "type": "VehicleTypeAuthorisationRestriction",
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
  "isConditionBasedRestriction": {
    "type": "Boolean",
    "value": true
  },
  "isTimeBasedRestriction": {
    "type": "Boolean",
    "value": true
  },
  "legacyRadioSystem": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/legacy-radio-systems/01"
  },
  "nonCodedRestrictions": {
    "type": "Text",
    "value": "None beyond those listed in the authorisation decision."
  },
  "protectionLegacySystem": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/train-protection-legacy-systems/00"
  },
  "trainDetectionSystemType": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/train-detection/10"
  },
  "wheelSetGauge": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/nominal-track-gauges/30"
  },
  "etcsEquipmentOnBoardLevel": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1"
  },
  "forConfiguration": {
    "type": "URL",
    "value": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1"
  },
  "gaugingProfile": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/gaugings/10"
  },
  "hasStrictLocalHistoricalTouristUse": {
    "type": "Boolean",
    "value": true
  },
  "maximumDesignSpeed": {
    "type": "Number",
    "value": 160.0
  },
  "maximumLocomotivesCoupled": {
    "type": "Number",
    "value": 2
  },
  "minimumHorizontalRadius": {
    "type": "Number",
    "value": 150.0
  },
  "onboardRecordingDevice": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/onboard-recording-devices/01"
  },
  "otherCCSRadioSystemOnboard": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/other-c-c-s-radio-system-onboard/1"
  },
  "otherCCSSystemOnboard": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/other-c-c-s-system-onboard/1"
  },
  "quieterRoutesExemptedCountry": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/quieter-routes-exempted-country/1"
  },
  "quieterRoutesNoiseCategory": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/quieter-routes-noise-category/1"
  },
  "regarding": {
    "type": "URL",
    "value": "urn:ngsi-ld:Requirement:ref1"
  },
  "temperatureRange": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/temperature-ranges/10"
  }
}
```

</details>

#### VehicleTypeAuthorisationRestriction NGSI-LD key-values Example

Here is an example of a VehicleTypeAuthorisationRestriction in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisationRestriction:vtar1",
  "type": "VehicleTypeAuthorisationRestriction",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "isConditionBasedRestriction": true,
  "isTimeBasedRestriction": true,
  "legacyRadioSystem": "http://data.europa.eu/949/concepts/legacy-radio-systems/01",
  "nonCodedRestrictions": "None beyond those listed in the authorisation decision.",
  "protectionLegacySystem": "http://data.europa.eu/949/concepts/train-protection-legacy-systems/00",
  "trainDetectionSystemType": "http://data.europa.eu/949/concepts/train-detection/10",
  "wheelSetGauge": "http://data.europa.eu/949/concepts/nominal-track-gauges/30",
  "etcsEquipmentOnBoardLevel": "http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1",
  "forConfiguration": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1",
  "gaugingProfile": "http://data.europa.eu/949/concepts/gaugings/10",
  "hasStrictLocalHistoricalTouristUse": true,
  "maximumDesignSpeed": 160.0,
  "maximumLocomotivesCoupled": 2,
  "minimumHorizontalRadius": 150.0,
  "onboardRecordingDevice": "http://data.europa.eu/949/concepts/onboard-recording-devices/01",
  "otherCCSRadioSystemOnboard": "http://data.europa.eu/949/concepts/other-c-c-s-radio-system-onboard/1",
  "otherCCSSystemOnboard": "http://data.europa.eu/949/concepts/other-c-c-s-system-onboard/1",
  "quieterRoutesExemptedCountry": "http://data.europa.eu/949/concepts/quieter-routes-exempted-country/1",
  "quieterRoutesNoiseCategory": "http://data.europa.eu/949/concepts/quieter-routes-noise-category/1",
  "regarding": "urn:ngsi-ld:Requirement:ref1",
  "temperatureRange": "http://data.europa.eu/949/concepts/temperature-ranges/10",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeAuthorisationRestriction/context.jsonld"
  ]
}
```

</details>

#### VehicleTypeAuthorisationRestriction NGSI-LD normalized Example

Here is an example of a VehicleTypeAuthorisationRestriction in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisationRestriction:vtar1",
  "type": "VehicleTypeAuthorisationRestriction",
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
  "isConditionBasedRestriction": {
    "type": "Property",
    "value": true
  },
  "isTimeBasedRestriction": {
    "type": "Property",
    "value": true
  },
  "legacyRadioSystem": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/legacy-radio-systems/01"
  },
  "nonCodedRestrictions": {
    "type": "Property",
    "value": "None beyond those listed in the authorisation decision."
  },
  "protectionLegacySystem": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/train-protection-legacy-systems/00"
  },
  "trainDetectionSystemType": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/train-detection/10"
  },
  "wheelSetGauge": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/nominal-track-gauges/30"
  },
  "etcsEquipmentOnBoardLevel": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1"
  },
  "forConfiguration": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1"
  },
  "gaugingProfile": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/gaugings/10"
  },
  "hasStrictLocalHistoricalTouristUse": {
    "type": "Property",
    "value": true
  },
  "maximumDesignSpeed": {
    "type": "Property",
    "value": 160.0
  },
  "maximumLocomotivesCoupled": {
    "type": "Property",
    "value": 2
  },
  "minimumHorizontalRadius": {
    "type": "Property",
    "value": 150.0
  },
  "onboardRecordingDevice": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/onboard-recording-devices/01"
  },
  "otherCCSRadioSystemOnboard": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/other-c-c-s-radio-system-onboard/1"
  },
  "otherCCSSystemOnboard": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/other-c-c-s-system-onboard/1"
  },
  "quieterRoutesExemptedCountry": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/quieter-routes-exempted-country/1"
  },
  "quieterRoutesNoiseCategory": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/quieter-routes-noise-category/1"
  },
  "regarding": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Requirement:ref1"
  },
  "temperatureRange": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/temperature-ranges/10"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeAuthorisationRestriction/context.jsonld"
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

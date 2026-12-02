<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ETCS
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **ETCS (era:ETCS's own definition, verbatim, in the source ontology): TSI compliant train protection system ERTMS / ETCS application level and baseline related to the track side equipment.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ETCS'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `dNvovtrp[number]`: Maximum distance for overriding the train trip in metres, according to the specification referenced in Appendix A-1, index [C]. (RINF register parameter index: 1.1.1.3.2.16.5, 1.2.1.1.1.16.5)
- `dNvpotrp[number]`: Maximum distance for reversing in Post Trip mode in metres, according to the specification referenced in Appendix A-1, index [C]. (RINF register parameter index: 1.1.1.3.2.16.7, 1.2.1.1.1.16.7)
- `dNvroll[number]`: Parameter used by the ETCS on-board to supervise the distance allowed to be travelled under the roll-away protection and the reverse movement protection, in metres According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.1, 1.2.1.1.1.16.1)
- `etcsBaseline[uri]`: ETCS baseline installed lineside. (RINF register parameter index: 1.1.1.3.2.2, 1.2.1.1.1.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS Baselines' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-baselines/ETCSBaselines), 7 concepts, enumerated below from era-skos.
- `etcsImplementsLevelCrossingProcedure[boolean]`: If the trackside does not implement any solution to cover non-protected LXs (which are normally protected by means of a technical system), then drivers will be required to comply with instructions received from other sources (RINF register parameter index: 1.1.1.3.2.13, 1.2.1.1.1.13)
- `etcsInfill[uri]`: Information about installed trackside equipment capable to transmit infill information by loop or Global System for Mobile communications for Railways (GSM-R) for level 1 installations. (RINF register parameter index: 1.1.1.3.2.4, 1.2.1.1.1.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS Infills' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-infills/ETCSInfills), 4 concepts, enumerated below from era-skos.
- `etcsInfillLineAccess[boolean]`: Indication whether infill is required to access the line for safety reasons. (RINF register parameter index: 1.1.1.3.2.3, 1.2.1.1.1.3)
- `etcsLevelType[uri]`: ETCS application level related to the track side equipment. (RINF register parameter index: 1.1.1.3.2.1, 1.2.1.1.1.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS Levels' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-levels/ETCSLevels), 5 concepts, enumerated below from era-skos.
- `etcsMVersion[uri]`: ETCS M_version according to the specification referenced in Appendix A-1, index [C], SRS 7.5.1.79. (RINF register parameter index: 1.1.1.3.2.10, 1.2.1.1.1.10) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS M Versions' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-m-versions/ETCSMVersions), 8 concepts, enumerated below from era-skos.
- `etcsSystemCompatibility[uri]`: ETCS requirements used for demonstrating technical compatibility. (RINF register parameter index: 1.1.1.3.2.9, 1.2.1.1.1.9) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS System Compatibilities' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-system-compatibilities/ETCSSystemCompatibilities), 146 concepts, enumerated below from era-skos.
- `etcsTransmitsTrackConditions[boolean]`: If the trackside does not provide Track Conditions, the driver will need to be informed about such conditions via alternative methods. According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.12, 1.2.1.1.1.12)
- `etcsTransmittedTrackConditions[uri]`: Transmittable track conditions by the CCSSubsystem, according to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.12.1, 1.2.1.1.1.12.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Track Conditions transmitted to the Onboard (Subset-026, version 4.0 - 5.8.12)' SKOS concept scheme (http://data.europa.eu/949/concepts/transmitted-tcs/TransmittedTrackConditions), 14 concepts, enumerated below from era-skos.
- `hasETCSRestrictionsConditions[boolean]`: Indication whether restrictions or conditions due to partial compliance with the TSI CCS exist. (RINF register parameter index: 1.1.1.3.2.6, 1.2.1.1.1.6)
- `hasEtcsNationalPacket44[boolean]`: Indication whether data for national packet 44 applications is transmitted between track and train. (RINF register parameter index: 1.1.1.3.2.5, 1.2.1.1.1.5)
- `mNvcontact[uri]`: On-Board system reaction when T_NVCONTACT expires According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.9, 1.2.1.1.1.16.9) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS Reactions after expired T_NVCONTACT' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-reactions-contact/ETCSReactionsNVContact), 4 concepts, enumerated below from era-skos.
- `mNvderun[boolean]`: Entry of Driver ID permitted while running According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.10, 1.2.1.1.1.16.10)
- `nationalValuesBrakeModel[string]`: Set of parameters for adapting the braking curves calculated by the ETCS on-board system to match accuracy, performance and safety margins imposed by the infrastructure manager. It copies the content of Packet 3 or of Packet 203 as defined in the specification referenced in Appendix A-1, index [C]. (RINF register parameter index: 1.1.1.3.2.16.13, 1.2.1.1.1.16.13)
- `qNvdriverAdhes[uri]`: Qualifier determining whether the driver is allowed to modify the adhesion factor used by the ETCS on-board to calculate the braking curves. According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.11, 1.2.1.1.1.16.11) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Driver allowed to change adhesion factor Qualifiers' SKOS concept scheme (http://data.europa.eu/949/concepts/adhf-qualifier/AdhesionFactorChange), 2 concepts, enumerated below from era-skos.
- `qNvemrrls[uri]`: Qualifier defining whether the application of the emergency brake for reasons other than a trip can be revoked as soon as the conditions for it have disappeared or after the train has come to a complete standstill. According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.2, 1.2.1.1.1.16.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Emergency Brake Release Command Qualifiers' SKOS concept scheme (http://data.europa.eu/949/concepts/ebr-qualifier/EBReleaseQualifier), 2 concepts, enumerated below from era-skos.
- `qNvsbtsmperm[boolean]`: Permission to use service brake in target speed monitoring (RINF register parameter index: 1.1.1.3.2.16.12, 1.2.1.1.1.16.12)
- `reasonsEtcsRadioBlockCenterReject[uri]`: List of cases subject to system design choices made by the infrastructure manager according to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.15, 1.2.1.1.1.15) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS Reasons RBC can reject a train' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-rbc-reject-reasons/ETCSRBCRejectionReasons), 4 concepts, enumerated below from era-skos.
- `tNvcontact[integer]`: Maximum time without a safe message from Radio Block Center before train reacts in seconds. According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.8, 1.2.1.1.1.16.8)
- `tNvovtrp[integer]`: Maximum time for overriding the train trip in seconds. According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.6, 1.2.1.1.1.16.6)
- `trainIntegrityOnBoardRequired[boolean]`: Indication whether train confirmation from on-board is required to access the line for safety reasons. (RINF register parameter index: 1.1.1.3.2.8, 1.2.1.1.1.8)
- `vNvallowovtrp[integer]`: Speed limit allowing the driver to select the override function in km/h According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.3, 1.2.1.1.1.16.3)
- `vNvsupovtrp[integer]`: Override speed limit to be supervised when the override function is active in km/h. According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.4, 1.2.1.1.1.16.4)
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
ETCS:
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
      - ETCS
      description: NGSI-LD Entity type. It must be equal to 'ETCS'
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
    dNvovtrp:
      type: number
      description: 'Maximum distance for overriding the train trip in metres, according to the specification referenced in Appendix A-1, index [C]. (RINF register parameter index: 1.1.1.3.2.16.5, 1.2.1.1.1.16.5)'
      x-ngsi:
        type: Property
      minimum: 0.0
      maximum: 327670.0
    dNvpotrp:
      type: number
      description: 'Maximum distance for reversing in Post Trip mode in metres, according to the specification referenced in Appendix A-1, index [C]. (RINF register parameter index: 1.1.1.3.2.16.7, 1.2.1.1.1.16.7)'
      x-ngsi:
        type: Property
      minimum: 0.0
      maximum: 327670.0
    dNvroll:
      type: number
      description: |-
        Parameter used by the ETCS on-board to supervise the distance allowed to be travelled under the roll-away protection and the reverse movement protection, in metres
        According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.1, 1.2.1.1.1.16.1)
      x-ngsi:
        type: Property
      minimum: 0.0
      maximum: 327670.0
    etcsBaseline:
      type: string
      format: uri
      description: 'ETCS baseline installed lineside. (RINF register parameter index: 1.1.1.3.2.2, 1.2.1.1.1.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS Baselines'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-baselines/ETCSBaselines), 7 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-baselines/00
      - http://data.europa.eu/949/concepts/etcs-baselines/10
      - http://data.europa.eu/949/concepts/etcs-baselines/20
      - http://data.europa.eu/949/concepts/etcs-baselines/30
      - http://data.europa.eu/949/concepts/etcs-baselines/40
      - http://data.europa.eu/949/concepts/etcs-baselines/50
      - http://data.europa.eu/949/concepts/etcs-baselines/60
    etcsImplementsLevelCrossingProcedure:
      type: boolean
      description: 'If the trackside does not implement any solution to cover non-protected LXs (which are normally protected by means of a technical system), then drivers will be required to comply with instructions received from other sources (RINF register parameter index: 1.1.1.3.2.13, 1.2.1.1.1.13)'
      x-ngsi:
        type: Property
    etcsInfill:
      type: string
      format: uri
      description: 'Information about installed trackside equipment capable to transmit infill information by loop or Global System for Mobile communications for Railways (GSM-R) for level 1 installations. (RINF register parameter index: 1.1.1.3.2.4, 1.2.1.1.1.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS Infills'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-infills/ETCSInfills), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-infills/10
      - http://data.europa.eu/949/concepts/etcs-infills/20
      - http://data.europa.eu/949/concepts/etcs-infills/30
      - http://data.europa.eu/949/concepts/etcs-infills/40
    etcsInfillLineAccess:
      type: boolean
      description: 'Indication whether infill is required to access the line for safety reasons. (RINF register parameter index: 1.1.1.3.2.3, 1.2.1.1.1.3)'
      x-ngsi:
        type: Property
    etcsLevelType:
      type: string
      format: uri
      description: 'ETCS application level related to the track side equipment. (RINF register parameter index: 1.1.1.3.2.1, 1.2.1.1.1.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS Levels'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-levels/ETCSLevels), 5 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-levels/20
      - http://data.europa.eu/949/concepts/etcs-levels/30
      - http://data.europa.eu/949/concepts/etcs-levels/50
      - http://data.europa.eu/949/concepts/etcs-levels/60
      - http://data.europa.eu/949/concepts/etcs-levels/70
    etcsMVersion:
      type: string
      format: uri
      description: 'ETCS M_version according to the specification referenced in Appendix A-1, index [C], SRS 7.5.1.79. (RINF register parameter index: 1.1.1.3.2.10, 1.2.1.1.1.10) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS M Versions'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-m-versions/ETCSMVersions), 8 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-m-versions/00
      - http://data.europa.eu/949/concepts/etcs-m-versions/10
      - http://data.europa.eu/949/concepts/etcs-m-versions/11
      - http://data.europa.eu/949/concepts/etcs-m-versions/20
      - http://data.europa.eu/949/concepts/etcs-m-versions/21
      - http://data.europa.eu/949/concepts/etcs-m-versions/22
      - http://data.europa.eu/949/concepts/etcs-m-versions/23
      - http://data.europa.eu/949/concepts/etcs-m-versions/30
    etcsSystemCompatibility:
      type: string
      format: uri
      description: 'ETCS requirements used for demonstrating technical compatibility. (RINF register parameter index: 1.1.1.3.2.9, 1.2.1.1.1.9) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS System Compatibilities'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-system-compatibilities/ETCSSystemCompatibilities), 146 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/10
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/101
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/102
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/103
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/105
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/106
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/107
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/108
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/109
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/110
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/111
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/112
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/113
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/114
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/115
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/116
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/117
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/118
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/119
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/120
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/121
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/122
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/123
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/124
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/125
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/126
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/127
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/128
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/20
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/201
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/202
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/203
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/204
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/205
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/206
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/207
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/208
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/209
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/210
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/211
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/212
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/213
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/214
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/215
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/216
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/217
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/218
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/219
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/220
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/221
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/222
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/223
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/224
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/225
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/226
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/227
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/228
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/229
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/230
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/231
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/237
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/239
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/240
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/241
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/242
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/243
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/245
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/246
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/247
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/248
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/249
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/250
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/251
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/252
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/253
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/254
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/255
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/256
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/257
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/258
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/259
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/260
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/261
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/263
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/266
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/267
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/268
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/269
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/270
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/271
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/272
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/273
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/280
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/281
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/282
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/283
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/284
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/285
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/286
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/287
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/288
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/289
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/290
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/291
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/292
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/293
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/294
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/295
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/296
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/297
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/298
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/299
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/30
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/300
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/301
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/50
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/60
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/70
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/71
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/72
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/73
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/74
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/75
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/76
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/77
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/78
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/79
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/80
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/81
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/82
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/83
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/84
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/85
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/86
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/87
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/88
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/89
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/90
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/91
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/92
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/93
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/94
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/95
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/96
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/eratv/ESC-NP-CCS7-4a
      - http://data.europa.eu/949/concepts/etcs-system-compatibilities/eratv/Not-applicable
    etcsTransmitsTrackConditions:
      type: boolean
      description: |-
        If the trackside does not provide Track Conditions, the driver will need to be informed about such conditions via alternative methods.
        According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.12, 1.2.1.1.1.12)
      x-ngsi:
        type: Property
    etcsTransmittedTrackConditions:
      type: string
      format: uri
      description: 'Transmittable track conditions by the CCSSubsystem, according to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.12.1, 1.2.1.1.1.12.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Track Conditions transmitted to the Onboard (Subset-026, version 4.0 - 5.8.12)'' SKOS concept scheme (http://data.europa.eu/949/concepts/transmitted-tcs/TransmittedTrackConditions), 14 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/transmitted-tcs/5-8-12-a
      - http://data.europa.eu/949/concepts/transmitted-tcs/5-8-12-b
      - http://data.europa.eu/949/concepts/transmitted-tcs/5-8-12-c
      - http://data.europa.eu/949/concepts/transmitted-tcs/5-8-12-d
      - http://data.europa.eu/949/concepts/transmitted-tcs/5-8-12-e
      - http://data.europa.eu/949/concepts/transmitted-tcs/5-8-12-f
      - http://data.europa.eu/949/concepts/transmitted-tcs/5-8-12-g
      - http://data.europa.eu/949/concepts/transmitted-tcs/5-8-12-h
      - http://data.europa.eu/949/concepts/transmitted-tcs/5-8-12-i
      - http://data.europa.eu/949/concepts/transmitted-tcs/bigMetalMasses
      - http://data.europa.eu/949/concepts/transmitted-tcs/switchOffEddyCurrentBrakeForEmergencyBrake
      - http://data.europa.eu/949/concepts/transmitted-tcs/switchOffEddyCurrentBrakeForServiceBrake
      - http://data.europa.eu/949/concepts/transmitted-tcs/switchOffMagneticShoeBrake
      - http://data.europa.eu/949/concepts/transmitted-tcs/switchOffRegenerativeBrake
    hasETCSRestrictionsConditions:
      type: boolean
      description: 'Indication whether restrictions or conditions due to partial compliance with the TSI CCS exist. (RINF register parameter index: 1.1.1.3.2.6, 1.2.1.1.1.6)'
      x-ngsi:
        type: Property
    hasEtcsNationalPacket44:
      type: boolean
      description: 'Indication whether data for national packet 44 applications is transmitted between track and train. (RINF register parameter index: 1.1.1.3.2.5, 1.2.1.1.1.5)'
      x-ngsi:
        type: Property
    mNvcontact:
      type: string
      format: uri
      description: |-
        On-Board system reaction when T_NVCONTACT expires
        According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.9, 1.2.1.1.1.16.9) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS Reactions after expired T_NVCONTACT' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-reactions-contact/ETCSReactionsNVContact), 4 concepts, enumerated below from era-skos.
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-reactions-contact/00
      - http://data.europa.eu/949/concepts/etcs-reactions-contact/01
      - http://data.europa.eu/949/concepts/etcs-reactions-contact/10
      - http://data.europa.eu/949/concepts/etcs-reactions-contact/11
    mNvderun:
      type: boolean
      description: 'Entry of Driver ID permitted while running According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.10, 1.2.1.1.1.16.10)'
      x-ngsi:
        type: Property
    nationalValuesBrakeModel:
      type: string
      description: |-
        Set of parameters for adapting the braking curves calculated by the ETCS on-board system to match accuracy, performance and safety margins imposed by the infrastructure manager.
        It copies the content of Packet 3 or of Packet 203 as defined in the specification referenced in Appendix A-1, index [C]. (RINF register parameter index: 1.1.1.3.2.16.13, 1.2.1.1.1.16.13)
      x-ngsi:
        type: Property
    qNvdriverAdhes:
      type: string
      format: uri
      description: |-
        Qualifier determining whether the driver is allowed to modify the adhesion factor used by the ETCS on-board to calculate the braking curves.
        According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.11, 1.2.1.1.1.16.11) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Driver allowed to change adhesion factor Qualifiers' SKOS concept scheme (http://data.europa.eu/949/concepts/adhf-qualifier/AdhesionFactorChange), 2 concepts, enumerated below from era-skos.
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/adhf-qualifier/0
      - http://data.europa.eu/949/concepts/adhf-qualifier/1
    qNvemrrls:
      type: string
      format: uri
      description: |-
        Qualifier defining whether the application of the emergency brake for reasons other than a trip can be revoked as soon as the conditions for it have disappeared or after the train has come to a complete standstill.
        According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.2, 1.2.1.1.1.16.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Emergency Brake Release Command Qualifiers' SKOS concept scheme (http://data.europa.eu/949/concepts/ebr-qualifier/EBReleaseQualifier), 2 concepts, enumerated below from era-skos.
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/ebr-qualifier/0
      - http://data.europa.eu/949/concepts/ebr-qualifier/1
    qNvsbtsmperm:
      type: boolean
      description: 'Permission to use service brake in target speed monitoring (RINF register parameter index: 1.1.1.3.2.16.12, 1.2.1.1.1.16.12)'
      x-ngsi:
        type: Property
    reasonsEtcsRadioBlockCenterReject:
      type: string
      format: uri
      description: 'List of cases subject to system design choices made by the infrastructure manager according to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.15, 1.2.1.1.1.15) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS Reasons RBC can reject a train'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-rbc-reject-reasons/ETCSRBCRejectionReasons), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-rbc-reject-reasons/00
      - http://data.europa.eu/949/concepts/etcs-rbc-reject-reasons/01
      - http://data.europa.eu/949/concepts/etcs-rbc-reject-reasons/02
      - http://data.europa.eu/949/concepts/etcs-rbc-reject-reasons/03
    tNvcontact:
      type: integer
      description: |-
        Maximum time without a safe message from Radio Block Center before train reacts in seconds.
        According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.8, 1.2.1.1.1.16.8)
      x-ngsi:
        type: Property
      minimum: 0
      maximum: 255
    tNvovtrp:
      type: integer
      description: |-
        Maximum time for overriding the train trip in seconds.
        According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.6, 1.2.1.1.1.16.6)
      x-ngsi:
        type: Property
      minimum: 0
      maximum: 255
    trainIntegrityOnBoardRequired:
      type: boolean
      description: 'Indication whether train confirmation from on-board is required to access the line for safety reasons. (RINF register parameter index: 1.1.1.3.2.8, 1.2.1.1.1.8)'
      x-ngsi:
        type: Property
    vNvallowovtrp:
      type: integer
      description: |-
        Speed limit allowing the driver to select the  override  function in km/h
        According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.3, 1.2.1.1.1.16.3)
      x-ngsi:
        type: Property
      minimum: 0
      maximum: 600
    vNvsupovtrp:
      type: integer
      description: |-
        Override speed limit to be supervised when the override function is active in km/h.
        According to the specification referenced in Appendix A-1, index [C] (RINF register parameter index: 1.1.1.3.2.16.4, 1.2.1.1.1.16.4)
      x-ngsi:
        type: Property
      minimum: 0
      maximum: 600
  type: object
  description: 'ETCS (era:ETCS''s own definition, verbatim, in the source ontology): TSI compliant train protection system ERTMS / ETCS application level and baseline related to the track side equipment.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/ETCS/schema.json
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

#### ETCS NGSI-v2 key-values Example

Here is an example of a ETCS in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ETCS:t1-etcs",
  "type": "ETCS",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "dNvovtrp": 10.0,
  "dNvpotrp": 10.0,
  "dNvroll": 10.0,
  "etcsBaseline": "http://data.europa.eu/949/concepts/etcs-baselines/00",
  "etcsImplementsLevelCrossingProcedure": true,
  "etcsInfill": "http://data.europa.eu/949/concepts/etcs-infills/10",
  "etcsInfillLineAccess": true,
  "etcsLevelType": "http://data.europa.eu/949/concepts/etcs-levels/30",
  "etcsMVersion": "http://data.europa.eu/949/concepts/etcs-m-versions/00",
  "etcsSystemCompatibility": "http://data.europa.eu/949/concepts/etcs-system-compatibilities/10",
  "etcsTransmitsTrackConditions": true,
  "etcsTransmittedTrackConditions": "http://data.europa.eu/949/concepts/transmitted-tcs/5-8-12-a",
  "hasETCSRestrictionsConditions": true,
  "hasEtcsNationalPacket44": true,
  "mNvcontact": "http://data.europa.eu/949/concepts/etcs-reactions-contact/00",
  "mNvderun": true,
  "nationalValuesBrakeModel": "National Values Brake Model",
  "qNvdriverAdhes": "http://data.europa.eu/949/concepts/adhf-qualifier/0",
  "qNvemrrls": "http://data.europa.eu/949/concepts/ebr-qualifier/0",
  "qNvsbtsmperm": true,
  "reasonsEtcsRadioBlockCenterReject": "http://data.europa.eu/949/concepts/etcs-rbc-reject-reasons/00",
  "tNvcontact": 10,
  "tNvovtrp": 10,
  "trainIntegrityOnBoardRequired": true,
  "vNvallowovtrp": 10,
  "vNvsupovtrp": 10
}
```

</details>

#### ETCS NGSI-v2 normalized Example

Here is an example of a ETCS in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ETCS:t1-etcs",
  "type": "ETCS",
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
  "dNvovtrp": {
    "type": "Number",
    "value": 10.0
  },
  "dNvpotrp": {
    "type": "Number",
    "value": 10.0
  },
  "dNvroll": {
    "type": "Number",
    "value": 10.0
  },
  "etcsBaseline": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-baselines/00"
  },
  "etcsImplementsLevelCrossingProcedure": {
    "type": "Boolean",
    "value": true
  },
  "etcsInfill": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-infills/10"
  },
  "etcsInfillLineAccess": {
    "type": "Boolean",
    "value": true
  },
  "etcsLevelType": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-levels/30"
  },
  "etcsMVersion": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-m-versions/00"
  },
  "etcsSystemCompatibility": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-system-compatibilities/10"
  },
  "etcsTransmitsTrackConditions": {
    "type": "Boolean",
    "value": true
  },
  "etcsTransmittedTrackConditions": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/transmitted-tcs/5-8-12-a"
  },
  "hasETCSRestrictionsConditions": {
    "type": "Boolean",
    "value": true
  },
  "hasEtcsNationalPacket44": {
    "type": "Boolean",
    "value": true
  },
  "mNvcontact": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-reactions-contact/00"
  },
  "mNvderun": {
    "type": "Boolean",
    "value": true
  },
  "nationalValuesBrakeModel": {
    "type": "Text",
    "value": "National Values Brake Model"
  },
  "qNvdriverAdhes": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/adhf-qualifier/0"
  },
  "qNvemrrls": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/ebr-qualifier/0"
  },
  "qNvsbtsmperm": {
    "type": "Boolean",
    "value": true
  },
  "reasonsEtcsRadioBlockCenterReject": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-rbc-reject-reasons/00"
  },
  "tNvcontact": {
    "type": "Number",
    "value": 10
  },
  "tNvovtrp": {
    "type": "Number",
    "value": 10
  },
  "trainIntegrityOnBoardRequired": {
    "type": "Boolean",
    "value": true
  },
  "vNvallowovtrp": {
    "type": "Number",
    "value": 10
  },
  "vNvsupovtrp": {
    "type": "Number",
    "value": 10
  }
}
```

</details>

#### ETCS NGSI-LD key-values Example

Here is an example of a ETCS in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ETCS:t1-etcs",
  "type": "ETCS",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "dNvovtrp": 10.0,
  "dNvpotrp": 10.0,
  "dNvroll": 10.0,
  "etcsBaseline": "http://data.europa.eu/949/concepts/etcs-baselines/00",
  "etcsImplementsLevelCrossingProcedure": true,
  "etcsInfill": "http://data.europa.eu/949/concepts/etcs-infills/10",
  "etcsInfillLineAccess": true,
  "etcsLevelType": "http://data.europa.eu/949/concepts/etcs-levels/30",
  "etcsMVersion": "http://data.europa.eu/949/concepts/etcs-m-versions/00",
  "etcsSystemCompatibility": "http://data.europa.eu/949/concepts/etcs-system-compatibilities/10",
  "etcsTransmitsTrackConditions": true,
  "etcsTransmittedTrackConditions": "http://data.europa.eu/949/concepts/transmitted-tcs/5-8-12-a",
  "hasETCSRestrictionsConditions": true,
  "hasEtcsNationalPacket44": true,
  "mNvcontact": "http://data.europa.eu/949/concepts/etcs-reactions-contact/00",
  "mNvderun": true,
  "nationalValuesBrakeModel": "National Values Brake Model",
  "qNvdriverAdhes": "http://data.europa.eu/949/concepts/adhf-qualifier/0",
  "qNvemrrls": "http://data.europa.eu/949/concepts/ebr-qualifier/0",
  "qNvsbtsmperm": true,
  "reasonsEtcsRadioBlockCenterReject": "http://data.europa.eu/949/concepts/etcs-rbc-reject-reasons/00",
  "tNvcontact": 10,
  "tNvovtrp": 10,
  "trainIntegrityOnBoardRequired": true,
  "vNvallowovtrp": 10,
  "vNvsupovtrp": 10,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/ETCS/context.jsonld"
  ]
}
```

</details>

#### ETCS NGSI-LD normalized Example

Here is an example of a ETCS in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ETCS:t1-etcs",
  "type": "ETCS",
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
  "dNvovtrp": {
    "type": "Property",
    "value": 10.0
  },
  "dNvpotrp": {
    "type": "Property",
    "value": 10.0
  },
  "dNvroll": {
    "type": "Property",
    "value": 10.0
  },
  "etcsBaseline": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-baselines/00"
  },
  "etcsImplementsLevelCrossingProcedure": {
    "type": "Property",
    "value": true
  },
  "etcsInfill": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-infills/10"
  },
  "etcsInfillLineAccess": {
    "type": "Property",
    "value": true
  },
  "etcsLevelType": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-levels/30"
  },
  "etcsMVersion": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-m-versions/00"
  },
  "etcsSystemCompatibility": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-system-compatibilities/10"
  },
  "etcsTransmitsTrackConditions": {
    "type": "Property",
    "value": true
  },
  "etcsTransmittedTrackConditions": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/transmitted-tcs/5-8-12-a"
  },
  "hasETCSRestrictionsConditions": {
    "type": "Property",
    "value": true
  },
  "hasEtcsNationalPacket44": {
    "type": "Property",
    "value": true
  },
  "mNvcontact": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-reactions-contact/00"
  },
  "mNvderun": {
    "type": "Property",
    "value": true
  },
  "nationalValuesBrakeModel": {
    "type": "Property",
    "value": "National Values Brake Model"
  },
  "qNvdriverAdhes": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/adhf-qualifier/0"
  },
  "qNvemrrls": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/ebr-qualifier/0"
  },
  "qNvsbtsmperm": {
    "type": "Property",
    "value": true
  },
  "reasonsEtcsRadioBlockCenterReject": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-rbc-reject-reasons/00"
  },
  "tNvcontact": {
    "type": "Property",
    "value": 10
  },
  "tNvovtrp": {
    "type": "Property",
    "value": 10
  },
  "trainIntegrityOnBoardRequired": {
    "type": "Property",
    "value": true
  },
  "vNvallowovtrp": {
    "type": "Property",
    "value": 10
  },
  "vNvsupovtrp": {
    "type": "Property",
    "value": 10
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/ETCS/context.jsonld"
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

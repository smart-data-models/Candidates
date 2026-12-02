<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PlatformEdge
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Platform edge (era:PlatformEdge's own definition, verbatim, in the source ontology): Platform for the purpose of RINF is understood as a platform edge. A platform concerns only the part of the structure neighbouring to the track (interfaced with trains). Inherits attributes from era:InfrastructureElement/era:Feature (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PlatformEdge'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `areaBoardingAid[integer]`: Information of the train access level for which the boarding aid can be used. (RINF register parameter index: 1.2.1.0.6.7)
- `assistanceStartingTrain[boolean]`: Indication of existence of equipment or staff supporting the train crew in starting the train. (RINF register parameter index: 1.2.1.0.6.6)
- `conditionsChargingElectricEnergyStorage[uri]`: Conditions set by IMs according to a standardised document (RINF register parameter index: 1.2.1.0.7.2)
- `hasPlatformCurvature[boolean]`: Indication of the existence of the curvature of the platform. (RINF register parameter index: 1.2.1.0.6.8)
- `lengthOfPlatform[number]`: The maximum continuous length (expressed in metres) of that part of platform in front of which a train is intended to remain stationary in normal operating conditions for passengers to board and alight from the train, making appropriate allowance for stopping tolerances. (RINF register parameter index: 1.2.1.0.6.4)
- `permissionChargingElectricEnergyTractionStandstill[boolean]`: Point at which IM authorises charging of electric energy storage for traction purposes at standstill. (RINF register parameter index: 1.2.1.0.7.1)
- `platformHeight[uri]`: Distance between the upper surface of platform and running surface of the neighbouring track. It is the nominal value expressed in millimetres. (RINF register parameter index: 1.2.1.0.6.5) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Platform Heights' SKOS concept scheme (http://data.europa.eu/949/concepts/platform-heights/PlatformHeights), 67 concepts, enumerated below from era-skos.
- `platformId[string]`: Unique platform identification or unique platform number within an Operational Point. (RINF register parameter index: 1.2.1.0.6.2)
- `tenClassification[uri]`: Indication of the part of the trans-European network the infrastructure element belongs to. (RINF register parameter index: 1.1.1.1.2.1, 1.2.1.0.2.1, 1.2.1.0.6.3, 1.2.2.0.0.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'TEN Classifications' SKOS concept scheme (http://data.europa.eu/949/concepts/ten-classifications/TENClassifications), 6 concepts, enumerated below from era-skos.
- `belongsTo[uri]`: Indicates that an infrastructure element belongs to a certain subset that contains common characteristics. Target type (CommonCharacteristicsSubset) is not published as its own SDM model in this RINF pass.
- `canonicalURI[string]`: The canonical URI is defined for each instance of an Infrastructure element, e.g. section of line, operational point, track, tunnel, siding. Objects of the infrastructure generated through RML mappings include (when provided) their validity start and end dates. With its identifier, plus all identifiers of its parent elements, and its validity dates, a hash URI is generated. The canonical URI is the element's URI with its identifiers and without the validity dates. All of the hash URIs of an element point to its canonical URI. Additionally, SoLs point to the canonical URIs of their start OP and end OP.
- `exemptSpecialVehiclesFromATO[boolean]`: Indicates whether special vehicles are exempted from the need to install ATO (Automatic Train Operation) for this infrastructure element.
- `exemptSpecialVehiclesFromETCS[boolean]`: Indicates whether special vehicles are exempted from the need to install ETCS (European Train Control System) for this infrastructure element.
- `exemptSpecialVehiclesFromRMR[boolean]`: Indicates whether special vehicles are exempted from the need to install RMR (Railway Mobile Radio) for this infrastructure element.
- `hasPart[array]`: Indicates that an infrastructure element is composed of one or more other (distinct) infrastructure elements. This property is used to represent part-whole relationships between infrastructure elements. An element cannot be a part of itself.
- `hashSource[string]`: This property indicates for each infrastructure element, the source, i.e. the identifier or key that was input to the hash function in order to generate the hash value that is part of the hash URI.
- `inCountry[uri]`: Indicates the country in which an entity resides. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `infrastructureManager[uri]`: Relates a subset with common characteristics with its IM, represented by an instance of organisation role that points to the infrastructure manager concept in the taxonomy.
- `isPartOf[array]`: Indicates that an infrastructure element is a part of another (distinct) infrastructure element. An element cannot be part of itself. This property is the inverse of era:hasPart and represents the partial or whole-part relationship between infrastructure elements.
- `netReference[uri]`: The reference that a physical infrastructure element has it on the topology. It may be used to define the positioning or a representation as a point, line or area
- `operatingLanguage[uri]`: The language or languages used in daily operation by infrastructure manager and published in its Network Statement, for the communication of operational or safety related messages between the staff of the infrastructure manager and the railway undertaking. (RINF register parameter index: 1.1.0.0.1.2, 1.2.0.0.0.8) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Language' SKOS concept scheme (http://publications.europa.eu/resource/authority/language), 26 concepts, enumerated below from era-skos.
- `parameterApplicability[uri]`: Relates an infrastructure element or a common characteristics subset with the applicability of a certain parameter. Target type (ParameterApplicability) is not published as its own SDM model in this RINF pass.
- `primaryLocation[uri]`: Primary location code developed for information exchange in accordance with the TSIs relating to the telematics applications subsystem. (RINF register parameter index: 1.2.0.0.0.3)
- `validity[uri]`: Relates a feature with a temporal feature to indicate a validity period. Target type (TemporalFeature) is not published as its own SDM model in this RINF pass.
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
PlatformEdge:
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
      - PlatformEdge
      description: NGSI-LD Entity type. It must be equal to 'PlatformEdge'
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
    areaBoardingAid:
      type: integer
      description: 'Information of the train access level for which the boarding aid can be used. (RINF register parameter index: 1.2.1.0.6.7)'
      x-ngsi:
        type: Property
    assistanceStartingTrain:
      type: boolean
      description: 'Indication of existence of equipment or staff supporting the train crew in starting the train. (RINF register parameter index: 1.2.1.0.6.6)'
      x-ngsi:
        type: Property
    conditionsChargingElectricEnergyStorage:
      type: string
      format: uri
      description: 'Conditions set by IMs according to a standardised document (RINF register parameter index: 1.2.1.0.7.2)'
      x-ngsi:
        type: Property
    hasPlatformCurvature:
      type: boolean
      description: 'Indication of the existence of the curvature of the platform. (RINF register parameter index: 1.2.1.0.6.8)'
      x-ngsi:
        type: Property
    lengthOfPlatform:
      type: number
      description: 'The maximum continuous length (expressed in metres) of that part of platform in front of which a train is intended to remain stationary in normal operating conditions for passengers to board and alight from the train, making appropriate allowance for stopping tolerances. (RINF register parameter index: 1.2.1.0.6.4)'
      x-ngsi:
        type: Property
    permissionChargingElectricEnergyTractionStandstill:
      type: boolean
      description: 'Point at which IM authorises charging of electric energy storage for traction purposes at standstill. (RINF register parameter index: 1.2.1.0.7.1)'
      x-ngsi:
        type: Property
    platformHeight:
      type: string
      format: uri
      description: 'Distance between the upper surface of platform and running surface of the neighbouring track. It is the nominal value expressed in millimetres. (RINF register parameter index: 1.2.1.0.6.5) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Platform Heights'' SKOS concept scheme (http://data.europa.eu/949/concepts/platform-heights/PlatformHeights), 67 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/platform-heights/10
      - http://data.europa.eu/949/concepts/platform-heights/100
      - http://data.europa.eu/949/concepts/platform-heights/110
      - http://data.europa.eu/949/concepts/platform-heights/120
      - http://data.europa.eu/949/concepts/platform-heights/130
      - http://data.europa.eu/949/concepts/platform-heights/140
      - http://data.europa.eu/949/concepts/platform-heights/150
      - http://data.europa.eu/949/concepts/platform-heights/160
      - http://data.europa.eu/949/concepts/platform-heights/20
      - http://data.europa.eu/949/concepts/platform-heights/220
      - http://data.europa.eu/949/concepts/platform-heights/30
      - http://data.europa.eu/949/concepts/platform-heights/300
      - http://data.europa.eu/949/concepts/platform-heights/350
      - http://data.europa.eu/949/concepts/platform-heights/380
      - http://data.europa.eu/949/concepts/platform-heights/40
      - http://data.europa.eu/949/concepts/platform-heights/50
      - http://data.europa.eu/949/concepts/platform-heights/60
      - http://data.europa.eu/949/concepts/platform-heights/70
      - http://data.europa.eu/949/concepts/platform-heights/80
      - http://data.europa.eu/949/concepts/platform-heights/90
      - http://data.europa.eu/949/concepts/platform-heights/eratv/0
      - http://data.europa.eu/949/concepts/platform-heights/eratv/1-47m
      - http://data.europa.eu/949/concepts/platform-heights/eratv/1030
      - http://data.europa.eu/949/concepts/platform-heights/eratv/1070_1150
      - http://data.europa.eu/949/concepts/platform-heights/eratv/1080
      - http://data.europa.eu/949/concepts/platform-heights/eratv/1190_mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/1_060
      - http://data.europa.eu/949/concepts/platform-heights/eratv/200-550
      - http://data.europa.eu/949/concepts/platform-heights/eratv/250-350
      - http://data.europa.eu/949/concepts/platform-heights/eratv/250-550_mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/250_300
      - http://data.europa.eu/949/concepts/platform-heights/eratv/265
      - http://data.europa.eu/949/concepts/platform-heights/eratv/270
      - http://data.europa.eu/949/concepts/platform-heights/eratv/290
      - http://data.europa.eu/949/concepts/platform-heights/eratv/300-1000
      - http://data.europa.eu/949/concepts/platform-heights/eratv/300-900mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/300_to_1000_mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/320
      - http://data.europa.eu/949/concepts/platform-heights/eratv/350_550
      - http://data.europa.eu/949/concepts/platform-heights/eratv/350_mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/350_mm_to_760_mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/360
      - http://data.europa.eu/949/concepts/platform-heights/eratv/380_550
      - http://data.europa.eu/949/concepts/platform-heights/eratv/385
      - http://data.europa.eu/949/concepts/platform-heights/eratv/385-750
      - http://data.europa.eu/949/concepts/platform-heights/eratv/385-760
      - http://data.europa.eu/949/concepts/platform-heights/eratv/500
      - http://data.europa.eu/949/concepts/platform-heights/eratv/530
      - http://data.europa.eu/949/concepts/platform-heights/eratv/540_760
      - http://data.europa.eu/949/concepts/platform-heights/eratv/550_1150
      - http://data.europa.eu/949/concepts/platform-heights/eratv/550_760
      - http://data.europa.eu/949/concepts/platform-heights/eratv/585
      - http://data.europa.eu/949/concepts/platform-heights/eratv/600
      - http://data.europa.eu/949/concepts/platform-heights/eratv/650
      - http://data.europa.eu/949/concepts/platform-heights/eratv/700
      - http://data.europa.eu/949/concepts/platform-heights/eratv/70_550
      - http://data.europa.eu/949/concepts/platform-heights/eratv/750
      - http://data.europa.eu/949/concepts/platform-heights/eratv/760_840
      - http://data.europa.eu/949/concepts/platform-heights/eratv/790
      - http://data.europa.eu/949/concepts/platform-heights/eratv/800
      - http://data.europa.eu/949/concepts/platform-heights/eratv/830
      - http://data.europa.eu/949/concepts/platform-heights/eratv/860
      - http://data.europa.eu/949/concepts/platform-heights/eratv/915_1100
      - http://data.europa.eu/949/concepts/platform-heights/eratv/915_to_1100mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/Over_than_900mm_until_1150mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/from_300_to_1000_mm
      - http://data.europa.eu/949/concepts/platform-heights/eratv/from_300_to_900_mm
    platformId:
      type: string
      description: 'Unique platform identification or unique platform number within an Operational Point. (RINF register parameter index: 1.2.1.0.6.2)'
      x-ngsi:
        type: Property
    tenClassification:
      type: string
      format: uri
      description: 'Indication of the part of the trans-European network the infrastructure element belongs to. (RINF register parameter index: 1.1.1.1.2.1, 1.2.1.0.2.1, 1.2.1.0.6.3, 1.2.2.0.0.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''TEN Classifications'' SKOS concept scheme (http://data.europa.eu/949/concepts/ten-classifications/TENClassifications), 6 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/ten-classifications/10
      - http://data.europa.eu/949/concepts/ten-classifications/20
      - http://data.europa.eu/949/concepts/ten-classifications/30
      - http://data.europa.eu/949/concepts/ten-classifications/40
      - http://data.europa.eu/949/concepts/ten-classifications/50
      - http://data.europa.eu/949/concepts/ten-classifications/60
    belongsTo:
      type: string
      format: uri
      description: Indicates that an infrastructure element belongs to a certain subset that contains common characteristics. Target type (CommonCharacteristicsSubset) is not published as its own SDM model in this RINF pass.
      x-ngsi:
        type: Relationship
    canonicalURI:
      type: string
      description: |-
        The canonical URI is defined for each instance of an Infrastructure element, e.g. section of line, operational point, track, tunnel, siding.
        Objects of the infrastructure generated through RML mappings include (when provided) their validity start and end dates. With its identifier, plus all identifiers of its parent elements, and its validity dates, a hash URI is generated.
        The canonical URI is the element's URI with its identifiers and without the validity dates. All of the hash URIs of an element point to its canonical URI.
        Additionally, SoLs point to the canonical URIs of their start OP and end OP.
      x-ngsi:
        type: Property
    exemptSpecialVehiclesFromATO:
      type: boolean
      description: Indicates whether special vehicles are exempted from the need to install ATO (Automatic Train Operation) for this infrastructure element.
      x-ngsi:
        type: Property
    exemptSpecialVehiclesFromETCS:
      type: boolean
      description: Indicates whether special vehicles are exempted from the need to install ETCS (European Train Control System) for this infrastructure element.
      x-ngsi:
        type: Property
    exemptSpecialVehiclesFromRMR:
      type: boolean
      description: Indicates whether special vehicles are exempted from the need to install RMR (Railway Mobile Radio) for this infrastructure element.
      x-ngsi:
        type: Property
    hasPart:
      type: array
      items:
        type: string
        format: uri
        description: |-
          Indicates that an infrastructure element is composed of one or more other (distinct) infrastructure elements.
          This property is used to represent part-whole relationships between infrastructure elements.
          An element cannot be a part of itself.
        x-ngsi:
          type: Relationship
      description: |-
        Indicates that an infrastructure element is composed of one or more other (distinct) infrastructure elements.
        This property is used to represent part-whole relationships between infrastructure elements.
        An element cannot be a part of itself.
      x-ngsi:
        type: Relationship
    hashSource:
      type: string
      description: This property indicates for each infrastructure element, the source, i.e. the identifier  or key that was input to the hash function in order to generate the hash value that is part of the hash URI.
      x-ngsi:
        type: Property
    inCountry:
      type: string
      format: uri
      description: 'Indicates the country in which an entity resides. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    infrastructureManager:
      type: string
      format: uri
      description: Relates a subset with common characteristics with its IM, represented by an instance of organisation role that points to the infrastructure manager concept in the taxonomy.
      x-ngsi:
        type: Relationship
    isPartOf:
      type: array
      items:
        type: string
        format: uri
        description: |-
          Indicates that an infrastructure element is a part of another (distinct) infrastructure element.
          An element cannot be part of itself.
          This property is the inverse of era:hasPart and represents the partial or whole-part relationship between infrastructure elements.
        x-ngsi:
          type: Relationship
      description: |-
        Indicates that an infrastructure element is a part of another (distinct) infrastructure element.
        An element cannot be part of itself.
        This property is the inverse of era:hasPart and represents the partial or whole-part relationship between infrastructure elements.
      x-ngsi:
        type: Relationship
    netReference:
      type: string
      format: uri
      description: The reference that a physical infrastructure element has it on the topology. It may be used to define the positioning or a representation as a point, line or area
      x-ngsi:
        type: Relationship
    operatingLanguage:
      type: string
      format: uri
      description: 'The language or languages used in daily operation by infrastructure manager and published in its Network Statement, for the communication of operational or safety related messages between the staff of the infrastructure manager and the railway undertaking. (RINF register parameter index: 1.1.0.0.1.2, 1.2.0.0.0.8) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Language'' SKOS concept scheme (http://publications.europa.eu/resource/authority/language), 26 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://publications.europa.eu/resource/authority/language/BUL
      - http://publications.europa.eu/resource/authority/language/CES
      - http://publications.europa.eu/resource/authority/language/DAN
      - http://publications.europa.eu/resource/authority/language/DEU
      - http://publications.europa.eu/resource/authority/language/ELL
      - http://publications.europa.eu/resource/authority/language/ENG
      - http://publications.europa.eu/resource/authority/language/EST
      - http://publications.europa.eu/resource/authority/language/FIN
      - http://publications.europa.eu/resource/authority/language/FRA
      - http://publications.europa.eu/resource/authority/language/GLE
      - http://publications.europa.eu/resource/authority/language/HRV
      - http://publications.europa.eu/resource/authority/language/HUN
      - http://publications.europa.eu/resource/authority/language/ITA
      - http://publications.europa.eu/resource/authority/language/LAV
      - http://publications.europa.eu/resource/authority/language/LIT
      - http://publications.europa.eu/resource/authority/language/MLT
      - http://publications.europa.eu/resource/authority/language/NLD
      - http://publications.europa.eu/resource/authority/language/NOR
      - http://publications.europa.eu/resource/authority/language/POL
      - http://publications.europa.eu/resource/authority/language/POR
      - http://publications.europa.eu/resource/authority/language/RON
      - http://publications.europa.eu/resource/authority/language/RUS
      - http://publications.europa.eu/resource/authority/language/SLK
      - http://publications.europa.eu/resource/authority/language/SLV
      - http://publications.europa.eu/resource/authority/language/SPA
      - http://publications.europa.eu/resource/authority/language/SWE
    parameterApplicability:
      type: string
      format: uri
      description: Relates an infrastructure element or a common characteristics subset with the applicability of a certain parameter. Target type (ParameterApplicability) is not published as its own SDM model in this RINF pass.
      x-ngsi:
        type: Relationship
    primaryLocation:
      type: string
      format: uri
      description: 'Primary location code developed for information exchange in accordance with the TSIs relating to the telematics applications subsystem. (RINF register parameter index: 1.2.0.0.0.3)'
      x-ngsi:
        type: Relationship
    validity:
      type: string
      format: uri
      description: Relates a feature with a temporal feature to indicate a validity period. Target type (TemporalFeature) is not published as its own SDM model in this RINF pass.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Platform edge (era:PlatformEdge''s own definition, verbatim, in the source ontology): Platform for the purpose of RINF is understood as a platform edge. A platform concerns only the part of the structure neighbouring to the track (interfaced with trains). Inherits attributes from era:InfrastructureElement/era:Feature (inlined here rather than via schema $ref, per this repo''s convention).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/PlatformEdge/schema.json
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

#### PlatformEdge NGSI-v2 key-values Example

Here is an example of a PlatformEdge in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PlatformEdge:fictburg-p1",
  "type": "PlatformEdge",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "areaBoardingAid": 45,
  "assistanceStartingTrain": true,
  "conditionsChargingElectricEnergyStorage": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
  "hasPlatformCurvature": true,
  "lengthOfPlatform": 400.0,
  "permissionChargingElectricEnergyTractionStandstill": true,
  "platformHeight": "http://data.europa.eu/949/concepts/platform-heights/40",
  "platformId": "1",
  "tenClassification": "http://data.europa.eu/949/concepts/ten-classifications/10",
  "belongsTo": "urn:ngsi-ld:CommonCharacteristicsSubset:ccs1",
  "canonicalURI": "http://data.europa.eu/949/OperationalPoint/FR0000FICT",
  "exemptSpecialVehiclesFromATO": true,
  "exemptSpecialVehiclesFromETCS": true,
  "exemptSpecialVehiclesFromRMR": true,
  "hasPart": [
    "urn:ngsi-ld:InfrastructureElement:t1"
  ],
  "hashSource": "FR0000FICT",
  "inCountry": "http://data.europa.eu/949/concepts/in-country/FR",
  "infrastructureManager": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "isPartOf": [
    "urn:ngsi-ld:InfrastructureElement:t1"
  ],
  "netReference": "urn:ngsi-ld:NetBasicReference:npr1",
  "operatingLanguage": "http://publications.europa.eu/resource/authority/language/BUL",
  "parameterApplicability": "urn:ngsi-ld:ParameterApplicability:pa1",
  "primaryLocation": "urn:ngsi-ld:PrimaryLocation:fictburg-pl",
  "validity": "urn:ngsi-ld:TemporalFeature:tf1"
}
```

</details>

#### PlatformEdge NGSI-v2 normalized Example

Here is an example of a PlatformEdge in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PlatformEdge:fictburg-p1",
  "type": "PlatformEdge",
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
  "areaBoardingAid": {
    "type": "Number",
    "value": 45
  },
  "assistanceStartingTrain": {
    "type": "Boolean",
    "value": true
  },
  "conditionsChargingElectricEnergyStorage": {
    "type": "URL",
    "value": "https://rinf.data.era.europa.eu/documents/doc1.pdf"
  },
  "hasPlatformCurvature": {
    "type": "Boolean",
    "value": true
  },
  "lengthOfPlatform": {
    "type": "Number",
    "value": 400.0
  },
  "permissionChargingElectricEnergyTractionStandstill": {
    "type": "Boolean",
    "value": true
  },
  "platformHeight": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/platform-heights/40"
  },
  "platformId": {
    "type": "Text",
    "value": "1"
  },
  "tenClassification": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/ten-classifications/10"
  },
  "belongsTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:CommonCharacteristicsSubset:ccs1"
  },
  "canonicalURI": {
    "type": "URL",
    "value": "http://data.europa.eu/949/OperationalPoint/FR0000FICT"
  },
  "exemptSpecialVehiclesFromATO": {
    "type": "Boolean",
    "value": true
  },
  "exemptSpecialVehiclesFromETCS": {
    "type": "Boolean",
    "value": true
  },
  "exemptSpecialVehiclesFromRMR": {
    "type": "Boolean",
    "value": true
  },
  "hasPart": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:InfrastructureElement:t1"
    ]
  },
  "hashSource": {
    "type": "Text",
    "value": "FR0000FICT"
  },
  "inCountry": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/in-country/FR"
  },
  "infrastructureManager": {
    "type": "URL",
    "value": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "isPartOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:InfrastructureElement:t1"
    ]
  },
  "netReference": {
    "type": "URL",
    "value": "urn:ngsi-ld:NetBasicReference:npr1"
  },
  "operatingLanguage": {
    "type": "URL",
    "value": "http://publications.europa.eu/resource/authority/language/BUL"
  },
  "parameterApplicability": {
    "type": "URL",
    "value": "urn:ngsi-ld:ParameterApplicability:pa1"
  },
  "primaryLocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:PrimaryLocation:fictburg-pl"
  },
  "validity": {
    "type": "URL",
    "value": "urn:ngsi-ld:TemporalFeature:tf1"
  }
}
```

</details>

#### PlatformEdge NGSI-LD key-values Example

Here is an example of a PlatformEdge in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PlatformEdge:fictburg-p1",
  "type": "PlatformEdge",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "areaBoardingAid": 45,
  "assistanceStartingTrain": true,
  "conditionsChargingElectricEnergyStorage": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
  "hasPlatformCurvature": true,
  "lengthOfPlatform": 400.0,
  "permissionChargingElectricEnergyTractionStandstill": true,
  "platformHeight": "http://data.europa.eu/949/concepts/platform-heights/40",
  "platformId": "1",
  "tenClassification": "http://data.europa.eu/949/concepts/ten-classifications/10",
  "belongsTo": "urn:ngsi-ld:CommonCharacteristicsSubset:ccs1",
  "canonicalURI": "http://data.europa.eu/949/OperationalPoint/FR0000FICT",
  "exemptSpecialVehiclesFromATO": true,
  "exemptSpecialVehiclesFromETCS": true,
  "exemptSpecialVehiclesFromRMR": true,
  "hasPart": [
    "urn:ngsi-ld:InfrastructureElement:t1"
  ],
  "hashSource": "FR0000FICT",
  "inCountry": "http://data.europa.eu/949/concepts/in-country/FR",
  "infrastructureManager": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "isPartOf": [
    "urn:ngsi-ld:InfrastructureElement:t1"
  ],
  "netReference": "urn:ngsi-ld:NetBasicReference:npr1",
  "operatingLanguage": "http://publications.europa.eu/resource/authority/language/BUL",
  "parameterApplicability": "urn:ngsi-ld:ParameterApplicability:pa1",
  "primaryLocation": "urn:ngsi-ld:PrimaryLocation:fictburg-pl",
  "validity": "urn:ngsi-ld:TemporalFeature:tf1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/PlatformEdge/context.jsonld"
  ]
}
```

</details>

#### PlatformEdge NGSI-LD normalized Example

Here is an example of a PlatformEdge in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PlatformEdge:fictburg-p1",
  "type": "PlatformEdge",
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
  "areaBoardingAid": {
    "type": "Property",
    "value": 45
  },
  "assistanceStartingTrain": {
    "type": "Property",
    "value": true
  },
  "conditionsChargingElectricEnergyStorage": {
    "type": "Relationship",
    "object": "https://rinf.data.era.europa.eu/documents/doc1.pdf"
  },
  "hasPlatformCurvature": {
    "type": "Property",
    "value": true
  },
  "lengthOfPlatform": {
    "type": "Property",
    "value": 400.0
  },
  "permissionChargingElectricEnergyTractionStandstill": {
    "type": "Property",
    "value": true
  },
  "platformHeight": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/platform-heights/40"
  },
  "platformId": {
    "type": "Property",
    "value": "1"
  },
  "tenClassification": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/ten-classifications/10"
  },
  "belongsTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CommonCharacteristicsSubset:ccs1"
  },
  "canonicalURI": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/OperationalPoint/FR0000FICT"
  },
  "exemptSpecialVehiclesFromATO": {
    "type": "Property",
    "value": true
  },
  "exemptSpecialVehiclesFromETCS": {
    "type": "Property",
    "value": true
  },
  "exemptSpecialVehiclesFromRMR": {
    "type": "Property",
    "value": true
  },
  "hasPart": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:InfrastructureElement:t1"
    ]
  },
  "hashSource": {
    "type": "Property",
    "value": "FR0000FICT"
  },
  "inCountry": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/in-country/FR"
  },
  "infrastructureManager": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "isPartOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:InfrastructureElement:t1"
    ]
  },
  "netReference": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NetBasicReference:npr1"
  },
  "operatingLanguage": {
    "type": "Relationship",
    "object": "http://publications.europa.eu/resource/authority/language/BUL"
  },
  "parameterApplicability": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ParameterApplicability:pa1"
  },
  "primaryLocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PrimaryLocation:fictburg-pl"
  },
  "validity": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TemporalFeature:tf1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/PlatformEdge/context.jsonld"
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

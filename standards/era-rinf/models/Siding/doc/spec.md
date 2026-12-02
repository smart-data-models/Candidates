<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Siding
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Siding Inherits attributes from era:Track/era:InfrastructureElement/era:Feature (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Siding'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `demonstrationINF[string]`: Unique number for EI declarations following the same format requirements as specified for EC declarations in Annex VII of Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.1.1.2, 1.2.1.0.1.2, 1.2.2.0.1.2)
- `gradient[number]`: Maximum value of the gradient for stabling tracks expressed in millimetres per metre. (RINF register parameter index: 1.2.2.0.3.1)
- `hasElectricShoreSupply[boolean]`: Indication whether exists an installation of electric shore supply (fixed installation for servicing trains). (RINF register parameter index: 1.2.2.0.4.6)
- `hasExternalCleaning[boolean]`: Indication whether exists an installation of external cleaning facility (fixed installation for servicing trains) as defined in TSI INF (RINF register parameter index: 1.2.2.0.4.2)
- `hasRefuelling[boolean]`: Indication whether exists an installation of refuelling (fixed installation for servicing trains) as defined in TSI INF. (RINF register parameter index: 1.2.2.0.4.4)
- `hasSandRestocking[boolean]`: Indication whether an installation of sand restocking exists (fixed installation for servicing trains). (RINF register parameter index: 1.2.2.0.4.5)
- `hasToiletDischarge[boolean]`: Indication whether exists an installation of toilet discharge (fixed installation for servicing trains) as defined in TSI INF (RINF register parameter index: 1.2.2.0.4.1)
- `hasWaterRestocking[boolean]`: Indication whether exists an installation of water restocking (fixed installation for servicing trains) as defined in TSI INF (RINF register parameter index: 1.2.2.0.4.3)
- `lengthOfSiding[number]`: Total length of the siding/stabling track expressed in metres where trains can be parked safely. (RINF register parameter index: 1.2.2.0.2.1)
- `maxCurrentStandstillPantograph[number]`: Indication of the maximum allowable train current at standstill expressed in amperes. (RINF register parameter index: 1.1.1.2.2.3, 1.2.2.0.6.1)
- `minimumHorizontalRadius[number]`: Radius of the smallest horizontal curve of the track in metres. (RINF register parameter index: 1.1.1.1.3.7, 1.2.2.0.3.2)
- `minimumVerticalRadius[object]`: Radius of the smallest vertical curve expressed in metres. (RINF register parameter index: 1.2.2.0.3.3) Embeds era:MinimumVerticalRadius (source 'stub' value class, not separately identified).
  - `minimumVerticalRadiusCrest[integer]`: Part of the minimum radius of vertical curve that indicates the crest
  - `minimumVerticalRadiusHollow[integer]`: Part of the minimum radius of vertical curve that indicates the hollow
- `sidingId[string]`: Unique siding identification or number within an Operational Point. (RINF register parameter index: 1.2.2.0.0.2)
- `tenClassification[uri]`: Indication of the part of the trans-European network the infrastructure element belongs to. (RINF register parameter index: 1.1.1.1.2.1, 1.2.1.0.2.1, 1.2.1.0.6.3, 1.2.2.0.0.3) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'TEN Classifications' SKOS concept scheme (http://data.europa.eu/949/concepts/ten-classifications/TENClassifications), 6 concepts, enumerated below from era-skos.
- `verificationINF[string]`: Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.1.1.1, 1.2.1.0.1.1, 1.2.2.0.1.1)
- `accelerationLevelCrossing[uri]`: Existence of limit for acceleration of train if stopping or recovering speed close to a level crossing expressed in a specific reference acceleration curve. (RINF register parameter index: 1.1.1.1.7.3)
- `connectedTo[uri]`: Represents a bidirectional connection between two Track instances. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1)
- `etcsNationalPacket44Function[uri]`: Indication whether data for national applications is transmitted between track and train. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS national packet 44 application function' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/ETCSNationalPacket44Functions), 33 concepts, enumerated below from era-skos.
- `etcsRestrictionsConditionsDoc[uri]`: Indication of the document where restrictions or conditions due to partial compliance with the TSI CCS are described.
- `switchProtectControlWarning[boolean]`: Indication whether a switch over between different systems whilst running exists. (RINF register parameter index: 1.1.1.3.8.1, 1.2.1.1.7.1)
- `switchRadioSystem[boolean]`: Indication whether a switch over between different radio systems and no communication system whilst running exists. (RINF register parameter index: 1.1.1.3.8.2, 1.2.1.1.7.2)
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
Siding:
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
      - Siding
      description: NGSI-LD Entity type. It must be equal to 'Siding'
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
    demonstrationINF:
      type: string
      description: 'Unique number for EI declarations following the same format requirements as specified for EC declarations in Annex VII of Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.1.1.2, 1.2.1.0.1.2, 1.2.2.0.1.2)'
      x-ngsi:
        type: Property
    gradient:
      type: number
      description: 'Maximum value of the gradient for stabling tracks expressed in millimetres per metre. (RINF register parameter index: 1.2.2.0.3.1)'
      x-ngsi:
        type: Property
    hasElectricShoreSupply:
      type: boolean
      description: 'Indication whether exists an installation of electric shore supply (fixed installation for servicing trains). (RINF register parameter index: 1.2.2.0.4.6)'
      x-ngsi:
        type: Property
    hasExternalCleaning:
      type: boolean
      description: 'Indication whether exists an installation of external cleaning facility (fixed installation for servicing trains) as defined in TSI INF (RINF register parameter index: 1.2.2.0.4.2)'
      x-ngsi:
        type: Property
    hasRefuelling:
      type: boolean
      description: 'Indication whether exists an installation of refuelling (fixed installation for servicing trains) as defined in TSI INF. (RINF register parameter index: 1.2.2.0.4.4)'
      x-ngsi:
        type: Property
    hasSandRestocking:
      type: boolean
      description: 'Indication whether an installation of sand restocking exists (fixed installation for servicing trains). (RINF register parameter index: 1.2.2.0.4.5)'
      x-ngsi:
        type: Property
    hasToiletDischarge:
      type: boolean
      description: 'Indication whether exists an installation of toilet discharge (fixed installation for servicing trains) as defined in TSI INF (RINF register parameter index: 1.2.2.0.4.1)'
      x-ngsi:
        type: Property
    hasWaterRestocking:
      type: boolean
      description: 'Indication whether exists an installation of water restocking (fixed installation for servicing trains) as defined in TSI INF (RINF register parameter index: 1.2.2.0.4.3)'
      x-ngsi:
        type: Property
    lengthOfSiding:
      type: number
      description: 'Total length of the siding/stabling track expressed in metres where trains can be parked safely. (RINF register parameter index: 1.2.2.0.2.1)'
      x-ngsi:
        type: Property
    maxCurrentStandstillPantograph:
      type: number
      description: 'Indication of the maximum allowable train current at standstill expressed in amperes. (RINF register parameter index: 1.1.1.2.2.3, 1.2.2.0.6.1)'
      x-ngsi:
        type: Property
    minimumHorizontalRadius:
      type: number
      description: 'Radius of the smallest horizontal curve of the track in metres. (RINF register parameter index: 1.1.1.1.3.7, 1.2.2.0.3.2)'
      x-ngsi:
        type: Property
    minimumVerticalRadius:
      type: object
      description: 'Radius of the smallest vertical curve expressed in metres. (RINF register parameter index: 1.2.2.0.3.3) Embeds era:MinimumVerticalRadius (source ''stub'' value class, not separately identified).'
      x-ngsi:
        type: Property
      properties:
        minimumVerticalRadiusCrest:
          type: integer
          description: Part of the minimum radius of vertical curve that indicates the crest
          x-ngsi:
            type: Property
        minimumVerticalRadiusHollow:
          type: integer
          description: Part of the minimum radius of vertical curve that indicates the hollow
          x-ngsi:
            type: Property
    sidingId:
      type: string
      description: 'Unique siding identification or number within an Operational Point. (RINF register parameter index: 1.2.2.0.0.2)'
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
    verificationINF:
      type: string
      description: 'Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.1.1.1, 1.2.1.0.1.1, 1.2.2.0.1.1)'
      x-ngsi:
        type: Property
    accelerationLevelCrossing:
      type: string
      format: uri
      description: 'Existence of limit for acceleration of train if stopping or recovering speed close to a level crossing expressed in a specific reference acceleration curve. (RINF register parameter index: 1.1.1.1.7.3)'
      x-ngsi:
        type: Relationship
    connectedTo:
      type: string
      format: uri
      description: 'Represents a bidirectional connection between two Track instances. (RINF register parameter index: 1.1.1.0.1.2, 1.2.4.1)'
      x-ngsi:
        type: Relationship
    etcsNationalPacket44Function:
      type: string
      format: uri
      description: 'Indication whether data for national applications is transmitted between track and train. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS national packet 44 application function'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/ETCSNationalPacket44Functions), 33 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/01
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/02
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/03
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/04
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/05
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/06
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/07
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/08
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/09
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/10
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/100
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/101
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/102
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/103
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/11
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/12
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/13
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/14
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/15
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/150
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/16
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/17
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/18
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/20
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/200
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/21
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/210
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/39
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/44
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/50
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/97
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/98
      - http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/99
    etcsRestrictionsConditionsDoc:
      type: string
      format: uri
      description: Indication of the document where restrictions or conditions due to partial compliance with the TSI CCS are described.
      x-ngsi:
        type: Relationship
    switchProtectControlWarning:
      type: boolean
      description: 'Indication whether a switch over between different systems whilst running exists. (RINF register parameter index: 1.1.1.3.8.1, 1.2.1.1.7.1)'
      x-ngsi:
        type: Property
    switchRadioSystem:
      type: boolean
      description: 'Indication whether a switch over between different radio systems and no communication system whilst running exists. (RINF register parameter index: 1.1.1.3.8.2, 1.2.1.1.7.2)'
      x-ngsi:
        type: Property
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
  description: Siding Inherits attributes from era:Track/era:InfrastructureElement/era:Feature (inlined here rather than via schema $ref, per this repo's convention).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/Siding/schema.json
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

#### Siding NGSI-v2 key-values Example

Here is an example of a Siding in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Siding:siding1",
  "type": "Siding",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "demonstrationINF": "EC-INF-2026-0001",
  "gradient": 12.0,
  "hasElectricShoreSupply": true,
  "hasExternalCleaning": true,
  "hasRefuelling": true,
  "hasSandRestocking": true,
  "hasToiletDischarge": true,
  "hasWaterRestocking": true,
  "lengthOfSiding": 400.0,
  "maxCurrentStandstillPantograph": 200.0,
  "minimumHorizontalRadius": 600.0,
  "minimumVerticalRadius": {
    "minimumVerticalRadiusCrest": 600,
    "minimumVerticalRadiusHollow": 600
  },
  "sidingId": "S1",
  "tenClassification": "http://data.europa.eu/949/concepts/ten-classifications/10",
  "verificationINF": "2019/250-INF-0001",
  "accelerationLevelCrossing": "urn:ngsi-ld:Document:doc1",
  "connectedTo": "urn:ngsi-ld:Track:t1",
  "etcsNationalPacket44Function": "http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/01",
  "etcsRestrictionsConditionsDoc": "urn:ngsi-ld:Document:doc1",
  "switchProtectControlWarning": true,
  "switchRadioSystem": true,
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

#### Siding NGSI-v2 normalized Example

Here is an example of a Siding in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Siding:siding1",
  "type": "Siding",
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
  "demonstrationINF": {
    "type": "Text",
    "value": "EC-INF-2026-0001"
  },
  "gradient": {
    "type": "Number",
    "value": 12.0
  },
  "hasElectricShoreSupply": {
    "type": "Boolean",
    "value": true
  },
  "hasExternalCleaning": {
    "type": "Boolean",
    "value": true
  },
  "hasRefuelling": {
    "type": "Boolean",
    "value": true
  },
  "hasSandRestocking": {
    "type": "Boolean",
    "value": true
  },
  "hasToiletDischarge": {
    "type": "Boolean",
    "value": true
  },
  "hasWaterRestocking": {
    "type": "Boolean",
    "value": true
  },
  "lengthOfSiding": {
    "type": "Number",
    "value": 400.0
  },
  "maxCurrentStandstillPantograph": {
    "type": "Number",
    "value": 200.0
  },
  "minimumHorizontalRadius": {
    "type": "Number",
    "value": 600.0
  },
  "minimumVerticalRadius": {
    "type": "StructuredValue",
    "value": {
      "minimumVerticalRadiusCrest": 600,
      "minimumVerticalRadiusHollow": 600
    }
  },
  "sidingId": {
    "type": "Text",
    "value": "S1"
  },
  "tenClassification": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/ten-classifications/10"
  },
  "verificationINF": {
    "type": "Text",
    "value": "2019/250-INF-0001"
  },
  "accelerationLevelCrossing": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "connectedTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:Track:t1"
  },
  "etcsNationalPacket44Function": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/01"
  },
  "etcsRestrictionsConditionsDoc": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "switchProtectControlWarning": {
    "type": "Boolean",
    "value": true
  },
  "switchRadioSystem": {
    "type": "Boolean",
    "value": true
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

#### Siding NGSI-LD key-values Example

Here is an example of a Siding in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Siding:siding1",
  "type": "Siding",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "demonstrationINF": "EC-INF-2026-0001",
  "gradient": 12.0,
  "hasElectricShoreSupply": true,
  "hasExternalCleaning": true,
  "hasRefuelling": true,
  "hasSandRestocking": true,
  "hasToiletDischarge": true,
  "hasWaterRestocking": true,
  "lengthOfSiding": 400.0,
  "maxCurrentStandstillPantograph": 200.0,
  "minimumHorizontalRadius": 600.0,
  "minimumVerticalRadius": {
    "minimumVerticalRadiusCrest": 600,
    "minimumVerticalRadiusHollow": 600
  },
  "sidingId": "S1",
  "tenClassification": "http://data.europa.eu/949/concepts/ten-classifications/10",
  "verificationINF": "2019/250-INF-0001",
  "accelerationLevelCrossing": "urn:ngsi-ld:Document:doc1",
  "connectedTo": "urn:ngsi-ld:Track:t1",
  "etcsNationalPacket44Function": "http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/01",
  "etcsRestrictionsConditionsDoc": "urn:ngsi-ld:Document:doc1",
  "switchProtectControlWarning": true,
  "switchRadioSystem": true,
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
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/Siding/context.jsonld"
  ]
}
```

</details>

#### Siding NGSI-LD normalized Example

Here is an example of a Siding in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Siding:siding1",
  "type": "Siding",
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
  "demonstrationINF": {
    "type": "Property",
    "value": "EC-INF-2026-0001"
  },
  "gradient": {
    "type": "Property",
    "value": 12.0
  },
  "hasElectricShoreSupply": {
    "type": "Property",
    "value": true
  },
  "hasExternalCleaning": {
    "type": "Property",
    "value": true
  },
  "hasRefuelling": {
    "type": "Property",
    "value": true
  },
  "hasSandRestocking": {
    "type": "Property",
    "value": true
  },
  "hasToiletDischarge": {
    "type": "Property",
    "value": true
  },
  "hasWaterRestocking": {
    "type": "Property",
    "value": true
  },
  "lengthOfSiding": {
    "type": "Property",
    "value": 400.0
  },
  "maxCurrentStandstillPantograph": {
    "type": "Property",
    "value": 200.0
  },
  "minimumHorizontalRadius": {
    "type": "Property",
    "value": 600.0
  },
  "minimumVerticalRadius": {
    "type": "Property",
    "value": {
      "minimumVerticalRadiusCrest": 600,
      "minimumVerticalRadiusHollow": 600
    }
  },
  "sidingId": {
    "type": "Property",
    "value": "S1"
  },
  "tenClassification": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/ten-classifications/10"
  },
  "verificationINF": {
    "type": "Property",
    "value": "2019/250-INF-0001"
  },
  "accelerationLevelCrossing": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "connectedTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Track:t1"
  },
  "etcsNationalPacket44Function": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-national-packet-44-functions/01"
  },
  "etcsRestrictionsConditionsDoc": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "switchProtectControlWarning": {
    "type": "Property",
    "value": true
  },
  "switchRadioSystem": {
    "type": "Property",
    "value": true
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
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/Siding/context.jsonld"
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

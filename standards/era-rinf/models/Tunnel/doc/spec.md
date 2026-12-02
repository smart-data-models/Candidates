<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Tunnel
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Tunnel (era:Tunnel's own definition, verbatim, in the source ontology): A railway tunnel is an excavation or a construction around the track provided to allow the railway to pass for example higher land, buildings or water. Inherits attributes from era:InfrastructureElement/era:Feature (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Tunnel'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `complianceInfTsi[boolean]`: Compliance of the tunnel with TSI INF at the maximum permitted speed (RINF register parameter index: 1.1.1.1.8.8.1)
- `crossSectionArea[integer]`: Smallest cross section area in square metres of the tunnel (RINF register parameter index: 1.1.1.1.8.8)
- `demonstrationSRT[string]`: Unique number for EI declarations following the same format requirements as specified for EC declarations in Annex VII of Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.1.8.6, 1.2.1.0.5.4, 1.2.2.0.5.4)
- `dieselThermalAllowed[boolean]`: Indication whether it is allowed to use diesel or other thermal traction in the tunnel (RINF register parameter index: 1.2.1.0.5.9)
- `endLocation[object]`: Geographical coordinates in decimal degrees and km of the line at the end of a tunnel. (RINF register parameter index: 1.1.1.1.8.4) GeoJSON Point (WGS84).
  - `type[string]`
  - `coordinates[array]`
- `existOpeningHoursLimitation[boolean]`: Indicate, if there are any opening hours of the section of a line or Tunnel or Bridge.
- `existRestrictedDangerousGood[boolean]`: Indicate, if there are any limits on transportation of dangerous goods.
- `existRestrictedTypeOfVehicleOfTunnel[boolean]`: Indicate, if there are any limits on specific type of vehicle in the tunnel.
- `existTrainExclusionOfSimultaneity[boolean]`: Indicate, if passenger and freight trains meeting together in a tunnel is allowed
- `hasEmergencyPlan[boolean]`: Indication whether emergency plan exists. (RINF register parameter index: 1.1.1.1.8.9, 1.2.1.0.5.6, 1.2.2.0.5.6)
- `hasEvacuationAndRescuePoints[boolean]`: Indication of existence of evacuation and rescue points (RINF register parameter index: 1.1.1.1.8.13, 1.2.1.0.5.11, 1.2.2.0.5.10)
- `hasWalkway[boolean]`: Indication of existence of walkways (RINF register parameter index: 1.1.1.1.8.12, 1.2.1.0.5.10, 1.2.2.0.5.9)
- `lengthOfTunnel[number]`: Length of a tunnel in metres from entrance portal to exit portal. (RINF register parameter index: 1.1.1.1.8.7, 1.2.1.0.5.5, 1.2.2.0.5.5)
- `lineReferenceTunnelEnd[uri]`: Part of the End of tunnel that indicates the km of the line at the end of a tunnel. The End of tunnel is the Geographical coordinates in decimal degrees and km of the line at the end of a tunnel. (RINF register parameter index: 1.1.1.1.8.4)
- `lineReferenceTunnelStart[uri]`: Part of the Start of tunnel that indicates the km of the line at the beginning of a tunnel. The Start of tunnel is the Geographical coordinates in decimal degrees and km of the line at the beginning of a tunnel. (RINF register parameter index: 1.1.1.1.8.3)
- `maxTunnelSpeed[integer]`: Indicate the speed limit in a tunnel
- `nationalRollingStockFireCategory[string]`: Categorisation of how a passenger train with a fire on board will continue to operate for a defined time period - according to national rules if they exist. (RINF register parameter index: 1.1.1.1.8.11, 1.2.1.0.5.8, 1.2.2.0.5.8)
- `openingHoursLimitation[string]`: Opening hours of the section of a line or tunnel or a bridge
- `restrictedDangerousGood[string]`: Description of the type of dangerous good that are not allowed in the tunnel
- `restrictedTypeOfVehicleInTunnel[string]`: Specific types of vehicles restricted in the tunnel.
- `rollingStockFireCategory[uri]`: Categorisation how a passenger train with a fire on board will continue to operate for a defined time period (RINF register parameter index: 1.1.1.1.8.10, 1.2.1.0.5.7, 1.2.2.0.5.7) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Rolling Stock Fire Categories' SKOS concept scheme (http://data.europa.eu/949/concepts/rolling-stock-fire/Categories), 9 concepts, enumerated below from era-skos.
- `specialTunnelArea[uri]`: Relates a tunnel with a special area or location.
- `startLocation[object]`: Part of the Start of tunnel that indicates the Geographical coordinates according to the standard World Geodetic System (WGS). Precision for both geographical latitude and geographical longitude is assumed as [NN.NNNNNNN] in degrees with decimals what gives discretion of 10 cm in the network. The Start of tunnel is the Geographical coordinates in decimal degrees and km of the line at the beginning of a tunnel. (RINF register parameter index: 1.1.1.1.8.3) GeoJSON Point (WGS84).
  - `type[string]`
  - `coordinates[array]`
- `tunnelDocRef[uri]`: Electronic document available from the IM stored by the Agency with precise description of the clearance gauge and geometry of the tunnel. (RINF register parameter index: 1.1.1.1.8.8.2)
- `tunnelIdentification[string]`: Unique tunnel identification or unique tunnel number within Member State (RINF register parameter index: 1.1.1.1.8.2, 1.2.1.0.5.2, 1.2.2.0.5.2)
- `verificationSRT[string]`: Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.1.8.5, 1.2.1.0.5.3, 1.2.2.0.5.3)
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
Tunnel:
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
      - Tunnel
      description: NGSI-LD Entity type. It must be equal to 'Tunnel'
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
    complianceInfTsi:
      type: boolean
      description: 'Compliance of the tunnel with TSI INF at the maximum permitted speed (RINF register parameter index: 1.1.1.1.8.8.1)'
      x-ngsi:
        type: Property
    crossSectionArea:
      type: integer
      description: 'Smallest cross section area in square metres of the tunnel (RINF register parameter index: 1.1.1.1.8.8)'
      x-ngsi:
        type: Property
    demonstrationSRT:
      type: string
      description: 'Unique number for EI declarations following the same format requirements as specified for EC declarations in Annex VII of Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.1.8.6, 1.2.1.0.5.4, 1.2.2.0.5.4)'
      x-ngsi:
        type: Property
    dieselThermalAllowed:
      type: boolean
      description: 'Indication whether it is allowed to use diesel or other thermal traction in the tunnel (RINF register parameter index: 1.2.1.0.5.9)'
      x-ngsi:
        type: Property
    endLocation:
      type: object
      description: 'Geographical coordinates in decimal degrees and km of the line at the end of a tunnel. (RINF register parameter index: 1.1.1.1.8.4) GeoJSON Point (WGS84).'
      x-ngsi:
        type: Property
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          items:
            type: number
          minItems: 2
          maxItems: 2
    existOpeningHoursLimitation:
      type: boolean
      description: Indicate, if there are any opening hours of the section of a line or Tunnel or Bridge.
      x-ngsi:
        type: Property
    existRestrictedDangerousGood:
      type: boolean
      description: Indicate, if there are any limits on transportation of dangerous goods.
      x-ngsi:
        type: Property
    existRestrictedTypeOfVehicleOfTunnel:
      type: boolean
      description: Indicate, if there are any limits on specific type of vehicle in the tunnel.
      x-ngsi:
        type: Property
    existTrainExclusionOfSimultaneity:
      type: boolean
      description: Indicate, if passenger and freight trains meeting together in a tunnel is allowed
      x-ngsi:
        type: Property
    hasEmergencyPlan:
      type: boolean
      description: 'Indication whether emergency plan exists. (RINF register parameter index: 1.1.1.1.8.9, 1.2.1.0.5.6, 1.2.2.0.5.6)'
      x-ngsi:
        type: Property
    hasEvacuationAndRescuePoints:
      type: boolean
      description: 'Indication of existence of evacuation and rescue points (RINF register parameter index: 1.1.1.1.8.13, 1.2.1.0.5.11, 1.2.2.0.5.10)'
      x-ngsi:
        type: Property
    hasWalkway:
      type: boolean
      description: 'Indication of existence of walkways (RINF register parameter index: 1.1.1.1.8.12, 1.2.1.0.5.10, 1.2.2.0.5.9)'
      x-ngsi:
        type: Property
    lengthOfTunnel:
      type: number
      description: 'Length of a tunnel in metres from entrance portal to exit portal. (RINF register parameter index: 1.1.1.1.8.7, 1.2.1.0.5.5, 1.2.2.0.5.5)'
      x-ngsi:
        type: Property
    lineReferenceTunnelEnd:
      type: string
      format: uri
      description: |-
        Part of the End of tunnel that indicates the km of the line at the end of a tunnel.

        The End of tunnel is the Geographical coordinates in decimal degrees and km of the line at the end of a tunnel. (RINF register parameter index: 1.1.1.1.8.4)
      x-ngsi:
        type: Relationship
    lineReferenceTunnelStart:
      type: string
      format: uri
      description: |-
        Part of the Start of tunnel that indicates the km of the line at the beginning of a tunnel.

        The Start of tunnel is the Geographical coordinates in decimal degrees and km of the line at the beginning of a tunnel. (RINF register parameter index: 1.1.1.1.8.3)
      x-ngsi:
        type: Relationship
    maxTunnelSpeed:
      type: integer
      description: Indicate the speed limit in a tunnel
      x-ngsi:
        type: Property
    nationalRollingStockFireCategory:
      type: string
      description: 'Categorisation of how a passenger train with a fire on board will continue to operate for a defined time period - according to national rules if they exist. (RINF register parameter index: 1.1.1.1.8.11, 1.2.1.0.5.8, 1.2.2.0.5.8)'
      x-ngsi:
        type: Property
    openingHoursLimitation:
      type: string
      description: Opening hours of the section of a line or tunnel or a bridge
      x-ngsi:
        type: Property
    restrictedDangerousGood:
      type: string
      description: Description of the type of dangerous good that are not allowed in the tunnel
      x-ngsi:
        type: Property
    restrictedTypeOfVehicleInTunnel:
      type: string
      description: Specific types of vehicles restricted in the tunnel.
      x-ngsi:
        type: Property
    rollingStockFireCategory:
      type: string
      format: uri
      description: 'Categorisation how a passenger train with a fire on board will continue to operate for a defined time period (RINF register parameter index: 1.1.1.1.8.10, 1.2.1.0.5.7, 1.2.2.0.5.7) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Rolling Stock Fire Categories'' SKOS concept scheme (http://data.europa.eu/949/concepts/rolling-stock-fire/Categories), 9 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/rolling-stock-fire/10
      - http://data.europa.eu/949/concepts/rolling-stock-fire/20
      - http://data.europa.eu/949/concepts/rolling-stock-fire/30
      - http://data.europa.eu/949/concepts/rolling-stock-fire/eratv/10
      - http://data.europa.eu/949/concepts/rolling-stock-fire/eratv/20
      - http://data.europa.eu/949/concepts/rolling-stock-fire/eratv/no-category-acceptable-in-unnels-shorter-then-1km
      - http://data.europa.eu/949/concepts/rolling-stock-fire/eratv/not-applicable
      - http://data.europa.eu/949/concepts/rolling-stock-fire/eratv/otm
      - http://data.europa.eu/949/concepts/rolling-stock-fire/eratv/srt-tsi
    specialTunnelArea:
      type: string
      format: uri
      description: Relates a tunnel with a special area or location.
      x-ngsi:
        type: Relationship
    startLocation:
      type: object
      description: |-
        Part of the Start of tunnel that indicates the Geographical coordinates according to the standard World Geodetic System (WGS). Precision for both geographical latitude and geographical longitude is assumed as [NN.NNNNNNN] in degrees with decimals what gives discretion of 10 cm in the network.
        The Start of tunnel is the Geographical coordinates in decimal degrees and km of the line at the beginning of a tunnel. (RINF register parameter index: 1.1.1.1.8.3) GeoJSON Point (WGS84).
      x-ngsi:
        type: Property
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          items:
            type: number
          minItems: 2
          maxItems: 2
    tunnelDocRef:
      type: string
      format: uri
      description: 'Electronic document available from the IM stored by the Agency with precise description of the clearance gauge and geometry of the tunnel. (RINF register parameter index: 1.1.1.1.8.8.2)'
      x-ngsi:
        type: Relationship
    tunnelIdentification:
      type: string
      description: 'Unique tunnel identification or unique tunnel number within Member State (RINF register parameter index: 1.1.1.1.8.2, 1.2.1.0.5.2, 1.2.2.0.5.2)'
      x-ngsi:
        type: Property
    verificationSRT:
      type: string
      description: 'Unique number for EC declarations in accordance with Commission Implementing Regulation (EU) 2019/250. (RINF register parameter index: 1.1.1.1.8.5, 1.2.1.0.5.3, 1.2.2.0.5.3)'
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
  description: 'Tunnel (era:Tunnel''s own definition, verbatim, in the source ontology): A railway tunnel is an excavation or a construction around the track provided to allow the railway to pass for example higher land, buildings or water. Inherits attributes from era:InfrastructureElement/era:Feature (inlined here rather than via schema $ref, per this repo''s convention).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/Tunnel/schema.json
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

#### Tunnel NGSI-v2 key-values Example

Here is an example of a Tunnel in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Tunnel:montfictif",
  "type": "Tunnel",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "complianceInfTsi": true,
  "crossSectionArea": 45,
  "demonstrationSRT": "EC-SRT-2026-0001",
  "dieselThermalAllowed": true,
  "endLocation": {
    "type": "Point",
    "coordinates": [
      4.85,
      45.75
    ]
  },
  "existOpeningHoursLimitation": true,
  "existRestrictedDangerousGood": true,
  "existRestrictedTypeOfVehicleOfTunnel": true,
  "existTrainExclusionOfSimultaneity": true,
  "hasEmergencyPlan": true,
  "hasEvacuationAndRescuePoints": true,
  "hasWalkway": true,
  "lengthOfTunnel": 400.0,
  "lineReferenceTunnelEnd": "urn:ngsi-ld:NetPointReference:npr1",
  "lineReferenceTunnelStart": "urn:ngsi-ld:NetPointReference:npr1",
  "maxTunnelSpeed": 160,
  "nationalRollingStockFireCategory": "Category A (national rule)",
  "openingHoursLimitation": "06:00-23:00 daily",
  "restrictedDangerousGood": "Class 1 explosives",
  "restrictedTypeOfVehicleInTunnel": "Road-rail vehicles outside maintenance windows",
  "rollingStockFireCategory": "http://data.europa.eu/949/concepts/rolling-stock-fire/10",
  "specialTunnelArea": "urn:ngsi-ld:SpecialTunnelArea:montfictif-sta1",
  "startLocation": {
    "type": "Point",
    "coordinates": [
      4.85,
      45.75
    ]
  },
  "tunnelDocRef": "urn:ngsi-ld:Document:doc1",
  "tunnelIdentification": "FR-TUN-0042",
  "verificationSRT": "2019/250-SRT-0001",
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

#### Tunnel NGSI-v2 normalized Example

Here is an example of a Tunnel in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Tunnel:montfictif",
  "type": "Tunnel",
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
  "complianceInfTsi": {
    "type": "Boolean",
    "value": true
  },
  "crossSectionArea": {
    "type": "Number",
    "value": 45
  },
  "demonstrationSRT": {
    "type": "Text",
    "value": "EC-SRT-2026-0001"
  },
  "dieselThermalAllowed": {
    "type": "Boolean",
    "value": true
  },
  "endLocation": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        4.85,
        45.75
      ]
    }
  },
  "existOpeningHoursLimitation": {
    "type": "Boolean",
    "value": true
  },
  "existRestrictedDangerousGood": {
    "type": "Boolean",
    "value": true
  },
  "existRestrictedTypeOfVehicleOfTunnel": {
    "type": "Boolean",
    "value": true
  },
  "existTrainExclusionOfSimultaneity": {
    "type": "Boolean",
    "value": true
  },
  "hasEmergencyPlan": {
    "type": "Boolean",
    "value": true
  },
  "hasEvacuationAndRescuePoints": {
    "type": "Boolean",
    "value": true
  },
  "hasWalkway": {
    "type": "Boolean",
    "value": true
  },
  "lengthOfTunnel": {
    "type": "Number",
    "value": 400.0
  },
  "lineReferenceTunnelEnd": {
    "type": "URL",
    "value": "urn:ngsi-ld:NetPointReference:npr1"
  },
  "lineReferenceTunnelStart": {
    "type": "URL",
    "value": "urn:ngsi-ld:NetPointReference:npr1"
  },
  "maxTunnelSpeed": {
    "type": "Number",
    "value": 160
  },
  "nationalRollingStockFireCategory": {
    "type": "Text",
    "value": "Category A (national rule)"
  },
  "openingHoursLimitation": {
    "type": "Text",
    "value": "06:00-23:00 daily"
  },
  "restrictedDangerousGood": {
    "type": "Text",
    "value": "Class 1 explosives"
  },
  "restrictedTypeOfVehicleInTunnel": {
    "type": "Text",
    "value": "Road-rail vehicles outside maintenance windows"
  },
  "rollingStockFireCategory": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/rolling-stock-fire/10"
  },
  "specialTunnelArea": {
    "type": "URL",
    "value": "urn:ngsi-ld:SpecialTunnelArea:montfictif-sta1"
  },
  "startLocation": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        4.85,
        45.75
      ]
    }
  },
  "tunnelDocRef": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "tunnelIdentification": {
    "type": "Text",
    "value": "FR-TUN-0042"
  },
  "verificationSRT": {
    "type": "Text",
    "value": "2019/250-SRT-0001"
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

#### Tunnel NGSI-LD key-values Example

Here is an example of a Tunnel in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Tunnel:montfictif",
  "type": "Tunnel",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "complianceInfTsi": true,
  "crossSectionArea": 45,
  "demonstrationSRT": "EC-SRT-2026-0001",
  "dieselThermalAllowed": true,
  "endLocation": {
    "type": "Point",
    "coordinates": [
      4.85,
      45.75
    ]
  },
  "existOpeningHoursLimitation": true,
  "existRestrictedDangerousGood": true,
  "existRestrictedTypeOfVehicleOfTunnel": true,
  "existTrainExclusionOfSimultaneity": true,
  "hasEmergencyPlan": true,
  "hasEvacuationAndRescuePoints": true,
  "hasWalkway": true,
  "lengthOfTunnel": 400.0,
  "lineReferenceTunnelEnd": "urn:ngsi-ld:NetPointReference:npr1",
  "lineReferenceTunnelStart": "urn:ngsi-ld:NetPointReference:npr1",
  "maxTunnelSpeed": 160,
  "nationalRollingStockFireCategory": "Category A (national rule)",
  "openingHoursLimitation": "06:00-23:00 daily",
  "restrictedDangerousGood": "Class 1 explosives",
  "restrictedTypeOfVehicleInTunnel": "Road-rail vehicles outside maintenance windows",
  "rollingStockFireCategory": "http://data.europa.eu/949/concepts/rolling-stock-fire/10",
  "specialTunnelArea": "urn:ngsi-ld:SpecialTunnelArea:montfictif-sta1",
  "startLocation": {
    "type": "Point",
    "coordinates": [
      4.85,
      45.75
    ]
  },
  "tunnelDocRef": "urn:ngsi-ld:Document:doc1",
  "tunnelIdentification": "FR-TUN-0042",
  "verificationSRT": "2019/250-SRT-0001",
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
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/Tunnel/context.jsonld"
  ]
}
```

</details>

#### Tunnel NGSI-LD normalized Example

Here is an example of a Tunnel in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Tunnel:montfictif",
  "type": "Tunnel",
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
  "complianceInfTsi": {
    "type": "Property",
    "value": true
  },
  "crossSectionArea": {
    "type": "Property",
    "value": 45
  },
  "demonstrationSRT": {
    "type": "Property",
    "value": "EC-SRT-2026-0001"
  },
  "dieselThermalAllowed": {
    "type": "Property",
    "value": true
  },
  "endLocation": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        4.85,
        45.75
      ]
    }
  },
  "existOpeningHoursLimitation": {
    "type": "Property",
    "value": true
  },
  "existRestrictedDangerousGood": {
    "type": "Property",
    "value": true
  },
  "existRestrictedTypeOfVehicleOfTunnel": {
    "type": "Property",
    "value": true
  },
  "existTrainExclusionOfSimultaneity": {
    "type": "Property",
    "value": true
  },
  "hasEmergencyPlan": {
    "type": "Property",
    "value": true
  },
  "hasEvacuationAndRescuePoints": {
    "type": "Property",
    "value": true
  },
  "hasWalkway": {
    "type": "Property",
    "value": true
  },
  "lengthOfTunnel": {
    "type": "Property",
    "value": 400.0
  },
  "lineReferenceTunnelEnd": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NetPointReference:npr1"
  },
  "lineReferenceTunnelStart": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NetPointReference:npr1"
  },
  "maxTunnelSpeed": {
    "type": "Property",
    "value": 160
  },
  "nationalRollingStockFireCategory": {
    "type": "Property",
    "value": "Category A (national rule)"
  },
  "openingHoursLimitation": {
    "type": "Property",
    "value": "06:00-23:00 daily"
  },
  "restrictedDangerousGood": {
    "type": "Property",
    "value": "Class 1 explosives"
  },
  "restrictedTypeOfVehicleInTunnel": {
    "type": "Property",
    "value": "Road-rail vehicles outside maintenance windows"
  },
  "rollingStockFireCategory": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/rolling-stock-fire/10"
  },
  "specialTunnelArea": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:SpecialTunnelArea:montfictif-sta1"
  },
  "startLocation": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        4.85,
        45.75
      ]
    }
  },
  "tunnelDocRef": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "tunnelIdentification": {
    "type": "Property",
    "value": "FR-TUN-0042"
  },
  "verificationSRT": {
    "type": "Property",
    "value": "2019/250-SRT-0001"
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
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/Tunnel/context.jsonld"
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

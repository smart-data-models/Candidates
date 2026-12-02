<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: OperationalPoint
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Operational Point (era:OperationalPoint's own definition, verbatim, in the source ontology): An operational point (OP) means any location for train service operations, where train services may begin and end or change route, and where passenger or freight services may be provided; operational point also means any location at boundaries between Member States or infrastructure managers. Inherits attributes from era:InfrastructureElement/era:Feature (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'OperationalPoint'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `digitalSchematicOverview[string]`: Diagrammatic representation of the operational point in Well Known Text polyline (RINF register parameter index: 1.2.0.0.0.7.2)
- `hasSchematicOverviewOPDigitalForm[boolean]`: The existence of a schematic overview of the operational point in digital form. (RINF register parameter index: 1.2.0.0.0.7)
- `localRulesOrRestrictions[boolean]`: Existence of rules and restrictions of a strictly local nature (RINF register parameter index: 1.1.1.4.1, 1.2.3.1)
- `localRulesOrRestrictionsDoc[uri]`: Electronic document available from the IM stored by the Agency providing additional information. (RINF register parameter index: 1.1.1.4.2, 1.2.3.2)
- `opName[string]`: Name normally related to the town or village or to traffic control purpose. (RINF register parameter index: 1.2.0.0.0.1)
- `opType[uri]`: Type of facility in relation to the dominating operational functions. (RINF register parameter index: 1.2.0.0.0.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Operational Point Types' SKOS concept scheme (http://data.europa.eu/949/concepts/op-types/OperationalPointTypes), 15 concepts, enumerated below from era-skos.
- `opTypeGaugeChangeover[string]`: Type of track gauge changeover facility. (RINF register parameter index: 1.2.0.0.0.4.1)
- `referenceBorderPoint[uri]`: Relates an operational point that is a border point with an instance of the list of reference border points that are specified in the RINF Application Guide.
- `schematicOverviewOP[uri]`: Document providing the schematic overview of the operational point (RINF register parameter index: 1.2.0.0.0.7.1)
- `uopid[string]`: Code composed of country code and alphanumeric operational point code. (RINF register parameter index: 1.2.0.0.0.2)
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
OperationalPoint:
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
      - OperationalPoint
      description: NGSI-LD Entity type. It must be equal to 'OperationalPoint'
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
    digitalSchematicOverview:
      type: string
      description: 'Diagrammatic representation of the operational point in Well Known Text polyline (RINF register parameter index: 1.2.0.0.0.7.2)'
      x-ngsi:
        type: Property
    hasSchematicOverviewOPDigitalForm:
      type: boolean
      description: 'The existence of a schematic overview of the operational point in digital form. (RINF register parameter index: 1.2.0.0.0.7)'
      x-ngsi:
        type: Property
    localRulesOrRestrictions:
      type: boolean
      description: 'Existence of rules and restrictions of a strictly local nature (RINF register parameter index: 1.1.1.4.1, 1.2.3.1)'
      x-ngsi:
        type: Property
    localRulesOrRestrictionsDoc:
      type: string
      format: uri
      description: 'Electronic document available from the IM stored by the Agency providing additional information. (RINF register parameter index: 1.1.1.4.2, 1.2.3.2)'
      x-ngsi:
        type: Relationship
    opName:
      type: string
      description: 'Name normally related to the town or village or to traffic control purpose. (RINF register parameter index: 1.2.0.0.0.1)'
      x-ngsi:
        type: Property
    opType:
      type: string
      format: uri
      description: 'Type of facility in relation to the dominating operational functions. (RINF register parameter index: 1.2.0.0.0.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Operational Point Types'' SKOS concept scheme (http://data.europa.eu/949/concepts/op-types/OperationalPointTypes), 15 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/op-types/10
      - http://data.europa.eu/949/concepts/op-types/100
      - http://data.europa.eu/949/concepts/op-types/110
      - http://data.europa.eu/949/concepts/op-types/120
      - http://data.europa.eu/949/concepts/op-types/130
      - http://data.europa.eu/949/concepts/op-types/140
      - http://data.europa.eu/949/concepts/op-types/150
      - http://data.europa.eu/949/concepts/op-types/20
      - http://data.europa.eu/949/concepts/op-types/30
      - http://data.europa.eu/949/concepts/op-types/40
      - http://data.europa.eu/949/concepts/op-types/50
      - http://data.europa.eu/949/concepts/op-types/60
      - http://data.europa.eu/949/concepts/op-types/70
      - http://data.europa.eu/949/concepts/op-types/80
      - http://data.europa.eu/949/concepts/op-types/90
    opTypeGaugeChangeover:
      type: string
      description: 'Type of track gauge changeover facility. (RINF register parameter index: 1.2.0.0.0.4.1)'
      x-ngsi:
        type: Property
    referenceBorderPoint:
      type: string
      format: uri
      description: Relates an operational point that is a border point with an instance of the list of reference border points that are specified in the RINF Application Guide.
      x-ngsi:
        type: Relationship
    schematicOverviewOP:
      type: string
      format: uri
      description: 'Document providing the schematic overview of the operational point (RINF register parameter index: 1.2.0.0.0.7.1)'
      x-ngsi:
        type: Property
    uopid:
      type: string
      description: 'Code composed of country code and alphanumeric operational point code. (RINF register parameter index: 1.2.0.0.0.2)'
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
  description: 'Operational Point (era:OperationalPoint''s own definition, verbatim, in the source ontology): An operational point (OP) means any location for train service operations, where train services may begin and end or change route, and where passenger or freight services may be provided; operational point also means any location at boundaries between Member States or infrastructure managers. Inherits attributes from era:InfrastructureElement/era:Feature (inlined here rather than via schema $ref, per this repo''s convention).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/OperationalPoint/schema.json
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

#### OperationalPoint NGSI-v2 key-values Example

Here is an example of a OperationalPoint in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OperationalPoint:fictburg",
  "type": "OperationalPoint",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "digitalSchematicOverview": "LINESTRING(4.85 45.75, 4.86 45.76)",
  "hasSchematicOverviewOPDigitalForm": true,
  "localRulesOrRestrictions": true,
  "localRulesOrRestrictionsDoc": "urn:ngsi-ld:Document:doc1",
  "opName": "Fictburg Central",
  "opType": "http://data.europa.eu/949/concepts/op-types/10",
  "opTypeGaugeChangeover": "not applicable",
  "referenceBorderPoint": "urn:ngsi-ld:ReferenceBorderPoint:bp1",
  "schematicOverviewOP": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
  "uopid": "FR0000FICT",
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

#### OperationalPoint NGSI-v2 normalized Example

Here is an example of a OperationalPoint in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OperationalPoint:fictburg",
  "type": "OperationalPoint",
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
  "digitalSchematicOverview": {
    "type": "Text",
    "value": "LINESTRING(4.85 45.75, 4.86 45.76)"
  },
  "hasSchematicOverviewOPDigitalForm": {
    "type": "Boolean",
    "value": true
  },
  "localRulesOrRestrictions": {
    "type": "Boolean",
    "value": true
  },
  "localRulesOrRestrictionsDoc": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "opName": {
    "type": "Text",
    "value": "Fictburg Central"
  },
  "opType": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/op-types/10"
  },
  "opTypeGaugeChangeover": {
    "type": "Text",
    "value": "not applicable"
  },
  "referenceBorderPoint": {
    "type": "URL",
    "value": "urn:ngsi-ld:ReferenceBorderPoint:bp1"
  },
  "schematicOverviewOP": {
    "type": "URL",
    "value": "https://rinf.data.era.europa.eu/documents/doc1.pdf"
  },
  "uopid": {
    "type": "Text",
    "value": "FR0000FICT"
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

#### OperationalPoint NGSI-LD key-values Example

Here is an example of a OperationalPoint in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OperationalPoint:fictburg",
  "type": "OperationalPoint",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "digitalSchematicOverview": "LINESTRING(4.85 45.75, 4.86 45.76)",
  "hasSchematicOverviewOPDigitalForm": true,
  "localRulesOrRestrictions": true,
  "localRulesOrRestrictionsDoc": "urn:ngsi-ld:Document:doc1",
  "opName": "Fictburg Central",
  "opType": "http://data.europa.eu/949/concepts/op-types/10",
  "opTypeGaugeChangeover": "not applicable",
  "referenceBorderPoint": "urn:ngsi-ld:ReferenceBorderPoint:bp1",
  "schematicOverviewOP": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
  "uopid": "FR0000FICT",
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
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/OperationalPoint/context.jsonld"
  ]
}
```

</details>

#### OperationalPoint NGSI-LD normalized Example

Here is an example of a OperationalPoint in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OperationalPoint:fictburg",
  "type": "OperationalPoint",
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
  "digitalSchematicOverview": {
    "type": "Property",
    "value": "LINESTRING(4.85 45.75, 4.86 45.76)"
  },
  "hasSchematicOverviewOPDigitalForm": {
    "type": "Property",
    "value": true
  },
  "localRulesOrRestrictions": {
    "type": "Property",
    "value": true
  },
  "localRulesOrRestrictionsDoc": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "opName": {
    "type": "Property",
    "value": "Fictburg Central"
  },
  "opType": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/op-types/10"
  },
  "opTypeGaugeChangeover": {
    "type": "Property",
    "value": "not applicable"
  },
  "referenceBorderPoint": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ReferenceBorderPoint:bp1"
  },
  "schematicOverviewOP": {
    "type": "Relationship",
    "object": "https://rinf.data.era.europa.eu/documents/doc1.pdf"
  },
  "uopid": {
    "type": "Property",
    "value": "FR0000FICT"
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
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/OperationalPoint/context.jsonld"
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

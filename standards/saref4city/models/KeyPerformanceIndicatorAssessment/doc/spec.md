<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: KeyPerformanceIndicatorAssessment
=========================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4city)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4city/KeyPerformanceIndicatorAssessment. The assessment of a KPI calculated by a given agent at a given time (e.g. '70% road congestion on road segment 50 at 13:30 on 2026-05-20'), as opposed to the general KPI definition held by the related KeyPerformanceIndicator entity. Note: saref4city.ttl declares `s4city:refersToFeature rdfs:domain s4city:KeyPerformanceIndicatorAssessment ; rdfs:range geo:Feature`, so `refersToFeature` is included here even though it is omitted from Table 4 of ETSI TS 103 410-4 clause 4.2.7 (the .ttl was treated as authoritative for this discrepancy).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'KeyPerformanceIndicatorAssessment'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasName[string]`: Name of the KPI assessment. Model: [https://saref.etsi.org/saref4city/hasName](https://saref.etsi.org/saref4city/hasName)
- `hasDescription[string]`: Natural-language description of the KPI assessment. Model: [https://saref.etsi.org/saref4city/hasDescription](https://saref.etsi.org/saref4city/hasDescription)
- `hasValue[string]`: The value of the KPI assessment (exactly one, per the ontology's cardinality restriction), e.g. '70' for a 70% congestion value. Model: [https://saref.etsi.org/core/hasValue (reused from SAREF core)](https://saref.etsi.org/core/hasValue (reused from SAREF core))
- `hasCreationDate[date-time]`: Domain creation date of this KPI assessment (distinct from the generic record-level `dateCreated`). Model: [https://saref.etsi.org/saref4city/hasCreationDate](https://saref.etsi.org/saref4city/hasCreationDate)
- `hasExpirationDate[date-time]`: Expiration date of this KPI assessment. Model: [https://saref.etsi.org/saref4city/hasExpirationDate](https://saref.etsi.org/saref4city/hasExpirationDate)
- `hasLastUpdateDate[date-time]`: Last update date of this KPI assessment (distinct from the generic record-level `dateModified`). Model: [https://saref.etsi.org/saref4city/hasLastUpdateDate](https://saref.etsi.org/saref4city/hasLastUpdateDate)
- `isMeasuredIn[uri]`: The saref:UnitOfMeasure the KPI assessment's value is expressed in. Model: [https://saref.etsi.org/core/isMeasuredIn (reused from SAREF core)](https://saref.etsi.org/core/isMeasuredIn (reused from SAREF core))
- `assesses[uri]`: The saref:FeatureOfInterest this KPI assessment assesses. Model: [https://saref.etsi.org/saref4city/assesses](https://saref.etsi.org/saref4city/assesses)
- `isAssessedBy[uri]`: The Agent that performed this KPI assessment. Model: [https://saref.etsi.org/saref4city/isAssessedBy](https://saref.etsi.org/saref4city/isAssessedBy)
- `isDerivedFrom[array]`: The saref:Observation(s) aggregated to calculate this KPI assessment's value. Model: [https://saref.etsi.org/saref4city/isDerivedFrom](https://saref.etsi.org/saref4city/isDerivedFrom)
- `quantifiesKPI[uri]`: The general KeyPerformanceIndicator this assessment quantifies. Model: [https://saref.etsi.org/saref4city/quantifiesKPI](https://saref.etsi.org/saref4city/quantifiesKPI)
- `refersToTime[uri]`: The time:TemporalEntity (instant or interval, from the W3C Time ontology) this assessment refers to. Model: [https://saref.etsi.org/saref4city/refersToTime](https://saref.etsi.org/saref4city/refersToTime)
- `refersToFeature[uri]`: The geo:Feature (geographical location) this KPI assessment refers to. Model: [https://saref.etsi.org/saref4city/refersToFeature](https://saref.etsi.org/saref4city/refersToFeature)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasValue`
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
KeyPerformanceIndicatorAssessment:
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
      - KeyPerformanceIndicatorAssessment
      description: NGSI-LD Entity type. It must be equal to 'KeyPerformanceIndicatorAssessment'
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
    hasName:
      type: string
      description: Name of the KPI assessment.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4city/hasName
    hasDescription:
      type: string
      description: Natural-language description of the KPI assessment.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4city/hasDescription
    hasValue:
      type: string
      description: The value of the KPI assessment (exactly one, per the ontology's cardinality restriction), e.g. '70' for a 70% congestion value.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/core/hasValue (reused from SAREF core)
    hasCreationDate:
      type: string
      format: date-time
      description: Domain creation date of this KPI assessment (distinct from the generic record-level `dateCreated`).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4city/hasCreationDate
    hasExpirationDate:
      type: string
      format: date-time
      description: Expiration date of this KPI assessment.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4city/hasExpirationDate
    hasLastUpdateDate:
      type: string
      format: date-time
      description: Last update date of this KPI assessment (distinct from the generic record-level `dateModified`).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4city/hasLastUpdateDate
    isMeasuredIn:
      type: string
      format: uri
      description: The saref:UnitOfMeasure the KPI assessment's value is expressed in.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/core/isMeasuredIn (reused from SAREF core)
    assesses:
      type: string
      format: uri
      description: The saref:FeatureOfInterest this KPI assessment assesses.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/assesses
    isAssessedBy:
      type: string
      format: uri
      description: The Agent that performed this KPI assessment.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/isAssessedBy
    isDerivedFrom:
      type: array
      items:
        type: string
        format: uri
      description: The saref:Observation(s) aggregated to calculate this KPI assessment's value.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/isDerivedFrom
    quantifiesKPI:
      type: string
      format: uri
      description: The general KeyPerformanceIndicator this assessment quantifies.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/quantifiesKPI
    refersToTime:
      type: string
      format: uri
      description: The time:TemporalEntity (instant or interval, from the W3C Time ontology) this assessment refers to.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/refersToTime
    refersToFeature:
      type: string
      format: uri
      description: The geo:Feature (geographical location) this KPI assessment refers to.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/refersToFeature
  type: object
  description: 'https://saref.etsi.org/saref4city/KeyPerformanceIndicatorAssessment. The assessment of a KPI calculated by a given agent at a given time (e.g. ''70% road congestion on road segment 50 at 13:30 on 2026-05-20''), as opposed to the general KPI definition held by the related KeyPerformanceIndicator entity. Note: saref4city.ttl declares `s4city:refersToFeature rdfs:domain s4city:KeyPerformanceIndicatorAssessment ; rdfs:range geo:Feature`, so `refersToFeature` is included here even though it is omitted from Table 4 of ETSI TS 103 410-4 clause 4.2.7 (the .ttl was treated as authoritative for this discrepancy).'
  required:
  - id
  - type
  - hasValue
  x-version: 0.0.1
  x-model-tags: SAREF4CITY,SmartCity,KeyPerformanceIndicator
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/KeyPerformanceIndicatorAssessment/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4city
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### KeyPerformanceIndicatorAssessment NGSI-v2 key-values Example

Here is an example of a KeyPerformanceIndicatorAssessment in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:KeyPerformanceIndicatorAssessment:RoadSegment50Congestion2026-05-20T13-30-00",
  "type": "KeyPerformanceIndicatorAssessment",
  "dateCreated": "2026-05-20T13:30:00Z",
  "dateModified": "2026-05-20T13:30:00Z",
  "source": "https://datos.madrid.es",
  "dataProvider": "Ayuntamiento de Madrid",
  "hasName": "Road segment 50 congestion assessment 2026-05-20T13:30:00",
  "hasDescription": "Road congestion assessment for road segment 50 at 13:30 on 2026-05-20, derived from aggregated car speed, pollution and traffic-API observations.",
  "hasValue": "70",
  "hasCreationDate": "2026-05-20T13:30:00Z",
  "hasExpirationDate": "2026-05-21T13:30:00Z",
  "hasLastUpdateDate": "2026-05-20T13:30:00Z",
  "isMeasuredIn": "urn:ngsi-ld:UnitOfMeasure:Percent",
  "assesses": "urn:ngsi-ld:RoadSegment:50",
  "isAssessedBy": "urn:ngsi-ld:Agent:AyuntamientoDeMadrid",
  "isDerivedFrom": [
    "urn:ngsi-ld:Observation:CarsSpeed2026-05-20",
    "urn:ngsi-ld:Observation:Pollution2026-05-20",
    "urn:ngsi-ld:Observation:GMapsAPI2026-05-20"
  ],
  "quantifiesKPI": "urn:ngsi-ld:KeyPerformanceIndicator:RoadCongestion",
  "refersToTime": "urn:ngsi-ld:TimeInstant:2026-05-20T13:30:00Z",
  "refersToFeature": "urn:ngsi-ld:CityObject:RoadSegment50"
}
```

</details>

#### KeyPerformanceIndicatorAssessment NGSI-v2 normalized Example

Here is an example of a KeyPerformanceIndicatorAssessment in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:KeyPerformanceIndicatorAssessment:RoadSegment50Congestion2026-05-20T13-30-00",
  "type": "KeyPerformanceIndicatorAssessment",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-05-20T13:30:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-05-20T13:30:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://datos.madrid.es"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Ayuntamiento de Madrid"
  },
  "hasName": {
    "type": "Text",
    "value": "Road segment 50 congestion assessment 2026-05-20T13:30:00"
  },
  "hasDescription": {
    "type": "Text",
    "value": "Road congestion assessment for road segment 50 at 13:30 on 2026-05-20, derived from aggregated car speed, pollution and traffic-API observations."
  },
  "hasValue": {
    "type": "Text",
    "value": "70"
  },
  "hasCreationDate": {
    "type": "DateTime",
    "value": "2026-05-20T13:30:00Z"
  },
  "hasExpirationDate": {
    "type": "DateTime",
    "value": "2026-05-21T13:30:00Z"
  },
  "hasLastUpdateDate": {
    "type": "DateTime",
    "value": "2026-05-20T13:30:00Z"
  },
  "isMeasuredIn": {
    "type": "URL",
    "value": "urn:ngsi-ld:UnitOfMeasure:Percent"
  },
  "assesses": {
    "type": "URL",
    "value": "urn:ngsi-ld:RoadSegment:50"
  },
  "isAssessedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:Agent:AyuntamientoDeMadrid"
  },
  "isDerivedFrom": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Observation:CarsSpeed2026-05-20",
      "urn:ngsi-ld:Observation:Pollution2026-05-20",
      "urn:ngsi-ld:Observation:GMapsAPI2026-05-20"
    ]
  },
  "quantifiesKPI": {
    "type": "URL",
    "value": "urn:ngsi-ld:KeyPerformanceIndicator:RoadCongestion"
  },
  "refersToTime": {
    "type": "URL",
    "value": "urn:ngsi-ld:TimeInstant:2026-05-20T13:30:00Z"
  },
  "refersToFeature": {
    "type": "URL",
    "value": "urn:ngsi-ld:CityObject:RoadSegment50"
  }
}
```

</details>

#### KeyPerformanceIndicatorAssessment NGSI-LD key-values Example

Here is an example of a KeyPerformanceIndicatorAssessment in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:KeyPerformanceIndicatorAssessment:RoadSegment50Congestion2026-05-20T13-30-00",
  "type": "KeyPerformanceIndicatorAssessment",
  "dateCreated": "2026-05-20T13:30:00Z",
  "dateModified": "2026-05-20T13:30:00Z",
  "source": "https://datos.madrid.es",
  "dataProvider": "Ayuntamiento de Madrid",
  "hasName": "Road segment 50 congestion assessment 2026-05-20T13:30:00",
  "hasDescription": "Road congestion assessment for road segment 50 at 13:30 on 2026-05-20, derived from aggregated car speed, pollution and traffic-API observations.",
  "hasValue": "70",
  "hasCreationDate": "2026-05-20T13:30:00Z",
  "hasExpirationDate": "2026-05-21T13:30:00Z",
  "hasLastUpdateDate": "2026-05-20T13:30:00Z",
  "isMeasuredIn": "urn:ngsi-ld:UnitOfMeasure:Percent",
  "assesses": "urn:ngsi-ld:RoadSegment:50",
  "isAssessedBy": "urn:ngsi-ld:Agent:AyuntamientoDeMadrid",
  "isDerivedFrom": [
    "urn:ngsi-ld:Observation:CarsSpeed2026-05-20",
    "urn:ngsi-ld:Observation:Pollution2026-05-20",
    "urn:ngsi-ld:Observation:GMapsAPI2026-05-20"
  ],
  "quantifiesKPI": "urn:ngsi-ld:KeyPerformanceIndicator:RoadCongestion",
  "refersToTime": "urn:ngsi-ld:TimeInstant:2026-05-20T13:30:00Z",
  "refersToFeature": "urn:ngsi-ld:CityObject:RoadSegment50",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/KeyPerformanceIndicatorAssessment/context.jsonld"
  ]
}
```

</details>

#### KeyPerformanceIndicatorAssessment NGSI-LD normalized Example

Here is an example of a KeyPerformanceIndicatorAssessment in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:KeyPerformanceIndicatorAssessment:RoadSegment50Congestion2026-05-20T13-30-00",
  "type": "KeyPerformanceIndicatorAssessment",
  "dateCreated": {
    "type": "Property",
    "value": "2026-05-20T13:30:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-05-20T13:30:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://datos.madrid.es"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Ayuntamiento de Madrid"
  },
  "hasName": {
    "type": "Property",
    "value": "Road segment 50 congestion assessment 2026-05-20T13:30:00"
  },
  "hasDescription": {
    "type": "Property",
    "value": "Road congestion assessment for road segment 50 at 13:30 on 2026-05-20, derived from aggregated car speed, pollution and traffic-API observations."
  },
  "hasValue": {
    "type": "Property",
    "value": "70"
  },
  "hasCreationDate": {
    "type": "Property",
    "value": "2026-05-20T13:30:00Z"
  },
  "hasExpirationDate": {
    "type": "Property",
    "value": "2026-05-21T13:30:00Z"
  },
  "hasLastUpdateDate": {
    "type": "Property",
    "value": "2026-05-20T13:30:00Z"
  },
  "isMeasuredIn": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:UnitOfMeasure:Percent"
  },
  "assesses": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:RoadSegment:50"
  },
  "isAssessedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Agent:AyuntamientoDeMadrid"
  },
  "isDerivedFrom": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Observation:CarsSpeed2026-05-20",
      "urn:ngsi-ld:Observation:Pollution2026-05-20",
      "urn:ngsi-ld:Observation:GMapsAPI2026-05-20"
    ]
  },
  "quantifiesKPI": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:KeyPerformanceIndicator:RoadCongestion"
  },
  "refersToTime": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TimeInstant:2026-05-20T13:30:00Z"
  },
  "refersToFeature": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CityObject:RoadSegment50"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/KeyPerformanceIndicatorAssessment/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: KeyPerformanceIndicator
===============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4city)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4city/KeyPerformanceIndicator. A Key Performance Indicator (KPI) is a type of performance measurement; KPIs evaluate the success of an organization or of a particular activity in which it engages (definition taken from FIWARE, http://fiware-datamodels.readthedocs.io/en/latest/KeyPerformanceIndicator/doc/spec/index.html). This class holds the general, reusable definition of a KPI (e.g. 'road congestion'); its individual, timestamped values are represented separately as KeyPerformanceIndicatorAssessment entities, related to this one via s4city:quantifiesKPI.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'KeyPerformanceIndicator'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasName[string]`: Name of the KPI, e.g. 'Road congestion'. Model: [https://saref.etsi.org/saref4city/hasName](https://saref.etsi.org/saref4city/hasName)
- `hasDescription[string]`: Natural-language description of the KPI. Model: [https://saref.etsi.org/saref4city/hasDescription](https://saref.etsi.org/saref4city/hasDescription)
- `hasCalculationPeriod[duration]`: ISO 8601 duration (xsd:duration) over which the KPI is calculated, e.g. 'P1D' for a daily KPI. Model: [https://saref.etsi.org/saref4city/hasCalculationPeriod](https://saref.etsi.org/saref4city/hasCalculationPeriod)
- `isKPIOf[uri]`: The saref:FeatureOfInterest (e.g. a road segment) this KPI is defined for. Inverse of saref4city:hasKPI (declared on saref:FeatureOfInterest, outside the scope of this candidate). Model: [https://saref.etsi.org/saref4city/isKPIOf](https://saref.etsi.org/saref4city/isKPIOf)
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
KeyPerformanceIndicator:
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
      - KeyPerformanceIndicator
      description: NGSI-LD Entity type. It must be equal to 'KeyPerformanceIndicator'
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
      description: Name of the KPI, e.g. 'Road congestion'.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4city/hasName
    hasDescription:
      type: string
      description: Natural-language description of the KPI.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4city/hasDescription
    hasCalculationPeriod:
      type: string
      format: duration
      description: ISO 8601 duration (xsd:duration) over which the KPI is calculated, e.g. 'P1D' for a daily KPI.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4city/hasCalculationPeriod
    isKPIOf:
      type: string
      format: uri
      description: The saref:FeatureOfInterest (e.g. a road segment) this KPI is defined for. Inverse of saref4city:hasKPI (declared on saref:FeatureOfInterest, outside the scope of this candidate).
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/isKPIOf
  type: object
  description: https://saref.etsi.org/saref4city/KeyPerformanceIndicator. A Key Performance Indicator (KPI) is a type of performance measurement; KPIs evaluate the success of an organization or of a particular activity in which it engages (definition taken from FIWARE, http://fiware-datamodels.readthedocs.io/en/latest/KeyPerformanceIndicator/doc/spec/index.html). This class holds the general, reusable definition of a KPI (e.g. 'road congestion'); its individual, timestamped values are represented separately as KeyPerformanceIndicatorAssessment entities, related to this one via s4city:quantifiesKPI.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4CITY,SmartCity,KeyPerformanceIndicator
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/KeyPerformanceIndicator/schema.json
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

#### KeyPerformanceIndicator NGSI-v2 key-values Example

Here is an example of a KeyPerformanceIndicator in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:KeyPerformanceIndicator:RoadCongestion",
  "type": "KeyPerformanceIndicator",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-01-10T09:00:00Z",
  "source": "https://datos.madrid.es",
  "dataProvider": "Ayuntamiento de Madrid",
  "hasName": "Road congestion",
  "hasDescription": "Percentage of road congestion measured on a road segment, derived from aggregated traffic observations.",
  "hasCalculationPeriod": "P1D",
  "isKPIOf": "urn:ngsi-ld:RoadSegment:50"
}
```

</details>

#### KeyPerformanceIndicator NGSI-v2 normalized Example

Here is an example of a KeyPerformanceIndicator in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:KeyPerformanceIndicator:RoadCongestion",
  "type": "KeyPerformanceIndicator",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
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
    "value": "Road congestion"
  },
  "hasDescription": {
    "type": "Text",
    "value": "Percentage of road congestion measured on a road segment, derived from aggregated traffic observations."
  },
  "hasCalculationPeriod": {
    "type": "Text",
    "value": "P1D"
  },
  "isKPIOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:RoadSegment:50"
  }
}
```

</details>

#### KeyPerformanceIndicator NGSI-LD key-values Example

Here is an example of a KeyPerformanceIndicator in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:KeyPerformanceIndicator:RoadCongestion",
  "type": "KeyPerformanceIndicator",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-01-10T09:00:00Z",
  "source": "https://datos.madrid.es",
  "dataProvider": "Ayuntamiento de Madrid",
  "hasName": "Road congestion",
  "hasDescription": "Percentage of road congestion measured on a road segment, derived from aggregated traffic observations.",
  "hasCalculationPeriod": "P1D",
  "isKPIOf": "urn:ngsi-ld:RoadSegment:50",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/KeyPerformanceIndicator/context.jsonld"
  ]
}
```

</details>

#### KeyPerformanceIndicator NGSI-LD normalized Example

Here is an example of a KeyPerformanceIndicator in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:KeyPerformanceIndicator:RoadCongestion",
  "type": "KeyPerformanceIndicator",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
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
    "value": "Road congestion"
  },
  "hasDescription": {
    "type": "Property",
    "value": "Percentage of road congestion measured on a road segment, derived from aggregated traffic observations."
  },
  "hasCalculationPeriod": {
    "type": "Property",
    "value": "P1D"
  },
  "isKPIOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:RoadSegment:50"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/KeyPerformanceIndicator/context.jsonld"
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

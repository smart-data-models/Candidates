<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: TrafficObservation
==========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Observation by a traffic measuring device or a control equipment such as speed cameras or Automatic Number Plate Recognition (ANPR) systems (edinttrafico:TrafficObservation, subclass of sosa:Observation). Follows the same SOSA Observation pattern already used by this candidate's CountingObservation/AccessObservation, plus its own 'validated' property. Formerly excluded as part of an external-ontology traffic branch; now natively defined as of source ontology v0.2.1.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'TrafficObservation'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `madeBySensor[uri]`: The TrafficMeasuringDevice that made this observation (sosa:madeBySensor).
- `featureOfInterest[uri]`: The entity whose quality was observed (sosa:hasFeatureOfInterest).
- `observedProperty[uri]`: The property that was observed (sosa:observedProperty).
- `result[*]`: The simple value of the observation, e.g. a measured speed or vehicle plate match (sosa:hasSimpleResult). The source ontology does not constrain its datatype; left permissive.
- `resultTime[date-time]`: Instant when the observation result was generated (sosa:resultTime). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `phenomenonTime[date-time]`: Instant or interval when the observed situation occurred (sosa:phenomenonTime). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `validated[boolean]`: Whether the observation has been validated or not (edinttrafico:validated).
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
TrafficObservation:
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
      - TrafficObservation
      description: NGSI-LD Entity type. It must be equal to 'TrafficObservation'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    name:
      type: string
      description: Name of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/name
    alternateName:
      type: string
      description: An alternative name for this item.
      x-ngsi:
        type: Property
        model: https://schema.org/alternateName
    description:
      type: string
      description: Description of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/description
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
    seeAlso:
      type: array
      items:
        type: string
        format: uri
      description: list of uri pointing to additional resources about the item.
      x-ngsi:
        type: Property
        model: https://schema.org/URL
    madeBySensor:
      type: string
      format: uri
      description: The TrafficMeasuringDevice that made this observation (sosa:madeBySensor).
      x-ngsi:
        type: Relationship
    featureOfInterest:
      type: string
      format: uri
      description: The entity whose quality was observed (sosa:hasFeatureOfInterest).
      x-ngsi:
        type: Relationship
    observedProperty:
      type: string
      format: uri
      description: The property that was observed (sosa:observedProperty).
      x-ngsi:
        type: Relationship
    result:
      type:
      - string
      - number
      - boolean
      description: The simple value of the observation, e.g. a measured speed or vehicle plate match (sosa:hasSimpleResult). The source ontology does not constrain its datatype; left permissive.
      x-ngsi:
        type: Property
    resultTime:
      type: string
      format: date-time
      description: Instant when the observation result was generated (sosa:resultTime).
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    phenomenonTime:
      type: string
      format: date-time
      description: Instant or interval when the observed situation occurred (sosa:phenomenonTime).
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    validated:
      type: boolean
      description: Whether the observation has been validated or not (edinttrafico:validated).
      x-ngsi:
        type: Property
  type: object
  description: Observation by a traffic measuring device or a control equipment such as speed cameras or Automatic Number Plate Recognition (ANPR) systems (edinttrafico:TrafficObservation, subclass of sosa:Observation). Follows the same SOSA Observation pattern already used by this candidate's CountingObservation/AccessObservation, plus its own 'validated' property. Formerly excluded as part of an external-ontology traffic branch; now natively defined as of source ontology v0.2.1.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure,Traffic
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/TrafficObservation/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-SA-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### TrafficObservation NGSI-v2 key-values Example

Here is an example of a TrafficObservation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficObservation:2026-06-03T091200-RADAR118",
  "type": "TrafficObservation",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-infraestructura",
  "madeBySensor": "urn:ngsi-ld:TrafficMeasuringDevice:RADAR-118",
  "featureOfInterest": "urn:ngsi-ld:StreetSection:M30-12500",
  "result": 78.5,
  "resultTime": "2026-06-03T09:12:00Z",
  "phenomenonTime": "2026-06-03T09:12:00Z",
  "validated": true
}
```

</details>

#### TrafficObservation NGSI-v2 normalized Example

Here is an example of a TrafficObservation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficObservation:2026-06-03T091200-RADAR118",
  "type": "TrafficObservation",
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-infraestructura"
  },
  "madeBySensor": {
    "type": "URL",
    "value": "urn:ngsi-ld:TrafficMeasuringDevice:RADAR-118"
  },
  "featureOfInterest": {
    "type": "URL",
    "value": "urn:ngsi-ld:StreetSection:M30-12500"
  },
  "result": {
    "type": "Number",
    "value": 78.5
  },
  "resultTime": {
    "type": "DateTime",
    "value": "2026-06-03T09:12:00Z"
  },
  "phenomenonTime": {
    "type": "DateTime",
    "value": "2026-06-03T09:12:00Z"
  },
  "validated": {
    "type": "Boolean",
    "value": true
  }
}
```

</details>

#### TrafficObservation NGSI-LD key-values Example

Here is an example of a TrafficObservation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficObservation:2026-06-03T091200-RADAR118",
  "type": "TrafficObservation",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-infraestructura",
  "madeBySensor": "urn:ngsi-ld:TrafficMeasuringDevice:RADAR-118",
  "featureOfInterest": "urn:ngsi-ld:StreetSection:M30-12500",
  "result": 78.5,
  "resultTime": "2026-06-03T09:12:00Z",
  "phenomenonTime": "2026-06-03T09:12:00Z",
  "validated": true,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/TrafficObservation/context.jsonld"
  ]
}
```

</details>

#### TrafficObservation NGSI-LD normalized Example

Here is an example of a TrafficObservation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficObservation:2026-06-03T091200-RADAR118",
  "type": "TrafficObservation",
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-infraestructura"
  },
  "madeBySensor": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TrafficMeasuringDevice:RADAR-118"
  },
  "featureOfInterest": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:StreetSection:M30-12500"
  },
  "result": {
    "type": "Property",
    "value": 78.5
  },
  "resultTime": {
    "type": "Property",
    "value": "2026-06-03T09:12:00Z"
  },
  "phenomenonTime": {
    "type": "Property",
    "value": "2026-06-03T09:12:00Z"
  },
  "validated": {
    "type": "Property",
    "value": true
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/TrafficObservation/context.jsonld"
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

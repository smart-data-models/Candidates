<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: EnvironmentalObservation
================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An observation of an environmental property made by an environmental sensor (edintmed:EnvironmentalObservation, subclass of sosa:Observation).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'EnvironmentalObservation'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `madeBySensor[uri]`: The EnvironmentalSensor that made this observation (sosa:madeBySensor).
- `featureOfInterest[uri]`: The entity or environmental medium whose quality was observed, e.g. Air, Water, Soil (sosa:hasFeatureOfInterest). Kept as an open Relationship to a SKOS concept URI, consistent with this candidate's other Observation entities, even though the source's own FeatureOfInterest scheme is small (13 concepts).
- `observedProperty[uri]`: The environmental property that was observed, e.g. NO2 concentration (sosa:observedProperty). Kept as an open Relationship to a SKOS concept URI; see EnvironmentalSensor.observableProperty for why this isn't a fixed enum.
- `result[number]`: The simple value of the observation (sosa:hasSimpleResult).
- `unitCode[string]`: The unit the result is expressed in, from QUDT's unit vocabulary (qudt:unit), e.g. 'MicroGM-PER-M3'. The source models this as a Relationship to a qudt:Unit resource; kept here as the unit's own code/local name, matching this candidate's simpler numeric-result-plus-unit convention.
- `resultTime[date-time]`: Instant when the observation result was generated (sosa:resultTime). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `phenomenonTime[date-time]`: Instant or interval when the observed situation occurred (sosa:phenomenonTime). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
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
EnvironmentalObservation:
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
      - EnvironmentalObservation
      description: NGSI-LD Entity type. It must be equal to 'EnvironmentalObservation'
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
      description: The EnvironmentalSensor that made this observation (sosa:madeBySensor).
      x-ngsi:
        type: Relationship
    featureOfInterest:
      type: string
      format: uri
      description: The entity or environmental medium whose quality was observed, e.g. Air, Water, Soil (sosa:hasFeatureOfInterest). Kept as an open Relationship to a SKOS concept URI, consistent with this candidate's other Observation entities, even though the source's own FeatureOfInterest scheme is small (13 concepts).
      x-ngsi:
        type: Relationship
    observedProperty:
      type: string
      format: uri
      description: The environmental property that was observed, e.g. NO2 concentration (sosa:observedProperty). Kept as an open Relationship to a SKOS concept URI; see EnvironmentalSensor.observableProperty for why this isn't a fixed enum.
      x-ngsi:
        type: Relationship
    result:
      type: number
      description: The simple value of the observation (sosa:hasSimpleResult).
      x-ngsi:
        type: Property
    unitCode:
      type: string
      description: The unit the result is expressed in, from QUDT's unit vocabulary (qudt:unit), e.g. 'MicroGM-PER-M3'. The source models this as a Relationship to a qudt:Unit resource; kept here as the unit's own code/local name, matching this candidate's simpler numeric-result-plus-unit convention.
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
  type: object
  description: An observation of an environmental property made by an environmental sensor (edintmed:EnvironmentalObservation, subclass of sosa:Observation).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,Environment
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-medio-ambiente/models/EnvironmentalObservation/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### EnvironmentalObservation NGSI-v2 key-values Example

Here is an example of a EnvironmentalObservation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnvironmentalObservation:AQ-001-NO2",
  "type": "EnvironmentalObservation",
  "name": "Observación de NO2",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-calidad-aire",
  "madeBySensor": "urn:ngsi-ld:EnvironmentalSensor:AQS-001",
  "observedProperty": "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NO2Concentration",
  "featureOfInterest": "http://vocab.linkeddata.es/datosabiertos/kos/edint/foi/Air",
  "result": 26.0,
  "unitCode": "MicroGM-PER-M3"
}
```

</details>

#### EnvironmentalObservation NGSI-v2 normalized Example

Here is an example of a EnvironmentalObservation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnvironmentalObservation:AQ-001-NO2",
  "type": "EnvironmentalObservation",
  "name": {
    "type": "Text",
    "value": "Observación de NO2"
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-calidad-aire"
  },
  "madeBySensor": {
    "type": "URL",
    "value": "urn:ngsi-ld:EnvironmentalSensor:AQS-001"
  },
  "observedProperty": {
    "type": "URL",
    "value": "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NO2Concentration"
  },
  "featureOfInterest": {
    "type": "URL",
    "value": "http://vocab.linkeddata.es/datosabiertos/kos/edint/foi/Air"
  },
  "result": {
    "type": "Number",
    "value": 26.0
  },
  "unitCode": {
    "type": "Text",
    "value": "MicroGM-PER-M3"
  }
}
```

</details>

#### EnvironmentalObservation NGSI-LD key-values Example

Here is an example of a EnvironmentalObservation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnvironmentalObservation:AQ-001-NO2",
  "type": "EnvironmentalObservation",
  "name": "Observación de NO2",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-calidad-aire",
  "madeBySensor": "urn:ngsi-ld:EnvironmentalSensor:AQS-001",
  "observedProperty": "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NO2Concentration",
  "featureOfInterest": "http://vocab.linkeddata.es/datosabiertos/kos/edint/foi/Air",
  "result": 26.0,
  "unitCode": "MicroGM-PER-M3",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-medio-ambiente/models/EnvironmentalObservation/context.jsonld"
  ]
}
```

</details>

#### EnvironmentalObservation NGSI-LD normalized Example

Here is an example of a EnvironmentalObservation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnvironmentalObservation:AQ-001-NO2",
  "type": "EnvironmentalObservation",
  "name": {
    "type": "Property",
    "value": "Observación de NO2"
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-calidad-aire"
  },
  "madeBySensor": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:EnvironmentalSensor:AQS-001"
  },
  "observedProperty": {
    "type": "Relationship",
    "object": "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NO2Concentration"
  },
  "featureOfInterest": {
    "type": "Relationship",
    "object": "http://vocab.linkeddata.es/datosabiertos/kos/edint/foi/Air"
  },
  "result": {
    "type": "Property",
    "value": 26.0
  },
  "unitCode": {
    "type": "Property",
    "value": "MicroGM-PER-M3"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-medio-ambiente/models/EnvironmentalObservation/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: EnvironmentalSensor
===========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Device designed to observe and measure physical, chemical, or acoustic properties of the environment (edintmed:EnvironmentalSensor, subclass of sosa:Sensor). This ontology is deliberately generic: domain specializations (air quality, climatology, noise pollution) reuse it as-is, specializing only through the open controlled-vocabulary Relationships below rather than through new subclasses.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'EnvironmentalSensor'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `identifier[string]`: A human-readable code identifying the sensor in the source data (dct:identifier), e.g. 'AQS-001'.
- `isHostedBy[uri]`: The SensorPlatform this sensor is hosted by (sosa:isHostedBy).
- `manufacturer[uri]`: The Organization that manufactured the sensor. Model: [https://schema.org/manufacturer](https://schema.org/manufacturer)
- `hasSensorType[uri]`: The sensor's type, e.g. an air-quality sensor or a weather station sensor (edintmed:hasSensorType). Kept as an open Relationship to a SKOS concept URI rather than a fixed enum: this base ontology's own SensorTypes scheme is deliberately extended by each domain specialization (e.g. edint-ontologia-calidad-aire adds 'AirQualitySensor', a concept that does not exist in this ontology's own kos/sensor-types.ttl).
- `observableProperty[array]`: The environmental propertie(s) this sensor is capable of observing (sosa:observes), e.g. NO2 concentration. Kept open (not enumerated) for the same reason as hasSensorType -- the source's own EnvironmentalProperty/SensorVariables concept scheme has 150+ concepts already and is meant to keep growing per domain specialization.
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
EnvironmentalSensor:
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
      - EnvironmentalSensor
      description: NGSI-LD Entity type. It must be equal to 'EnvironmentalSensor'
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
    identifier:
      type: string
      description: A human-readable code identifying the sensor in the source data (dct:identifier), e.g. 'AQS-001'.
      x-ngsi:
        type: Property
    isHostedBy:
      type: string
      format: uri
      description: The SensorPlatform this sensor is hosted by (sosa:isHostedBy).
      x-ngsi:
        type: Relationship
    manufacturer:
      type: string
      format: uri
      description: The Organization that manufactured the sensor.
      x-ngsi:
        type: Relationship
        model: https://schema.org/manufacturer
    hasSensorType:
      type: string
      format: uri
      description: 'The sensor''s type, e.g. an air-quality sensor or a weather station sensor (edintmed:hasSensorType). Kept as an open Relationship to a SKOS concept URI rather than a fixed enum: this base ontology''s own SensorTypes scheme is deliberately extended by each domain specialization (e.g. edint-ontologia-calidad-aire adds ''AirQualitySensor'', a concept that does not exist in this ontology''s own kos/sensor-types.ttl).'
      x-ngsi:
        type: Relationship
    observableProperty:
      type: array
      items:
        type: string
        format: uri
      description: The environmental propertie(s) this sensor is capable of observing (sosa:observes), e.g. NO2 concentration. Kept open (not enumerated) for the same reason as hasSensorType -- the source's own EnvironmentalProperty/SensorVariables concept scheme has 150+ concepts already and is meant to keep growing per domain specialization.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Device designed to observe and measure physical, chemical, or acoustic properties of the environment (edintmed:EnvironmentalSensor, subclass of sosa:Sensor). This ontology is deliberately generic: domain specializations (air quality, climatology, noise pollution) reuse it as-is, specializing only through the open controlled-vocabulary Relationships below rather than through new subclasses.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,Environment
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-medio-ambiente/models/EnvironmentalSensor/schema.json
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

#### EnvironmentalSensor NGSI-v2 key-values Example

Here is an example of a EnvironmentalSensor in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnvironmentalSensor:AQS-001",
  "type": "EnvironmentalSensor",
  "name": "Air quality sensor 1",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-calidad-aire",
  "identifier": "AQS-001",
  "isHostedBy": "urn:ngsi-ld:SensorPlatform:AQ-001",
  "manufacturer": "urn:ngsi-ld:Organization:AirTech",
  "hasSensorType": "http://vocab.linkeddata.es/datosabiertos/kos/edint/sensortypes/AirQualitySensor",
  "observableProperty": [
    "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NO2Concentration",
    "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NOConcentration",
    "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NOxConcentration"
  ]
}
```

</details>

#### EnvironmentalSensor NGSI-v2 normalized Example

Here is an example of a EnvironmentalSensor in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnvironmentalSensor:AQS-001",
  "type": "EnvironmentalSensor",
  "name": {
    "type": "Text",
    "value": "Air quality sensor 1"
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-calidad-aire"
  },
  "identifier": {
    "type": "Text",
    "value": "AQS-001"
  },
  "isHostedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:SensorPlatform:AQ-001"
  },
  "manufacturer": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:AirTech"
  },
  "hasSensorType": {
    "type": "URL",
    "value": "http://vocab.linkeddata.es/datosabiertos/kos/edint/sensortypes/AirQualitySensor"
  },
  "observableProperty": {
    "type": "URL",
    "value": [
      "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NO2Concentration",
      "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NOConcentration",
      "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NOxConcentration"
    ]
  }
}
```

</details>

#### EnvironmentalSensor NGSI-LD key-values Example

Here is an example of a EnvironmentalSensor in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnvironmentalSensor:AQS-001",
  "type": "EnvironmentalSensor",
  "name": "Air quality sensor 1",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-calidad-aire",
  "identifier": "AQS-001",
  "isHostedBy": "urn:ngsi-ld:SensorPlatform:AQ-001",
  "manufacturer": "urn:ngsi-ld:Organization:AirTech",
  "hasSensorType": "http://vocab.linkeddata.es/datosabiertos/kos/edint/sensortypes/AirQualitySensor",
  "observableProperty": [
    "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NO2Concentration",
    "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NOConcentration",
    "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NOxConcentration"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-medio-ambiente/models/EnvironmentalSensor/context.jsonld"
  ]
}
```

</details>

#### EnvironmentalSensor NGSI-LD normalized Example

Here is an example of a EnvironmentalSensor in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnvironmentalSensor:AQS-001",
  "type": "EnvironmentalSensor",
  "name": {
    "type": "Property",
    "value": "Air quality sensor 1"
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-calidad-aire"
  },
  "identifier": {
    "type": "Property",
    "value": "AQS-001"
  },
  "isHostedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:SensorPlatform:AQ-001"
  },
  "manufacturer": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:AirTech"
  },
  "hasSensorType": {
    "type": "Relationship",
    "object": "http://vocab.linkeddata.es/datosabiertos/kos/edint/sensortypes/AirQualitySensor"
  },
  "observableProperty": {
    "type": "Relationship",
    "object": [
      "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NO2Concentration",
      "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NOConcentration",
      "http://vocab.linkeddata.es/datosabiertos/kos/edint/variables/NOxConcentration"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-medio-ambiente/models/EnvironmentalSensor/context.jsonld"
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

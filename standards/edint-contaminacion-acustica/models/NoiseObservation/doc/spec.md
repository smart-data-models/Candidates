<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: NoiseObservation
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An observation of a noise property made by a noise sensor (edintacus:NoiseObservation, subclass of edint-medio-ambiente's EnvironmentalObservation). Small domain extension adding acoustic-measurement-specific properties on top of the base EnvironmentalObservation pattern.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'NoiseObservation'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `identifier[string]`: A human-readable code shared by all values calculated for the same measurement session (dct:identifier).
- `madeBySensor[uri]`: The EnvironmentalSensor (noise sensor) that made this observation (sosa:madeBySensor). Inherited from EnvironmentalObservation.
- `featureOfInterest[uri]`: The environmental medium observed, e.g. the acoustic environment (sosa:hasFeatureOfInterest). Inherited from EnvironmentalObservation.
- `result[number]`: The simple value of the observation, typically a sound pressure level (sosa:hasSimpleResult). Inherited from EnvironmentalObservation.
- `unitCode[string]`: The unit the result is expressed in, e.g. 'DeciB'. Inherited from EnvironmentalObservation.
- `resultTime[date-time]`: Instant when the observation result was generated (sosa:resultTime). Inherited from EnvironmentalObservation. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `phenomenonTime[date-time]`: Instant or interval when the observed situation occurred (sosa:phenomenonTime). Inherited from EnvironmentalObservation. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `noiseReferenceInterval[string]`: The measurement period this noise observation refers to (edintacus:noiseReferenceInterval).
- `noisePonderation[string]`: The frequency weighting applied to the noise measurement, per ISO 1996 (edintacus:noisePonderation).
- `noiseEmitterPredominantType[string]`: The predominant type of noise emitter for this observation (edintacus:noiseEmitterPredominantType).
- `noiseRateType[string]`: The type of level statistic for the noise pressure level -- maximum, minimum, or a percentile (P01/P10/P50/P90/P99), from the source's own numeric concept notations '01'/'10'/'50'/'90'/'99' (edintacus:noiseRateType).
- `noiseTimeConstantType[string]`: The time constant used for the noise measurement, per IEC 61672 (edintacus:noiseTimeConstantType).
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
NoiseObservation:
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
      - NoiseObservation
      description: NGSI-LD Entity type. It must be equal to 'NoiseObservation'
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
      description: A human-readable code shared by all values calculated for the same measurement session (dct:identifier).
      x-ngsi:
        type: Property
    madeBySensor:
      type: string
      format: uri
      description: The EnvironmentalSensor (noise sensor) that made this observation (sosa:madeBySensor). Inherited from EnvironmentalObservation.
      x-ngsi:
        type: Relationship
    featureOfInterest:
      type: string
      format: uri
      description: The environmental medium observed, e.g. the acoustic environment (sosa:hasFeatureOfInterest). Inherited from EnvironmentalObservation.
      x-ngsi:
        type: Relationship
    result:
      type: number
      description: The simple value of the observation, typically a sound pressure level (sosa:hasSimpleResult). Inherited from EnvironmentalObservation.
      x-ngsi:
        type: Property
    unitCode:
      type: string
      description: The unit the result is expressed in, e.g. 'DeciB'. Inherited from EnvironmentalObservation.
      x-ngsi:
        type: Property
    resultTime:
      type: string
      format: date-time
      description: Instant when the observation result was generated (sosa:resultTime). Inherited from EnvironmentalObservation.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    phenomenonTime:
      type: string
      format: date-time
      description: Instant or interval when the observed situation occurred (sosa:phenomenonTime). Inherited from EnvironmentalObservation.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    noiseReferenceInterval:
      type: string
      enum:
      - EquivalentLevel
      - Day_evening_night
      - Day
      - Evening
      - Night
      - PeakLevel
      description: The measurement period this noise observation refers to (edintacus:noiseReferenceInterval).
      x-ngsi:
        type: Property
    noisePonderation:
      type: string
      enum:
      - A
      - C
      description: The frequency weighting applied to the noise measurement, per ISO 1996 (edintacus:noisePonderation).
      x-ngsi:
        type: Property
    noiseEmitterPredominantType:
      type: string
      enum:
      - motorvehicle
      - train
      - aircraft
      - transportationindustry
      - railwayindustry
      - airportinfrastructure
      - machineryandequipment
      - constructionsite
      - industrialactivity
      - commercialactivity
      - sportandleisureactivity
      - portinfrastructure
      description: The predominant type of noise emitter for this observation (edintacus:noiseEmitterPredominantType).
      x-ngsi:
        type: Property
    noiseRateType:
      type: string
      enum:
      - Max
      - Min
      - P01
      - P10
      - P50
      - P90
      - P99
      description: The type of level statistic for the noise pressure level -- maximum, minimum, or a percentile (P01/P10/P50/P90/P99), from the source's own numeric concept notations '01'/'10'/'50'/'90'/'99' (edintacus:noiseRateType).
      x-ngsi:
        type: Property
    noiseTimeConstantType:
      type: string
      enum:
      - Slow
      - Fast
      - Impulse
      description: The time constant used for the noise measurement, per IEC 61672 (edintacus:noiseTimeConstantType).
      x-ngsi:
        type: Property
  type: object
  description: An observation of a noise property made by a noise sensor (edintacus:NoiseObservation, subclass of edint-medio-ambiente's EnvironmentalObservation). Small domain extension adding acoustic-measurement-specific properties on top of the base EnvironmentalObservation pattern.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,Environment
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-contaminacion-acustica/models/NoiseObservation/schema.json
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

#### NoiseObservation NGSI-v2 key-values Example

Here is an example of a NoiseObservation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NoiseObservation:LAeq-001-2026-03-18T08",
  "type": "NoiseObservation",
  "name": "A-weighting equivalent noise pressure level - 18/03/2026 08:00",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-contaminacion-acustica",
  "identifier": "Medicion_001",
  "madeBySensor": "urn:ngsi-ld:EnvironmentalSensor:NOISE-001",
  "featureOfInterest": "http://vocab.linkeddata.es/datosabiertos/kos/edint/foi/AcousticEnvironment",
  "result": 57.4,
  "unitCode": "DeciB",
  "resultTime": "2026-03-18T08:00:00+01:00",
  "noiseReferenceInterval": "EquivalentLevel",
  "noisePonderation": "A",
  "noiseEmitterPredominantType": "motorvehicle"
}
```

</details>

#### NoiseObservation NGSI-v2 normalized Example

Here is an example of a NoiseObservation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NoiseObservation:LAeq-001-2026-03-18T08",
  "type": "NoiseObservation",
  "name": {
    "type": "Text",
    "value": "A-weighting equivalent noise pressure level - 18/03/2026 08:00"
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-contaminacion-acustica"
  },
  "identifier": {
    "type": "Text",
    "value": "Medicion_001"
  },
  "madeBySensor": {
    "type": "URL",
    "value": "urn:ngsi-ld:EnvironmentalSensor:NOISE-001"
  },
  "featureOfInterest": {
    "type": "URL",
    "value": "http://vocab.linkeddata.es/datosabiertos/kos/edint/foi/AcousticEnvironment"
  },
  "result": {
    "type": "Number",
    "value": 57.4
  },
  "unitCode": {
    "type": "Text",
    "value": "DeciB"
  },
  "resultTime": {
    "type": "DateTime",
    "value": "2026-03-18T08:00:00+01:00"
  },
  "noiseReferenceInterval": {
    "type": "Text",
    "value": "EquivalentLevel"
  },
  "noisePonderation": {
    "type": "Text",
    "value": "A"
  },
  "noiseEmitterPredominantType": {
    "type": "Text",
    "value": "motorvehicle"
  }
}
```

</details>

#### NoiseObservation NGSI-LD key-values Example

Here is an example of a NoiseObservation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NoiseObservation:LAeq-001-2026-03-18T08",
  "type": "NoiseObservation",
  "name": "A-weighting equivalent noise pressure level - 18/03/2026 08:00",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-contaminacion-acustica",
  "identifier": "Medicion_001",
  "madeBySensor": "urn:ngsi-ld:EnvironmentalSensor:NOISE-001",
  "featureOfInterest": "http://vocab.linkeddata.es/datosabiertos/kos/edint/foi/AcousticEnvironment",
  "result": 57.4,
  "unitCode": "DeciB",
  "resultTime": "2026-03-18T08:00:00+01:00",
  "noiseReferenceInterval": "EquivalentLevel",
  "noisePonderation": "A",
  "noiseEmitterPredominantType": "motorvehicle",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-contaminacion-acustica/models/NoiseObservation/context.jsonld"
  ]
}
```

</details>

#### NoiseObservation NGSI-LD normalized Example

Here is an example of a NoiseObservation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NoiseObservation:LAeq-001-2026-03-18T08",
  "type": "NoiseObservation",
  "name": {
    "type": "Property",
    "value": "A-weighting equivalent noise pressure level - 18/03/2026 08:00"
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-contaminacion-acustica"
  },
  "identifier": {
    "type": "Property",
    "value": "Medicion_001"
  },
  "madeBySensor": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:EnvironmentalSensor:NOISE-001"
  },
  "featureOfInterest": {
    "type": "Relationship",
    "object": "http://vocab.linkeddata.es/datosabiertos/kos/edint/foi/AcousticEnvironment"
  },
  "result": {
    "type": "Property",
    "value": 57.4
  },
  "unitCode": {
    "type": "Property",
    "value": "DeciB"
  },
  "resultTime": {
    "type": "Property",
    "value": "2026-03-18T08:00:00+01:00"
  },
  "noiseReferenceInterval": {
    "type": "Property",
    "value": "EquivalentLevel"
  },
  "noisePonderation": {
    "type": "Property",
    "value": "A"
  },
  "noiseEmitterPredominantType": {
    "type": "Property",
    "value": "motorvehicle"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-contaminacion-acustica/models/NoiseObservation/context.jsonld"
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

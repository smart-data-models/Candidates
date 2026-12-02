<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: WeatherStation
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4agri/WeatherStation. A sensor or system that measures weather conditions. Dual subclass of ssn:System and saref:Sensor (W3C SSN / SAREF core, not modeled here); as a ssn:System it can itself compose sub-sensors (ssn:hasSubSystem), and as a saref:Sensor it can directly report observations. Inherited vocabulary from both parent classes is documented here rather than repeated structurally, per the Gaia-X inheritance-flattening precedent. Convenience numeric attributes are exposed for the weather-related s4agri:Property named individuals a weather station typically aggregates (ETSI TS 103 410-6 clause 4.2.6): s4agri:AirTemperature, s4agri:AmbientHumidity and s4agri:Precipitation.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'WeatherStation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: The physical location of the weather station.
- `hasSubSystem[array]`: ssn:hasSubSystem (inverse: ssn:deployedOnPlatform/hasSubSystem context). The sub-sensors (e.g. a Pluviometer, a Thermometer) composing this weather station.
- `airTemperature[number]`: Last value observed for the s4agri:AirTemperature named individual ('the degree or intensity of heat present in the air'), in degrees Celsius. IRI: https://saref.etsi.org/saref4agri/AirTemperature.
- `ambientHumidity[number]`: Last value observed for the s4agri:AmbientHumidity named individual ('the amount of water vapour in the air'), in percent relative humidity. IRI: https://saref.etsi.org/saref4agri/AmbientHumidity.
- `precipitation[number]`: Last value observed for the s4agri:Precipitation named individual ('the amount of water falling in the soil by natural process, e.g. rain'), in millimetres. IRI: https://saref.etsi.org/saref4agri/Precipitation.
- `dateObserved[date-time]`: The date and time these measurements were made.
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
WeatherStation:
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
      - WeatherStation
      description: NGSI-LD Entity type. It must be equal to 'WeatherStation'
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
    location:
      type: object
      description: The physical location of the weather station.
      x-ngsi:
        type: GeoProperty
    hasSubSystem:
      type: array
      items:
        type: string
        format: uri
      description: 'ssn:hasSubSystem (inverse: ssn:deployedOnPlatform/hasSubSystem context). The sub-sensors (e.g. a Pluviometer, a Thermometer) composing this weather station.'
      x-ngsi:
        type: Relationship
    airTemperature:
      type: number
      description: 'Last value observed for the s4agri:AirTemperature named individual (''the degree or intensity of heat present in the air''), in degrees Celsius. IRI: https://saref.etsi.org/saref4agri/AirTemperature.'
      x-ngsi:
        type: Property
    ambientHumidity:
      type: number
      description: 'Last value observed for the s4agri:AmbientHumidity named individual (''the amount of water vapour in the air''), in percent relative humidity. IRI: https://saref.etsi.org/saref4agri/AmbientHumidity.'
      x-ngsi:
        type: Property
    precipitation:
      type: number
      description: 'Last value observed for the s4agri:Precipitation named individual (''the amount of water falling in the soil by natural process, e.g. rain''), in millimetres. IRI: https://saref.etsi.org/saref4agri/Precipitation.'
      x-ngsi:
        type: Property
    dateObserved:
      type: string
      format: date-time
      description: The date and time these measurements were made.
      x-ngsi:
        type: Property
  type: object
  description: 'https://saref.etsi.org/saref4agri/WeatherStation. A sensor or system that measures weather conditions. Dual subclass of ssn:System and saref:Sensor (W3C SSN / SAREF core, not modeled here); as a ssn:System it can itself compose sub-sensors (ssn:hasSubSystem), and as a saref:Sensor it can directly report observations. Inherited vocabulary from both parent classes is documented here rather than repeated structurally, per the Gaia-X inheritance-flattening precedent. Convenience numeric attributes are exposed for the weather-related s4agri:Property named individuals a weather station typically aggregates (ETSI TS 103 410-6 clause 4.2.6): s4agri:AirTemperature, s4agri:AmbientHumidity and s4agri:Precipitation.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AGRI,Agriculture,SmartIrrigation,Sensor,System
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/WeatherStation/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### WeatherStation NGSI-v2 key-values Example

Here is an example of a WeatherStation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WeatherStation:ArvalisLand07",
  "type": "WeatherStation",
  "dateCreated": "2016-01-01T00:00:00Z",
  "dateModified": "2016-06-14T00:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Arvalis",
  "location": {
    "type": "Point",
    "coordinates": [1.9039, 47.9025]
  },
  "hasSubSystem": [
    "urn:ngsi-ld:Pluviometer:ArvalisLand07Plu01"
  ],
  "airTemperature": 18.5,
  "ambientHumidity": 62.0,
  "precipitation": 3.2,
  "dateObserved": "2016-06-14T00:00:00Z"
}
```

</details>

#### WeatherStation NGSI-v2 normalized Example

Here is an example of a WeatherStation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WeatherStation:ArvalisLand07",
  "type": "WeatherStation",
  "dateCreated": {
    "type": "DateTime",
    "value": "2016-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2016-06-14T00:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Arvalis"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        1.9039,
        47.9025
      ]
    }
  },
  "hasSubSystem": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Pluviometer:ArvalisLand07Plu01"
    ]
  },
  "airTemperature": {
    "type": "Number",
    "value": 18.5
  },
  "ambientHumidity": {
    "type": "Number",
    "value": 62.0
  },
  "precipitation": {
    "type": "Number",
    "value": 3.2
  },
  "dateObserved": {
    "type": "DateTime",
    "value": "2016-06-14T00:00:00Z"
  }
}
```

</details>

#### WeatherStation NGSI-LD key-values Example

Here is an example of a WeatherStation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WeatherStation:ArvalisLand07",
  "type": "WeatherStation",
  "dateCreated": "2016-01-01T00:00:00Z",
  "dateModified": "2016-06-14T00:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Arvalis",
  "location": {
    "type": "Point",
    "coordinates": [
      1.9039,
      47.9025
    ]
  },
  "hasSubSystem": [
    "urn:ngsi-ld:Pluviometer:ArvalisLand07Plu01"
  ],
  "airTemperature": 18.5,
  "ambientHumidity": 62.0,
  "precipitation": 3.2,
  "dateObserved": "2016-06-14T00:00:00Z",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/WeatherStation/context.jsonld"
  ]
}
```

</details>

#### WeatherStation NGSI-LD normalized Example

Here is an example of a WeatherStation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WeatherStation:ArvalisLand07",
  "type": "WeatherStation",
  "dateCreated": {
    "type": "Property",
    "value": "2016-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2016-06-14T00:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Arvalis"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        1.9039,
        47.9025
      ]
    }
  },
  "hasSubSystem": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Pluviometer:ArvalisLand07Plu01"
    ]
  },
  "airTemperature": {
    "type": "Property",
    "value": 18.5
  },
  "ambientHumidity": {
    "type": "Property",
    "value": 62.0
  },
  "precipitation": {
    "type": "Property",
    "value": 3.2
  },
  "dateObserved": {
    "type": "Property",
    "value": "2016-06-14T00:00:00Z"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/WeatherStation/context.jsonld"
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

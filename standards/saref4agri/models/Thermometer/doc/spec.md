<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Thermometer
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4agri/Thermometer. A class to describe a sensor that measures temperature. Subclass of saref:Sensor (SAREF core class, not modeled here); inherited saref:Sensor vocabulary is documented here rather than repeated structurally, per the Gaia-X inheritance-flattening precedent. SAREF4AGRI defines two specializations of saref:Temperature relevant to this sensor (skos:broader, ETSI TS 103 410-6 clause 4.2.6, Figure 3): s4agri:AirTemperature and s4agri:SoilTemperature.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Thermometer'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `observes[string]`: Property/Relationship. saref:observes. Which of the two s4agri:Property named individuals (both skos:broader of saref:Temperature) this thermometer measures: s4agri:AirTemperature ('the degree or intensity of heat present in the air') or s4agri:SoilTemperature ('the degree or intensity of heat present in the soil').
- `hasFeatureOfInterest[uri]`: saref:hasFeatureOfInterest. The entity (e.g. an Animal, a Soil, a Parcel) this temperature measurement is about.
- `value[number]`: saref:hasValue. The last temperature measurement reported by the sensor.
- `unitCode[string]`: saref:isMeasuredIn. The unit of measure for 'value' (e.g. 'CEL' degree Celsius).
- `dateObserved[date-time]`: The date and time this measurement was made.
- `isSubSystemOf[uri]`: ssn:hasSubSystem (inverse). The System (e.g. a WeatherStation) this sensor is a component/subsystem of, if any.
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
Thermometer:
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
      - Thermometer
      description: NGSI-LD Entity type. It must be equal to 'Thermometer'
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
    observes:
      type: string
      enum:
      - AirTemperature
      - SoilTemperature
      description: 'Property/Relationship. saref:observes. Which of the two s4agri:Property named individuals (both skos:broader of saref:Temperature) this thermometer measures: s4agri:AirTemperature (''the degree or intensity of heat present in the air'') or s4agri:SoilTemperature (''the degree or intensity of heat present in the soil'').'
    hasFeatureOfInterest:
      type: string
      format: uri
      description: saref:hasFeatureOfInterest. The entity (e.g. an Animal, a Soil, a Parcel) this temperature measurement is about.
      x-ngsi:
        type: Relationship
    value:
      type: number
      description: saref:hasValue. The last temperature measurement reported by the sensor.
      x-ngsi:
        type: Property
    unitCode:
      type: string
      description: saref:isMeasuredIn. The unit of measure for 'value' (e.g. 'CEL' degree Celsius).
      x-ngsi:
        type: Property
    dateObserved:
      type: string
      format: date-time
      description: The date and time this measurement was made.
      x-ngsi:
        type: Property
    isSubSystemOf:
      type: string
      format: uri
      description: ssn:hasSubSystem (inverse). The System (e.g. a WeatherStation) this sensor is a component/subsystem of, if any.
      x-ngsi:
        type: Relationship
  type: object
  description: 'https://saref.etsi.org/saref4agri/Thermometer. A class to describe a sensor that measures temperature. Subclass of saref:Sensor (SAREF core class, not modeled here); inherited saref:Sensor vocabulary is documented here rather than repeated structurally, per the Gaia-X inheritance-flattening precedent. SAREF4AGRI defines two specializations of saref:Temperature relevant to this sensor (skos:broader, ETSI TS 103 410-6 clause 4.2.6, Figure 3): s4agri:AirTemperature and s4agri:SoilTemperature.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AGRI,Agriculture,Sensor
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Thermometer/schema.json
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

#### Thermometer NGSI-v2 key-values Example

Here is an example of a Thermometer in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Thermometer:ParcelNorthSoilTherm01",
  "type": "Thermometer",
  "dateCreated": "2016-01-01T00:00:00Z",
  "dateModified": "2016-06-14T00:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Arvalis",
  "observes": "SoilTemperature",
  "hasFeatureOfInterest": "urn:ngsi-ld:Soil:ParcelNorthTopsoil",
  "value": 16.8,
  "unitCode": "CEL",
  "dateObserved": "2016-06-14T00:00:00Z"
}
```

</details>

#### Thermometer NGSI-v2 normalized Example

Here is an example of a Thermometer in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Thermometer:ParcelNorthSoilTherm01",
  "type": "Thermometer",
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
  "observes": {
    "type": "Text",
    "value": "SoilTemperature"
  },
  "hasFeatureOfInterest": {
    "type": "URL",
    "value": "urn:ngsi-ld:Soil:ParcelNorthTopsoil"
  },
  "value": {
    "type": "Number",
    "value": 16.8
  },
  "unitCode": {
    "type": "Text",
    "value": "CEL"
  },
  "dateObserved": {
    "type": "DateTime",
    "value": "2016-06-14T00:00:00Z"
  }
}
```

</details>

#### Thermometer NGSI-LD key-values Example

Here is an example of a Thermometer in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Thermometer:ParcelNorthSoilTherm01",
  "type": "Thermometer",
  "dateCreated": "2016-01-01T00:00:00Z",
  "dateModified": "2016-06-14T00:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Arvalis",
  "observes": "SoilTemperature",
  "hasFeatureOfInterest": "urn:ngsi-ld:Soil:ParcelNorthTopsoil",
  "value": 16.8,
  "unitCode": "CEL",
  "dateObserved": "2016-06-14T00:00:00Z",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Thermometer/context.jsonld"
  ]
}
```

</details>

#### Thermometer NGSI-LD normalized Example

Here is an example of a Thermometer in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Thermometer:ParcelNorthSoilTherm01",
  "type": "Thermometer",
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
  "observes": {
    "type": "Property",
    "value": "SoilTemperature"
  },
  "hasFeatureOfInterest": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Soil:ParcelNorthTopsoil"
  },
  "value": {
    "type": "Property",
    "value": 16.8
  },
  "unitCode": {
    "type": "Property",
    "value": "CEL"
  },
  "dateObserved": {
    "type": "Property",
    "value": "2016-06-14T00:00:00Z"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Thermometer/context.jsonld"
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

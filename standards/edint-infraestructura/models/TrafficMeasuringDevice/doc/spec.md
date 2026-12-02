<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: TrafficMeasuringDevice
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Traffic measuring device, a type of traffic equipment which performs measurements, e.g. a speed radar or an Automatic Number Plate Recognition (ANPR) system (edinttrafico:TrafficMeasuringDevice, subclass of sosa:Sensor, edinttrafico:TrafficEquipment and geosparql:Feature). Combines TrafficEquipment's own properties (monitors, trafficEquipmentType, numDirections, urban) with Sensor's (observableProperty) and its own (manufacturer, inService, measurementFrequency). Formerly excluded as part of an external-ontology traffic branch; now natively defined as of source ontology v0.2.1.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'TrafficMeasuringDevice'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `location[object]`: Geojson reference to the item. Point providing the geographical position of the entity.
  - `type[string]`
  - `coordinates[array]`: Coordinates of the Point, in WGS84 [longitude, latitude] order.
- `monitors[array]`: The StreetSection(s) this equipment monitors (edinttrafico:monitors).
- `trafficEquipmentType[uri]`: Type of traffic equipment (control equipment or measuring device). The source ontology does not publish a controlled vocabulary for this yet; kept as a generic Relationship.
- `numDirections[integer]`: Number of directions of traffic (edinttrafico:numDirections).
- `urban[boolean]`: Whether the equipment is in an urban setting or not (edinttrafico:urban).
- `observableProperty[uri]`: The property this device is capable of detecting (SOSA sosa:observes, inherited via edinttrafico:TrafficMeasuringDevice's Sensor parent). The source ontology does not enumerate specific TrafficProperty instances; kept as a generic Relationship.
- `manufacturer[uri]`: The Organization that manufactured the device. Model: [https://schema.org/manufacturer](https://schema.org/manufacturer)
- `inService[boolean]`: Whether the device is currently working/in service or not (edinttrafico:inService).
- `measurementFrequency[string]`: The measurement frequency of the device (edinttrafico:measurementFrequency). The source ontology does not constrain the format (e.g. an ISO 8601 duration or free text).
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
TrafficMeasuringDevice:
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
      - TrafficMeasuringDevice
      description: NGSI-LD Entity type. It must be equal to 'TrafficMeasuringDevice'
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
    location:
      type: object
      description: Geojson reference to the item. Point providing the geographical position of the entity.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          minItems: 2
          items:
            type: number
          description: Coordinates of the Point, in WGS84 [longitude, latitude] order.
          x-ngsi:
            type: Property
      required:
      - type
      - coordinates
    monitors:
      type: array
      items:
        type: string
        format: uri
      description: The StreetSection(s) this equipment monitors (edinttrafico:monitors).
      x-ngsi:
        type: Relationship
    trafficEquipmentType:
      type: string
      format: uri
      description: Type of traffic equipment (control equipment or measuring device). The source ontology does not publish a controlled vocabulary for this yet; kept as a generic Relationship.
      x-ngsi:
        type: Relationship
    numDirections:
      type: integer
      description: Number of directions of traffic (edinttrafico:numDirections).
      x-ngsi:
        type: Property
    urban:
      type: boolean
      description: Whether the equipment is in an urban setting or not (edinttrafico:urban).
      x-ngsi:
        type: Property
    observableProperty:
      type: string
      format: uri
      description: The property this device is capable of detecting (SOSA sosa:observes, inherited via edinttrafico:TrafficMeasuringDevice's Sensor parent). The source ontology does not enumerate specific TrafficProperty instances; kept as a generic Relationship.
      x-ngsi:
        type: Relationship
    manufacturer:
      type: string
      format: uri
      description: The Organization that manufactured the device.
      x-ngsi:
        type: Relationship
        model: https://schema.org/manufacturer
    inService:
      type: boolean
      description: Whether the device is currently working/in service or not (edinttrafico:inService).
      x-ngsi:
        type: Property
    measurementFrequency:
      type: string
      description: The measurement frequency of the device (edinttrafico:measurementFrequency). The source ontology does not constrain the format (e.g. an ISO 8601 duration or free text).
      x-ngsi:
        type: Property
  type: object
  description: Traffic measuring device, a type of traffic equipment which performs measurements, e.g. a speed radar or an Automatic Number Plate Recognition (ANPR) system (edinttrafico:TrafficMeasuringDevice, subclass of sosa:Sensor, edinttrafico:TrafficEquipment and geosparql:Feature). Combines TrafficEquipment's own properties (monitors, trafficEquipmentType, numDirections, urban) with Sensor's (observableProperty) and its own (manufacturer, inService, measurementFrequency). Formerly excluded as part of an external-ontology traffic branch; now natively defined as of source ontology v0.2.1.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure,Traffic
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/TrafficMeasuringDevice/schema.json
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

#### TrafficMeasuringDevice NGSI-v2 key-values Example

Here is an example of a TrafficMeasuringDevice in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficMeasuringDevice:RADAR-118",
  "type": "TrafficMeasuringDevice",
  "name": "Radar de velocidad - M-30 pk 4.2",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-infraestructura",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.6721,
      40.4283
    ]
  },
  "monitors": [
    "urn:ngsi-ld:StreetSection:M30-12500"
  ],
  "urban": true,
  "manufacturer": "urn:ngsi-ld:Organization:10047540",
  "inService": true,
  "measurementFrequency": "PT1M"
}
```

</details>

#### TrafficMeasuringDevice NGSI-v2 normalized Example

Here is an example of a TrafficMeasuringDevice in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficMeasuringDevice:RADAR-118",
  "type": "TrafficMeasuringDevice",
  "name": {
    "type": "Text",
    "value": "Radar de velocidad - M-30 pk 4.2"
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-infraestructura"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.6721,
        40.4283
      ]
    }
  },
  "monitors": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:StreetSection:M30-12500"
    ]
  },
  "urban": {
    "type": "Boolean",
    "value": true
  },
  "manufacturer": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:10047540"
  },
  "inService": {
    "type": "Boolean",
    "value": true
  },
  "measurementFrequency": {
    "type": "Text",
    "value": "PT1M"
  }
}
```

</details>

#### TrafficMeasuringDevice NGSI-LD key-values Example

Here is an example of a TrafficMeasuringDevice in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficMeasuringDevice:RADAR-118",
  "type": "TrafficMeasuringDevice",
  "name": "Radar de velocidad - M-30 pk 4.2",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-infraestructura",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.6721,
      40.4283
    ]
  },
  "monitors": [
    "urn:ngsi-ld:StreetSection:M30-12500"
  ],
  "urban": true,
  "manufacturer": "urn:ngsi-ld:Organization:10047540",
  "inService": true,
  "measurementFrequency": "PT1M",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/TrafficMeasuringDevice/context.jsonld"
  ]
}
```

</details>

#### TrafficMeasuringDevice NGSI-LD normalized Example

Here is an example of a TrafficMeasuringDevice in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficMeasuringDevice:RADAR-118",
  "type": "TrafficMeasuringDevice",
  "name": {
    "type": "Property",
    "value": "Radar de velocidad - M-30 pk 4.2"
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-infraestructura"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.6721,
        40.4283
      ]
    }
  },
  "monitors": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:StreetSection:M30-12500"
    ]
  },
  "urban": {
    "type": "Property",
    "value": true
  },
  "manufacturer": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:10047540"
  },
  "inService": {
    "type": "Property",
    "value": true
  },
  "measurementFrequency": {
    "type": "Property",
    "value": "PT1M"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/TrafficMeasuringDevice/context.jsonld"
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

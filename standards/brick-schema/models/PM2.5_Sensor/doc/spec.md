<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PM2.5_Sensor
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Measures the concentration of PM2.5 (fine particulate matter, &lt;=2.5 micrometers) in air. A dedicated schema for this specific Brick Point leaf class (brick:PM2.5_Sensor, hierarchy: Particulate_Matter_Sensor -&gt; Sensor -&gt; Point), alongside the generic Point entity this candidate also publishes. hasQuantity and hasSubstance are fixed (const) here because they are definitional for this exact class, not a per-instance choice.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PM2.5_Sensor'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Human-readable label (rdfs:label in the source). Model: [https://schema.org/name](https://schema.org/name)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `isPointOf[uri]`: The Equipment or Location this point belongs to (brick:isPointOf). May be absent when the relationship is only asserted from the Equipment side (brick:hasPoint) and left for a reasoner to materialize the inverse -- real in the source data (see the thermostat's Zone_Air_Temperature_Sensor).
- `hasUnit[uri]`: The unit of measurement, as a QUDT unit concept URI (brick:hasUnit). Not fixed at the class level -- different deployments of the same sensor type may report in different units.
- `hasQuantity[uri]`: Concentration of PM2.5 particulate matter (brick:PM2.5_Concentration). Fixed for this class.
- `hasSubstance[uri]`: Air (brick:Air). Fixed for this class.
- `hasAssociatedTag[array]`: Brick's tag-based classification for this class (brick:hasAssociatedTag). The tags declared on this class in the source ontology are: Matter, PM2.5, Particulate, Point, Sensor.
- `aggregate[object]`: How the point's raw data is reduced before storage (brick:aggregate).
  - `aggregationFunction[string]`: E.g. 'mean' (brick:aggregationFunction), constrained to exactly these 7 values per the source ontology's bsh:AggregationShape SHACL definition.
  - `aggregationInterval[string]`: ISO 8601 duration, e.g. 'PT5M' (brick:aggregationInterval).
- `resolution[object]`: The smallest change in value the point's sensor can distinguish (brick:resolution).
  - `value[number]`: The resolution value (brick:value).
- `hasExternalReference[object]`: A pointer to where this point's actual time-series data is stored (ref:hasExternalReference).
  - `hasTimeseriesId[string]`: Opaque identifier of the timeseries (ref:hasTimeseriesId).
  - `storedAt[string]`: Connection string / location of the timeseries store (ref:storedAt).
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
PM2.5_Sensor:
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
      - PM2.5_Sensor
      description: NGSI-LD Entity type. It must be equal to 'PM2.5_Sensor'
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
    name:
      type: string
      description: Human-readable label (rdfs:label in the source).
      x-ngsi:
        type: Property
        model: https://schema.org/name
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
    isPointOf:
      type: string
      format: uri
      description: The Equipment or Location this point belongs to (brick:isPointOf). May be absent when the relationship is only asserted from the Equipment side (brick:hasPoint) and left for a reasoner to materialize the inverse -- real in the source data (see the thermostat's Zone_Air_Temperature_Sensor).
      x-ngsi:
        type: Relationship
    hasUnit:
      type: string
      format: uri
      description: The unit of measurement, as a QUDT unit concept URI (brick:hasUnit). Not fixed at the class level -- different deployments of the same sensor type may report in different units.
      x-ngsi:
        type: Relationship
    hasQuantity:
      type: string
      format: uri
      const: https://brickschema.org/schema/Brick#PM2.5_Concentration
      description: Concentration of PM2.5 particulate matter (brick:PM2.5_Concentration). Fixed for this class.
      x-ngsi:
        type: Relationship
    hasSubstance:
      type: string
      format: uri
      const: https://brickschema.org/schema/Brick#Air
      description: Air (brick:Air). Fixed for this class.
      x-ngsi:
        type: Relationship
    hasAssociatedTag:
      type: array
      items:
        type: string
        format: uri
      description: 'Brick''s tag-based classification for this class (brick:hasAssociatedTag). The tags declared on this class in the source ontology are: Matter, PM2.5, Particulate, Point, Sensor.'
      x-ngsi:
        type: Relationship
    aggregate:
      type: object
      description: How the point's raw data is reduced before storage (brick:aggregate).
      x-ngsi:
        type: Property
      properties:
        aggregationFunction:
          type: string
          description: E.g. 'mean' (brick:aggregationFunction), constrained to exactly these 7 values per the source ontology's bsh:AggregationShape SHACL definition.
          x-ngsi:
            type: Property
          enum:
          - max
          - min
          - count
          - mean
          - sum
          - median
          - mode
        aggregationInterval:
          type: string
          description: ISO 8601 duration, e.g. 'PT5M' (brick:aggregationInterval).
          x-ngsi:
            type: Property
    resolution:
      type: object
      description: The smallest change in value the point's sensor can distinguish (brick:resolution).
      x-ngsi:
        type: Property
      properties:
        value:
          type: number
          description: The resolution value (brick:value).
          x-ngsi:
            type: Property
    hasExternalReference:
      type: object
      description: A pointer to where this point's actual time-series data is stored (ref:hasExternalReference).
      x-ngsi:
        type: Property
      properties:
        hasTimeseriesId:
          type: string
          description: Opaque identifier of the timeseries (ref:hasTimeseriesId).
          x-ngsi:
            type: Property
        storedAt:
          type: string
          description: Connection string / location of the timeseries store (ref:storedAt).
          x-ngsi:
            type: Property
  type: object
  description: 'Measures the concentration of PM2.5 (fine particulate matter, <=2.5 micrometers) in air. A dedicated schema for this specific Brick Point leaf class (brick:PM2.5_Sensor, hierarchy: Particulate_Matter_Sensor -> Sensor -> Point), alongside the generic Point entity this candidate also publishes. hasQuantity and hasSubstance are fixed (const) here because they are definitional for this exact class, not a per-instance choice.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: BrickSchema,BuildingAutomation,IoT
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/brick-schema/models/PM2.5_Sensor/schema.json
  x-license-url: https://spdx.org/licenses/BSD-3-Clause.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### PM2.5_Sensor NGSI-v2 key-values Example

Here is an example of a PM2.5_Sensor in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PM2.5_Sensor:kitchen_stove_pm2_5",
  "type": "PM2.5_Sensor",
  "name": "Kitchen stove PM2.5 sensor",
  "isPointOf": "urn:ngsi-ld:Room:kitchen",
  "hasUnit": "http://qudt.org/vocab/unit/MicroGM-PER-M3",
  "hasQuantity": "https://brickschema.org/schema/Brick#PM2.5_Concentration",
  "hasSubstance": "https://brickschema.org/schema/Brick#Air",
  "hasAssociatedTag": [
    "https://brickschema.org/schema/BrickTag#Matter",
    "https://brickschema.org/schema/BrickTag#PM2.5",
    "https://brickschema.org/schema/BrickTag#Particulate",
    "https://brickschema.org/schema/BrickTag#Point",
    "https://brickschema.org/schema/BrickTag#Sensor"
  ],
  "aggregate": {
    "aggregationFunction": "mean",
    "aggregationInterval": "PT5M"
  },
  "resolution": {
    "value": 1
  },
  "hasExternalReference": {
    "hasTimeseriesId": "976fa3c7-e535-5dbb-b07f-81c41143723d",
    "storedAt": "postgres://iaq-data.example.com:5432/iaq"
  }
}
```

</details>

#### PM2.5_Sensor NGSI-v2 normalized Example

Here is an example of a PM2.5_Sensor in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PM2.5_Sensor:kitchen_stove_pm2_5",
  "type": "PM2.5_Sensor",
  "name": {
    "type": "Text",
    "value": "Kitchen stove PM2.5 sensor"
  },
  "isPointOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:Room:kitchen"
  },
  "hasUnit": {
    "type": "URL",
    "value": "http://qudt.org/vocab/unit/MicroGM-PER-M3"
  },
  "hasQuantity": {
    "type": "URL",
    "value": "https://brickschema.org/schema/Brick#PM2.5_Concentration"
  },
  "hasSubstance": {
    "type": "URL",
    "value": "https://brickschema.org/schema/Brick#Air"
  },
  "hasAssociatedTag": {
    "type": "URL",
    "value": [
      "https://brickschema.org/schema/BrickTag#Matter",
      "https://brickschema.org/schema/BrickTag#PM2.5",
      "https://brickschema.org/schema/BrickTag#Particulate",
      "https://brickschema.org/schema/BrickTag#Point",
      "https://brickschema.org/schema/BrickTag#Sensor"
    ]
  },
  "aggregate": {
    "type": "StructuredValue",
    "value": {
      "aggregationFunction": "mean",
      "aggregationInterval": "PT5M"
    }
  },
  "resolution": {
    "type": "StructuredValue",
    "value": {
      "value": 1
    }
  },
  "hasExternalReference": {
    "type": "StructuredValue",
    "value": {
      "hasTimeseriesId": "976fa3c7-e535-5dbb-b07f-81c41143723d",
      "storedAt": "postgres://iaq-data.example.com:5432/iaq"
    }
  }
}
```

</details>

#### PM2.5_Sensor NGSI-LD key-values Example

Here is an example of a PM2.5_Sensor in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PM2.5_Sensor:kitchen_stove_pm2_5",
  "type": "PM2.5_Sensor",
  "name": "Kitchen stove PM2.5 sensor",
  "isPointOf": "urn:ngsi-ld:Room:kitchen",
  "hasUnit": "http://qudt.org/vocab/unit/MicroGM-PER-M3",
  "hasQuantity": "https://brickschema.org/schema/Brick#PM2.5_Concentration",
  "hasSubstance": "https://brickschema.org/schema/Brick#Air",
  "hasAssociatedTag": [
    "https://brickschema.org/schema/BrickTag#Matter",
    "https://brickschema.org/schema/BrickTag#PM2.5",
    "https://brickschema.org/schema/BrickTag#Particulate",
    "https://brickschema.org/schema/BrickTag#Point",
    "https://brickschema.org/schema/BrickTag#Sensor"
  ],
  "aggregate": {
    "aggregationFunction": "mean",
    "aggregationInterval": "PT5M"
  },
  "resolution": {
    "value": 1
  },
  "hasExternalReference": {
    "hasTimeseriesId": "976fa3c7-e535-5dbb-b07f-81c41143723d",
    "storedAt": "postgres://iaq-data.example.com:5432/iaq"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/brick-schema/models/PM2.5_Sensor/context.jsonld"
  ]
}
```

</details>

#### PM2.5_Sensor NGSI-LD normalized Example

Here is an example of a PM2.5_Sensor in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PM2.5_Sensor:kitchen_stove_pm2_5",
  "type": "PM2.5_Sensor",
  "name": {
    "type": "Property",
    "value": "Kitchen stove PM2.5 sensor"
  },
  "isPointOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Room:kitchen"
  },
  "hasUnit": {
    "type": "Relationship",
    "object": "http://qudt.org/vocab/unit/MicroGM-PER-M3"
  },
  "hasQuantity": {
    "type": "Relationship",
    "object": "https://brickschema.org/schema/Brick#PM2.5_Concentration"
  },
  "hasSubstance": {
    "type": "Relationship",
    "object": "https://brickschema.org/schema/Brick#Air"
  },
  "hasAssociatedTag": {
    "type": "Relationship",
    "object": [
      "https://brickschema.org/schema/BrickTag#Matter",
      "https://brickschema.org/schema/BrickTag#PM2.5",
      "https://brickschema.org/schema/BrickTag#Particulate",
      "https://brickschema.org/schema/BrickTag#Point",
      "https://brickschema.org/schema/BrickTag#Sensor"
    ]
  },
  "aggregate": {
    "type": "Property",
    "value": {
      "aggregationFunction": "mean",
      "aggregationInterval": "PT5M"
    }
  },
  "resolution": {
    "type": "Property",
    "value": {
      "value": 1
    }
  },
  "hasExternalReference": {
    "type": "Property",
    "value": {
      "hasTimeseriesId": "976fa3c7-e535-5dbb-b07f-81c41143723d",
      "storedAt": "postgres://iaq-data.example.com:5432/iaq"
    }
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/brick-schema/models/PM2.5_Sensor/context.jsonld"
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

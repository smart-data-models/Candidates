<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Point
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A telemetry point exposed by a piece of building Equipment or associated with a Location: a sensor, setpoint, command, status, alarm or parameter (brick:Point and its subclasses, Brick Schema). This candidate models Point generically -- see the brickClass property -- rather than as hundreds of separate entity types.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Point'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Human-readable label (rdfs:label in the source). Model: [https://schema.org/name](https://schema.org/name)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `brickClass[uri]`: The specific Brick class of this point (e.g. https://brickschema.org/schema/Brick#CO2_Level_Sensor). Brick's Point hierarchy has 937 leaf classes (Sensor/Setpoint/Command/Status/Alarm/Parameter subtypes) -- far too many to model as separate NGSI-LD entity types, so this candidate uses a single generic 'Point' entity with the specific class captured here as a Relationship to the class URI, rather than instantiating hundreds of distinct schemas.
- `isPointOf[uri]`: The Equipment or Location this point belongs to (brick:isPointOf). The target may be an entity type not covered by this candidate (e.g. a room or zone, which Brick's own real examples typically model via the companion RealEstateCore ontology, out of scope here -- see standard-metadata.yaml).
- `hasUnit[uri]`: The unit of measurement, as a QUDT unit concept URI (brick:hasUnit), e.g. http://qudt.org/vocab/unit/PPM.
- `aggregate[object]`: How the point's raw data is reduced before storage (brick:aggregate).
  - `aggregationFunction[string]`: E.g. 'mean' (brick:aggregationFunction), constrained to exactly these 7 values per the source ontology's bsh:AggregationShape SHACL definition.
  - `aggregationInterval[string]`: ISO 8601 duration, e.g. 'PT5M' (brick:aggregationInterval).
- `resolution[object]`: The smallest change in value the point's sensor can distinguish (brick:resolution).
  - `value[number]`: The resolution value (brick:value).
- `hasExternalReference[object]`: A pointer to where this point's actual time-series data is stored (ref:hasExternalReference) -- Brick deliberately separates point metadata (this entity) from the time-series data itself, which is exactly the NGSI-LD pattern of separating an entity's current state from its historical data in a context broker.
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
Point:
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
      - Point
      description: NGSI-LD Entity type. It must be equal to 'Point'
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
    brickClass:
      type: string
      format: uri
      description: The specific Brick class of this point (e.g. https://brickschema.org/schema/Brick#CO2_Level_Sensor). Brick's Point hierarchy has 937 leaf classes (Sensor/Setpoint/Command/Status/Alarm/Parameter subtypes) -- far too many to model as separate NGSI-LD entity types, so this candidate uses a single generic 'Point' entity with the specific class captured here as a Relationship to the class URI, rather than instantiating hundreds of distinct schemas.
      x-ngsi:
        type: Relationship
    isPointOf:
      type: string
      format: uri
      description: The Equipment or Location this point belongs to (brick:isPointOf). The target may be an entity type not covered by this candidate (e.g. a room or zone, which Brick's own real examples typically model via the companion RealEstateCore ontology, out of scope here -- see standard-metadata.yaml).
      x-ngsi:
        type: Relationship
    hasUnit:
      type: string
      format: uri
      description: The unit of measurement, as a QUDT unit concept URI (brick:hasUnit), e.g. http://qudt.org/vocab/unit/PPM.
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
      description: A pointer to where this point's actual time-series data is stored (ref:hasExternalReference) -- Brick deliberately separates point metadata (this entity) from the time-series data itself, which is exactly the NGSI-LD pattern of separating an entity's current state from its historical data in a context broker.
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
  description: 'A telemetry point exposed by a piece of building Equipment or associated with a Location: a sensor, setpoint, command, status, alarm or parameter (brick:Point and its subclasses, Brick Schema). This candidate models Point generically -- see the brickClass property -- rather than as hundreds of separate entity types.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: BrickSchema,BuildingAutomation,IoT
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/brick-schema/models/Point/schema.json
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

#### Point NGSI-v2 key-values Example

Here is an example of a Point in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Point:kitchen_stove_co2",
  "type": "Point",
  "name": "Kitchen stove CO2 level sensor",
  "brickClass": "https://brickschema.org/schema/Brick#CO2_Level_Sensor",
  "isPointOf": "urn:ngsi-ld:Room:kitchen",
  "hasUnit": "http://qudt.org/vocab/unit/PPM",
  "aggregate": {
    "aggregationFunction": "mean",
    "aggregationInterval": "PT5M"
  },
  "resolution": {
    "value": 1
  },
  "hasExternalReference": {
    "hasTimeseriesId": "9fc239e8-0101-5254-895f-25f62278dcd4",
    "storedAt": "postgres://iaq-data.example.com:5432/iaq"
  }
}
```

</details>

#### Point NGSI-v2 normalized Example

Here is an example of a Point in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Point:kitchen_stove_co2",
  "type": "Point",
  "name": {
    "type": "Text",
    "value": "Kitchen stove CO2 level sensor"
  },
  "brickClass": {
    "type": "URL",
    "value": "https://brickschema.org/schema/Brick#CO2_Level_Sensor"
  },
  "isPointOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:Room:kitchen"
  },
  "hasUnit": {
    "type": "URL",
    "value": "http://qudt.org/vocab/unit/PPM"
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
      "hasTimeseriesId": "9fc239e8-0101-5254-895f-25f62278dcd4",
      "storedAt": "postgres://iaq-data.example.com:5432/iaq"
    }
  }
}
```

</details>

#### Point NGSI-LD key-values Example

Here is an example of a Point in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Point:kitchen_stove_co2",
  "type": "Point",
  "name": "Kitchen stove CO2 level sensor",
  "brickClass": "https://brickschema.org/schema/Brick#CO2_Level_Sensor",
  "isPointOf": "urn:ngsi-ld:Room:kitchen",
  "hasUnit": "http://qudt.org/vocab/unit/PPM",
  "aggregate": {
    "aggregationFunction": "mean",
    "aggregationInterval": "PT5M"
  },
  "resolution": {
    "value": 1
  },
  "hasExternalReference": {
    "hasTimeseriesId": "9fc239e8-0101-5254-895f-25f62278dcd4",
    "storedAt": "postgres://iaq-data.example.com:5432/iaq"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/brick-schema/models/Point/context.jsonld"
  ]
}
```

</details>

#### Point NGSI-LD normalized Example

Here is an example of a Point in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Point:kitchen_stove_co2",
  "type": "Point",
  "name": {
    "type": "Property",
    "value": "Kitchen stove CO2 level sensor"
  },
  "brickClass": {
    "type": "Relationship",
    "object": "https://brickschema.org/schema/Brick#CO2_Level_Sensor"
  },
  "isPointOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Room:kitchen"
  },
  "hasUnit": {
    "type": "Relationship",
    "object": "http://qudt.org/vocab/unit/PPM"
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
      "hasTimeseriesId": "9fc239e8-0101-5254-895f-25f62278dcd4",
      "storedAt": "postgres://iaq-data.example.com:5432/iaq"
    }
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/brick-schema/models/Point/context.jsonld"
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

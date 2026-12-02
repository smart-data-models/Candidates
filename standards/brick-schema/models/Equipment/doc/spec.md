<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Equipment
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A physical piece of equipment in a building's mechanical, electrical or IT systems: an air handling unit, chiller, pump, VAV box, thermostat, network device, etc. (brick:Equipment and its subclasses, Brick Schema). Modeled generically -- see the brickClass property -- rather than as hundreds of separate entity types.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Equipment'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Human-readable label (rdfs:label in the source). Model: [https://schema.org/name](https://schema.org/name)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `brickClass[uri]`: The specific Brick class of this equipment (e.g. https://brickschema.org/schema/Brick#Rooftop_Unit). Brick's Equipment hierarchy has 331 leaf classes -- modeled generically here, as for Point.
- `hasPoint[array]`: The Point(s) exposed by this equipment (brick:hasPoint). NOTE: the real example this was translated from (examples/iaq_sensor_deployment in the Brick GitHub repository) inconsistently uses a term 'brick:hosts' for this same relationship on some equipment instances -- 'brick:hosts' does not exist in the released Brick v1.4.4 ontology (nor does its claimed inverse, 'brick:isHostedBy'); this candidate uses 'hasPoint', which is the real, valid Brick term, used correctly elsewhere in the same example file.
- `hasPart[array]`: Other Equipment that is a physical part of this equipment (brick:hasPart), e.g. an air filter that is part of a rooftop unit.
- `feeds[array]`: Other Equipment or a Location that this equipment feeds air, water or energy to (brick:feeds).
- `isFedBy[array]`: Other Equipment that feeds air, water or energy to this equipment (brick:isFedBy, the documented inverse of feeds). Not present in this candidate's own example.json instance (rtu, which is upstream in its air-chain and has nothing feeding it) -- exemplified richly and reciprocally with feeds elsewhere in the source repository, in examples/chiller-system/chiller-plant.ttl (e.g. a Chiller isFedBy several Chilled_Water_Pump and Condenser_Water_Pump instances).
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
Equipment:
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
      - Equipment
      description: NGSI-LD Entity type. It must be equal to 'Equipment'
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
      description: The specific Brick class of this equipment (e.g. https://brickschema.org/schema/Brick#Rooftop_Unit). Brick's Equipment hierarchy has 331 leaf classes -- modeled generically here, as for Point.
      x-ngsi:
        type: Relationship
    hasPoint:
      type: array
      items:
        type: string
        format: uri
      description: 'The Point(s) exposed by this equipment (brick:hasPoint). NOTE: the real example this was translated from (examples/iaq_sensor_deployment in the Brick GitHub repository) inconsistently uses a term ''brick:hosts'' for this same relationship on some equipment instances -- ''brick:hosts'' does not exist in the released Brick v1.4.4 ontology (nor does its claimed inverse, ''brick:isHostedBy''); this candidate uses ''hasPoint'', which is the real, valid Brick term, used correctly elsewhere in the same example file.'
      x-ngsi:
        type: Relationship
    hasPart:
      type: array
      items:
        type: string
        format: uri
      description: Other Equipment that is a physical part of this equipment (brick:hasPart), e.g. an air filter that is part of a rooftop unit.
      x-ngsi:
        type: Relationship
    feeds:
      type: array
      items:
        type: string
        format: uri
      description: Other Equipment or a Location that this equipment feeds air, water or energy to (brick:feeds).
      x-ngsi:
        type: Relationship
    isFedBy:
      type: array
      items:
        type: string
        format: uri
      description: Other Equipment that feeds air, water or energy to this equipment (brick:isFedBy, the documented inverse of feeds). Not present in this candidate's own example.json instance (rtu, which is upstream in its air-chain and has nothing feeding it) -- exemplified richly and reciprocally with feeds elsewhere in the source repository, in examples/chiller-system/chiller-plant.ttl (e.g. a Chiller isFedBy several Chilled_Water_Pump and Condenser_Water_Pump instances).
      x-ngsi:
        type: Relationship
  type: object
  description: 'A physical piece of equipment in a building''s mechanical, electrical or IT systems: an air handling unit, chiller, pump, VAV box, thermostat, network device, etc. (brick:Equipment and its subclasses, Brick Schema). Modeled generically -- see the brickClass property -- rather than as hundreds of separate entity types.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: BrickSchema,BuildingAutomation,IoT
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/brick-schema/models/Equipment/schema.json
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

#### Equipment NGSI-v2 key-values Example

Here is an example of a Equipment in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Equipment:rtu",
  "type": "Equipment",
  "name": "Packaged rooftop unit",
  "brickClass": "https://brickschema.org/schema/Brick#Rooftop_Unit",
  "hasPoint": [
    "urn:ngsi-ld:Point:rtu_fan_command",
    "urn:ngsi-ld:Point:rtu_supply_air_flow"
  ],
  "hasPart": [
    "urn:ngsi-ld:Equipment:air_filter"
  ],
  "feeds": [
    "urn:ngsi-ld:Zone:home_hvac_zone"
  ]
}
```

</details>

#### Equipment NGSI-v2 normalized Example

Here is an example of a Equipment in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Equipment:rtu",
  "type": "Equipment",
  "name": {
    "type": "Text",
    "value": "Packaged rooftop unit"
  },
  "brickClass": {
    "type": "URL",
    "value": "https://brickschema.org/schema/Brick#Rooftop_Unit"
  },
  "hasPoint": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Point:rtu_fan_command",
      "urn:ngsi-ld:Point:rtu_supply_air_flow"
    ]
  },
  "hasPart": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Equipment:air_filter"
    ]
  },
  "feeds": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Zone:home_hvac_zone"
    ]
  }
}
```

</details>

#### Equipment NGSI-LD key-values Example

Here is an example of a Equipment in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Equipment:rtu",
  "type": "Equipment",
  "name": "Packaged rooftop unit",
  "brickClass": "https://brickschema.org/schema/Brick#Rooftop_Unit",
  "hasPoint": [
    "urn:ngsi-ld:Point:rtu_fan_command",
    "urn:ngsi-ld:Point:rtu_supply_air_flow"
  ],
  "hasPart": [
    "urn:ngsi-ld:Equipment:air_filter"
  ],
  "feeds": [
    "urn:ngsi-ld:Zone:home_hvac_zone"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/brick-schema/models/Equipment/context.jsonld"
  ]
}
```

</details>

#### Equipment NGSI-LD normalized Example

Here is an example of a Equipment in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Equipment:rtu",
  "type": "Equipment",
  "name": {
    "type": "Property",
    "value": "Packaged rooftop unit"
  },
  "brickClass": {
    "type": "Relationship",
    "object": "https://brickschema.org/schema/Brick#Rooftop_Unit"
  },
  "hasPoint": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Point:rtu_fan_command",
      "urn:ngsi-ld:Point:rtu_supply_air_flow"
    ]
  },
  "hasPart": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Equipment:air_filter"
    ]
  },
  "feeds": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Zone:home_hvac_zone"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/brick-schema/models/Equipment/context.jsonld"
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

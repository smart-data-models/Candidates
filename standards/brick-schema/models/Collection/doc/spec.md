<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Collection
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A logical grouping of points, equipment or other entities that doesn't correspond to a physical or system relationship (brick:Collection and its subclasses, e.g. Automation_Collection). INCOMPLETE BY DESIGN: Collection has no Brick-native membership property in any real Brick example checked (examples/collection/collection.ttl, examples/chiller-system/chiller-plant.ttl, examples/iaq_sensor_deployment) -- every real Collection instance found expresses its membership via RealEstateCore's rec:includes / rec:hasMember, not a Brick property. One of Brick's own example files even comments on this directly. This schema is therefore published as a placeholder (identity + brickClass only, no members) rather than either inventing a non-Brick property or silently omitting Collection altogether. A membership Relationship should be added once the planned RealEstateCore candidate exists for it to point to.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Collection'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Human-readable label (rdfs:label in the source). Model: [https://schema.org/name](https://schema.org/name)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `brickClass[uri]`: The specific Brick class of this collection (e.g. https://brickschema.org/schema/Brick#Automation_Collection). INCOMPLETE BY DESIGN: Collection has no Brick-native membership property in any real Brick example checked (examples/collection/collection.ttl, examples/chiller-system/chiller-plant.ttl, examples/iaq_sensor_deployment) -- every real Collection instance found expresses its membership via RealEstateCore's rec:includes / rec:hasMember, not a Brick property. One of Brick's own example files even comments on this directly. This schema is therefore published as a placeholder (identity + brickClass only, no members) rather than either inventing a non-Brick property or silently omitting Collection altogether. A membership Relationship should be added once the planned RealEstateCore candidate exists for it to point to.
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
Collection:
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
      - Collection
      description: NGSI-LD Entity type. It must be equal to 'Collection'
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
      description: 'The specific Brick class of this collection (e.g. https://brickschema.org/schema/Brick#Automation_Collection). INCOMPLETE BY DESIGN: Collection has no Brick-native membership property in any real Brick example checked (examples/collection/collection.ttl, examples/chiller-system/chiller-plant.ttl, examples/iaq_sensor_deployment) -- every real Collection instance found expresses its membership via RealEstateCore''s rec:includes / rec:hasMember, not a Brick property. One of Brick''s own example files even comments on this directly. This schema is therefore published as a placeholder (identity + brickClass only, no members) rather than either inventing a non-Brick property or silently omitting Collection altogether. A membership Relationship should be added once the planned RealEstateCore candidate exists for it to point to.'
      x-ngsi:
        type: Relationship
  type: object
  description: 'A logical grouping of points, equipment or other entities that doesn''t correspond to a physical or system relationship (brick:Collection and its subclasses, e.g. Automation_Collection). INCOMPLETE BY DESIGN: Collection has no Brick-native membership property in any real Brick example checked (examples/collection/collection.ttl, examples/chiller-system/chiller-plant.ttl, examples/iaq_sensor_deployment) -- every real Collection instance found expresses its membership via RealEstateCore''s rec:includes / rec:hasMember, not a Brick property. One of Brick''s own example files even comments on this directly. This schema is therefore published as a placeholder (identity + brickClass only, no members) rather than either inventing a non-Brick property or silently omitting Collection altogether. A membership Relationship should be added once the planned RealEstateCore candidate exists for it to point to.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: BrickSchema,BuildingAutomation,IoT
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/brick-schema/models/Collection/schema.json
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

#### Collection NGSI-v2 key-values Example

Here is an example of a Collection in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Collection:iaq_deployment",
  "type": "Collection",
  "name": "Home 1 IAQ instrument deployment",
  "brickClass": "https://brickschema.org/schema/Brick#Automation_Collection"
}
```

</details>

#### Collection NGSI-v2 normalized Example

Here is an example of a Collection in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Collection:iaq_deployment",
  "type": "Collection",
  "name": {
    "type": "Text",
    "value": "Home 1 IAQ instrument deployment"
  },
  "brickClass": {
    "type": "URL",
    "value": "https://brickschema.org/schema/Brick#Automation_Collection"
  }
}
```

</details>

#### Collection NGSI-LD key-values Example

Here is an example of a Collection in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Collection:iaq_deployment",
  "type": "Collection",
  "name": "Home 1 IAQ instrument deployment",
  "brickClass": "https://brickschema.org/schema/Brick#Automation_Collection",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/brick-schema/models/Collection/context.jsonld"
  ]
}
```

</details>

#### Collection NGSI-LD normalized Example

Here is an example of a Collection in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Collection:iaq_deployment",
  "type": "Collection",
  "name": {
    "type": "Property",
    "value": "Home 1 IAQ instrument deployment"
  },
  "brickClass": {
    "type": "Relationship",
    "object": "https://brickschema.org/schema/Brick#Automation_Collection"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/brick-schema/models/Collection/context.jsonld"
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

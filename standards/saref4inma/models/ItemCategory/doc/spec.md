<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ItemCategory
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4inma)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4inma/ItemCategory . Describes a single type of item in terms of its static properties (e.g. a certain type of sensor). Each ItemCategory can have multiple related ItemBatches, which all contain individual Items whose essential properties are the same, even though small deviations between batches might occur because different batches can use different MaterialBatches and/or ProductionEquipment. An ItemCategory is produced by some ProductionEquipmentCategory.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ItemCategory'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasIdentifier[uri]`: The unique identifier of this item category. Target model: 'ID'.
- `hasModelNumber[string]`: The model number of this item category (at most one); the combination of hasModelNumber and hasVersion should be unique. Model: [https://saref.etsi.org/saref4inma/hasModelNumber](https://saref.etsi.org/saref4inma/hasModelNumber)
- `hasManufacturer[string]`: The manufacturer of this item category (at most one). Model: [https://saref.etsi.org/core/hasManufacturer (reused from SAREF core)](https://saref.etsi.org/core/hasManufacturer (reused from SAREF core))
- `hasVersion[string]`: The version number of this item category (at most one). Model: [https://saref.etsi.org/core/hasVersion (reused from SAREF core)](https://saref.etsi.org/core/hasVersion (reused from SAREF core))
- `hasUpdate[uri]`: Links to the newer revision of this item category, if any. Target model: 'ItemCategory'.
- `isCategoryOf[array]`: The item batches that belong to this item category (inverse of ItemBatch's belongsToCategory). Target model: 'ItemBatch'.
- `isProducedBy[array]`: The production equipment categories (e.g. welding machines, laser cutting machines) that can produce items of this category. Target model: 'ProductionEquipmentCategory'.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasIdentifier`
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
ItemCategory:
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
      - ItemCategory
      description: NGSI-LD Entity type. It must be equal to 'ItemCategory'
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
    hasIdentifier:
      type: string
      format: uri
      description: 'The unique identifier of this item category. Target model: ''ID''.'
      x-ngsi:
        type: Relationship
    hasModelNumber:
      type: string
      description: The model number of this item category (at most one); the combination of hasModelNumber and hasVersion should be unique.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4inma/hasModelNumber
    hasManufacturer:
      type: string
      description: The manufacturer of this item category (at most one).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/core/hasManufacturer (reused from SAREF core)
    hasVersion:
      type: string
      description: The version number of this item category (at most one).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/core/hasVersion (reused from SAREF core)
    hasUpdate:
      type: string
      format: uri
      description: 'Links to the newer revision of this item category, if any. Target model: ''ItemCategory''.'
      x-ngsi:
        type: Relationship
    isCategoryOf:
      type: array
      items:
        type: string
        format: uri
      description: 'The item batches that belong to this item category (inverse of ItemBatch''s belongsToCategory). Target model: ''ItemBatch''.'
      x-ngsi:
        type: Relationship
    isProducedBy:
      type: array
      items:
        type: string
        format: uri
      description: 'The production equipment categories (e.g. welding machines, laser cutting machines) that can produce items of this category. Target model: ''ProductionEquipmentCategory''.'
      x-ngsi:
        type: Relationship
  type: object
  description: https://saref.etsi.org/saref4inma/ItemCategory . Describes a single type of item in terms of its static properties (e.g. a certain type of sensor). Each ItemCategory can have multiple related ItemBatches, which all contain individual Items whose essential properties are the same, even though small deviations between batches might occur because different batches can use different MaterialBatches and/or ProductionEquipment. An ItemCategory is produced by some ProductionEquipmentCategory.
  required:
  - id
  - type
  - hasIdentifier
  x-version: 0.0.1
  x-model-tags: SAREF4INMA,Manufacturing,Item
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/ItemCategory/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4inma
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### ItemCategory NGSI-v2 key-values Example

Here is an example of a ItemCategory in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ItemCategory:PhilBrau_S40_Premium_Gold_Shaver_ItemCategory",
  "type": "ItemCategory",
  "dateCreated": "2024-09-02T08:00:00Z",
  "dateModified": "2024-09-02T08:00:00Z",
  "source": "https://saref.etsi.org/saref4inma/v2.1.1/",
  "dataProvider": "SAREF4INMA",
  "hasIdentifier": "urn:ngsi-ld:ID:nr98647656",
  "hasModelNumber": "nr98647656",
  "hasManufacturer": "PhilBrau",
  "hasVersion": "1.0",
  "isCategoryOf": [
    "urn:ngsi-ld:ItemBatch:PhilBrau_S40_Premium_Gold_Shaver_ItemBatch392"
  ],
  "isProducedBy": [
    "urn:ngsi-ld:ProductionEquipmentCategory:Lazor_Series_8030_ProdEquipCategory"
  ]
}
```

</details>

#### ItemCategory NGSI-v2 normalized Example

Here is an example of a ItemCategory in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ItemCategory:PhilBrau_S40_Premium_Gold_Shaver_ItemCategory",
  "type": "ItemCategory",
  "dateCreated": {
    "type": "DateTime",
    "value": "2024-09-02T08:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2024-09-02T08:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4inma/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "SAREF4INMA"
  },
  "hasIdentifier": {
    "type": "URL",
    "value": "urn:ngsi-ld:ID:nr98647656"
  },
  "hasModelNumber": {
    "type": "Text",
    "value": "nr98647656"
  },
  "hasManufacturer": {
    "type": "Text",
    "value": "PhilBrau"
  },
  "hasVersion": {
    "type": "Text",
    "value": "1.0"
  },
  "isCategoryOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ItemBatch:PhilBrau_S40_Premium_Gold_Shaver_ItemBatch392"
    ]
  },
  "isProducedBy": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ProductionEquipmentCategory:Lazor_Series_8030_ProdEquipCategory"
    ]
  }
}
```

</details>

#### ItemCategory NGSI-LD key-values Example

Here is an example of a ItemCategory in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ItemCategory:PhilBrau_S40_Premium_Gold_Shaver_ItemCategory",
  "type": "ItemCategory",
  "dateCreated": "2024-09-02T08:00:00Z",
  "dateModified": "2024-09-02T08:00:00Z",
  "source": "https://saref.etsi.org/saref4inma/v2.1.1/",
  "dataProvider": "SAREF4INMA",
  "hasIdentifier": "urn:ngsi-ld:ID:nr98647656",
  "hasModelNumber": "nr98647656",
  "hasManufacturer": "PhilBrau",
  "hasVersion": "1.0",
  "isCategoryOf": [
    "urn:ngsi-ld:ItemBatch:PhilBrau_S40_Premium_Gold_Shaver_ItemBatch392"
  ],
  "isProducedBy": [
    "urn:ngsi-ld:ProductionEquipmentCategory:Lazor_Series_8030_ProdEquipCategory"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/ItemCategory/context.jsonld"
  ]
}
```

</details>

#### ItemCategory NGSI-LD normalized Example

Here is an example of a ItemCategory in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ItemCategory:PhilBrau_S40_Premium_Gold_Shaver_ItemCategory",
  "type": "ItemCategory",
  "dateCreated": {
    "type": "Property",
    "value": "2024-09-02T08:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2024-09-02T08:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4inma/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "SAREF4INMA"
  },
  "hasIdentifier": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ID:nr98647656"
  },
  "hasModelNumber": {
    "type": "Property",
    "value": "nr98647656"
  },
  "hasManufacturer": {
    "type": "Property",
    "value": "PhilBrau"
  },
  "hasVersion": {
    "type": "Property",
    "value": "1.0"
  },
  "isCategoryOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ItemBatch:PhilBrau_S40_Premium_Gold_Shaver_ItemBatch392"
    ]
  },
  "isProducedBy": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ProductionEquipmentCategory:Lazor_Series_8030_ProdEquipCategory"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/ItemCategory/context.jsonld"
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

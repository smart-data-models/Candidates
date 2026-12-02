<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ProductionEquipmentCategory
===================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4inma)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4inma/ProductionEquipmentCategory . Represents a certain category of production equipment, generally static over time: concretely, a certain model and brand of production equipment. Each ProductionEquipmentCategory can have multiple related ProductionEquipment instances (the actual individual machines), and each ItemCategory can be produced by multiple ProductionEquipmentCategories.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ProductionEquipmentCategory'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasName[string]`: The name of this production equipment category (at most one). Model: [https://saref.etsi.org/core/hasName (reused from SAREF core)](https://saref.etsi.org/core/hasName (reused from SAREF core))
- `hasModelNumber[string]`: The model number of this production equipment category (at most one). Model: [https://saref.etsi.org/saref4inma/hasModelNumber](https://saref.etsi.org/saref4inma/hasModelNumber)
- `hasManufacturer[string]`: The manufacturer of this production equipment category (at most one). Model: [https://saref.etsi.org/core/hasManufacturer (reused from SAREF core)](https://saref.etsi.org/core/hasManufacturer (reused from SAREF core))
- `isCategoryOf[array]`: The individual production equipment instances belonging to this category (inverse of ProductionEquipment's belongsToCategory). Target model: 'ProductionEquipment'.
- `produces[array]`: The item categories produced using this production equipment category (inverse of ItemCategory's isProducedBy), e.g. welding machines or laser cutting machines producing certain categories of items. Target model: 'ItemCategory'.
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
ProductionEquipmentCategory:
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
      - ProductionEquipmentCategory
      description: NGSI-LD Entity type. It must be equal to 'ProductionEquipmentCategory'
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
    hasName:
      type: string
      description: The name of this production equipment category (at most one).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/core/hasName (reused from SAREF core)
    hasModelNumber:
      type: string
      description: The model number of this production equipment category (at most one).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4inma/hasModelNumber
    hasManufacturer:
      type: string
      description: The manufacturer of this production equipment category (at most one).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/core/hasManufacturer (reused from SAREF core)
    isCategoryOf:
      type: array
      items:
        type: string
        format: uri
      description: 'The individual production equipment instances belonging to this category (inverse of ProductionEquipment''s belongsToCategory). Target model: ''ProductionEquipment''.'
      x-ngsi:
        type: Relationship
    produces:
      type: array
      items:
        type: string
        format: uri
      description: 'The item categories produced using this production equipment category (inverse of ItemCategory''s isProducedBy), e.g. welding machines or laser cutting machines producing certain categories of items. Target model: ''ItemCategory''.'
      x-ngsi:
        type: Relationship
  type: object
  description: 'https://saref.etsi.org/saref4inma/ProductionEquipmentCategory . Represents a certain category of production equipment, generally static over time: concretely, a certain model and brand of production equipment. Each ProductionEquipmentCategory can have multiple related ProductionEquipment instances (the actual individual machines), and each ItemCategory can be produced by multiple ProductionEquipmentCategories.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4INMA,Manufacturing,ProductionEquipment
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/ProductionEquipmentCategory/schema.json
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

#### ProductionEquipmentCategory NGSI-v2 key-values Example

Here is an example of a ProductionEquipmentCategory in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductionEquipmentCategory:WandI_Welding_Series_1000_ProdEquipCategory",
  "type": "ProductionEquipmentCategory",
  "dateCreated": "2024-09-02T08:00:00Z",
  "dateModified": "2024-09-02T08:00:00Z",
  "source": "https://saref.etsi.org/saref4inma/v2.1.1/",
  "dataProvider": "SAREF4INMA",
  "hasName": "WandI Welding Series 1000",
  "hasModelNumber": "WS-1000",
  "hasManufacturer": "WandI Welding Systems",
  "isCategoryOf": [
    "urn:ngsi-ld:ProductionEquipment:Welding_Machine_1",
    "urn:ngsi-ld:ProductionEquipment:Welding_Machine_2"
  ],
  "produces": [
    "urn:ngsi-ld:ItemCategory:PhilBrau_S40_Premium_Gold_Shaver_ItemCategory"
  ]
}
```

</details>

#### ProductionEquipmentCategory NGSI-v2 normalized Example

Here is an example of a ProductionEquipmentCategory in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductionEquipmentCategory:WandI_Welding_Series_1000_ProdEquipCategory",
  "type": "ProductionEquipmentCategory",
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
  "hasName": {
    "type": "Text",
    "value": "WandI Welding Series 1000"
  },
  "hasModelNumber": {
    "type": "Text",
    "value": "WS-1000"
  },
  "hasManufacturer": {
    "type": "Text",
    "value": "WandI Welding Systems"
  },
  "isCategoryOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ProductionEquipment:Welding_Machine_1",
      "urn:ngsi-ld:ProductionEquipment:Welding_Machine_2"
    ]
  },
  "produces": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ItemCategory:PhilBrau_S40_Premium_Gold_Shaver_ItemCategory"
    ]
  }
}
```

</details>

#### ProductionEquipmentCategory NGSI-LD key-values Example

Here is an example of a ProductionEquipmentCategory in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductionEquipmentCategory:WandI_Welding_Series_1000_ProdEquipCategory",
  "type": "ProductionEquipmentCategory",
  "dateCreated": "2024-09-02T08:00:00Z",
  "dateModified": "2024-09-02T08:00:00Z",
  "source": "https://saref.etsi.org/saref4inma/v2.1.1/",
  "dataProvider": "SAREF4INMA",
  "hasName": "WandI Welding Series 1000",
  "hasModelNumber": "WS-1000",
  "hasManufacturer": "WandI Welding Systems",
  "isCategoryOf": [
    "urn:ngsi-ld:ProductionEquipment:Welding_Machine_1",
    "urn:ngsi-ld:ProductionEquipment:Welding_Machine_2"
  ],
  "produces": [
    "urn:ngsi-ld:ItemCategory:PhilBrau_S40_Premium_Gold_Shaver_ItemCategory"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/ProductionEquipmentCategory/context.jsonld"
  ]
}
```

</details>

#### ProductionEquipmentCategory NGSI-LD normalized Example

Here is an example of a ProductionEquipmentCategory in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductionEquipmentCategory:WandI_Welding_Series_1000_ProdEquipCategory",
  "type": "ProductionEquipmentCategory",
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
  "hasName": {
    "type": "Property",
    "value": "WandI Welding Series 1000"
  },
  "hasModelNumber": {
    "type": "Property",
    "value": "WS-1000"
  },
  "hasManufacturer": {
    "type": "Property",
    "value": "WandI Welding Systems"
  },
  "isCategoryOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ProductionEquipment:Welding_Machine_1",
      "urn:ngsi-ld:ProductionEquipment:Welding_Machine_2"
    ]
  },
  "produces": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ItemCategory:PhilBrau_S40_Premium_Gold_Shaver_ItemCategory"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/ProductionEquipmentCategory/context.jsonld"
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

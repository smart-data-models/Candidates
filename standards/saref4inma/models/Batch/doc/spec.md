<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Batch
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4inma)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4inma/Batch . A uniform collection of tangible objects or Lot: either a collection of produced items (outflow of products) or a collection of raw material or required material (inflow of products). It is assumed the objects in a batch are similar and thus share attributes. Subclass of the external saref:FeatureOfInterest class (SAREF core). ItemBatch and MaterialBatch are its concrete SAREF4INMA subclasses; their own additional properties are documented on those models, while the properties below (declared directly on Batch) are inherited by both and not repeated there.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Batch'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasIdentifier[uri]`: Links the batch to its unique identifier (e.g. a GTIN, IRDI or UUID instance). Target model: 'ID'.
- `hasSize[uri]`: The size of the batch, i.e. the amount of objects it contains (at most one Size). Target model: 'Size'.
- `needsEquipment[array]`: Indicates that producing this batch needs a particular production equipment. Target model: 'ProductionEquipment'.
- `consistsOf[array]`: A batch can recursively consist of other (sub-)batches. Target model: 'Batch'.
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
Batch:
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
      - Batch
      description: NGSI-LD Entity type. It must be equal to 'Batch'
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
      description: 'Links the batch to its unique identifier (e.g. a GTIN, IRDI or UUID instance). Target model: ''ID''.'
      x-ngsi:
        type: Relationship
    hasSize:
      type: string
      format: uri
      description: 'The size of the batch, i.e. the amount of objects it contains (at most one Size). Target model: ''Size''.'
      x-ngsi:
        type: Relationship
    needsEquipment:
      type: array
      items:
        type: string
        format: uri
      description: 'Indicates that producing this batch needs a particular production equipment. Target model: ''ProductionEquipment''.'
      x-ngsi:
        type: Relationship
    consistsOf:
      type: array
      items:
        type: string
        format: uri
      description: 'A batch can recursively consist of other (sub-)batches. Target model: ''Batch''.'
      x-ngsi:
        type: Relationship
  type: object
  description: 'https://saref.etsi.org/saref4inma/Batch . A uniform collection of tangible objects or Lot: either a collection of produced items (outflow of products) or a collection of raw material or required material (inflow of products). It is assumed the objects in a batch are similar and thus share attributes. Subclass of the external saref:FeatureOfInterest class (SAREF core). ItemBatch and MaterialBatch are its concrete SAREF4INMA subclasses; their own additional properties are documented on those models, while the properties below (declared directly on Batch) are inherited by both and not repeated there.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4INMA,Manufacturing,Batch
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/Batch/schema.json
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

#### Batch NGSI-v2 key-values Example

Here is an example of a Batch in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Batch:RawMaterialBatch001",
  "type": "Batch",
  "dateCreated": "2024-09-02T08:00:00Z",
  "dateModified": "2024-09-02T08:00:00Z",
  "source": "https://saref.etsi.org/saref4inma/v2.1.1/",
  "dataProvider": "SAREF4INMA",
  "hasIdentifier": "urn:ngsi-ld:ID:RawMaterialBatch001-ID",
  "hasSize": "urn:ngsi-ld:Size:RawMaterialBatch001-Size",
  "needsEquipment": [
    "urn:ngsi-ld:ProductionEquipment:Welding_Machine_2"
  ],
  "consistsOf": [
    "urn:ngsi-ld:Batch:RawMaterialBatch001-Sub1"
  ]
}
```

</details>

#### Batch NGSI-v2 normalized Example

Here is an example of a Batch in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Batch:RawMaterialBatch001",
  "type": "Batch",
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
    "value": "urn:ngsi-ld:ID:RawMaterialBatch001-ID"
  },
  "hasSize": {
    "type": "URL",
    "value": "urn:ngsi-ld:Size:RawMaterialBatch001-Size"
  },
  "needsEquipment": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ProductionEquipment:Welding_Machine_2"
    ]
  },
  "consistsOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Batch:RawMaterialBatch001-Sub1"
    ]
  }
}
```

</details>

#### Batch NGSI-LD key-values Example

Here is an example of a Batch in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Batch:RawMaterialBatch001",
  "type": "Batch",
  "dateCreated": "2024-09-02T08:00:00Z",
  "dateModified": "2024-09-02T08:00:00Z",
  "source": "https://saref.etsi.org/saref4inma/v2.1.1/",
  "dataProvider": "SAREF4INMA",
  "hasIdentifier": "urn:ngsi-ld:ID:RawMaterialBatch001-ID",
  "hasSize": "urn:ngsi-ld:Size:RawMaterialBatch001-Size",
  "needsEquipment": [
    "urn:ngsi-ld:ProductionEquipment:Welding_Machine_2"
  ],
  "consistsOf": [
    "urn:ngsi-ld:Batch:RawMaterialBatch001-Sub1"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/Batch/context.jsonld"
  ]
}
```

</details>

#### Batch NGSI-LD normalized Example

Here is an example of a Batch in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Batch:RawMaterialBatch001",
  "type": "Batch",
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
    "object": "urn:ngsi-ld:ID:RawMaterialBatch001-ID"
  },
  "hasSize": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Size:RawMaterialBatch001-Size"
  },
  "needsEquipment": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ProductionEquipment:Welding_Machine_2"
    ]
  },
  "consistsOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Batch:RawMaterialBatch001-Sub1"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/Batch/context.jsonld"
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

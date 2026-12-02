<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: StorageConfiguration
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/StorageConfiguration. Represents the attributes that are configurable at service instantiation for storage service offerings. Subclass of InstantiationRequirement per the Gaia-X ontology; inherited properties are documented on the InstantiationRequirement model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'StorageConfiguration'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `storageCompression[array]`: Available compression features. Controlled-vocabulary value (CompressionAlgorithm), enumeration not resolved in this pass.
- `storageDeduplication[array]`: Deduplication features available for the storage service (e.g. inline or post-processing). Controlled-vocabulary value (DeduplicationMethod), enumeration not resolved in this pass.
- `storageEncryption[array]`: Available encryption features. Links to one or more Encryption entities.
- `storageRedundancyMechanism[array]`: Underlying data protection mechanism (e.g. RAID levels or Erasure Codes). Controlled-vocabulary value (StorageRedundancyMechanism), enumeration not resolved in this pass.
- `storageProtection[array]`: Available data protection features. Links to one or more DataProtectionPolicy entities.
- `storageQoS[array]`: Available QoS class for the storage service. Links to one or more QoS entities.
- `blockSize[array]`: Available block size(s) to be used. Links to one or more MemorySize entities.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `storageEncryption`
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
StorageConfiguration:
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
      - StorageConfiguration
      description: NGSI-LD Entity type. It must be equal to 'StorageConfiguration'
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
    storageCompression:
      type: array
      items:
        type: string
      description: Available compression features. Controlled-vocabulary value (CompressionAlgorithm), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    storageDeduplication:
      type: array
      items:
        type: string
      description: Deduplication features available for the storage service (e.g. inline or post-processing). Controlled-vocabulary value (DeduplicationMethod), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    storageEncryption:
      type: array
      items:
        type: string
        format: uri
      description: Available encryption features. Links to one or more Encryption entities.
      x-ngsi:
        type: Relationship
    storageRedundancyMechanism:
      type: array
      items:
        type: string
      description: Underlying data protection mechanism (e.g. RAID levels or Erasure Codes). Controlled-vocabulary value (StorageRedundancyMechanism), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    storageProtection:
      type: array
      items:
        type: string
        format: uri
      description: Available data protection features. Links to one or more DataProtectionPolicy entities.
      x-ngsi:
        type: Relationship
    storageQoS:
      type: array
      items:
        type: string
        format: uri
      description: Available QoS class for the storage service. Links to one or more QoS entities.
      x-ngsi:
        type: Relationship
    blockSize:
      type: array
      items:
        type: string
        format: uri
      description: Available block size(s) to be used. Links to one or more MemorySize entities.
      x-ngsi:
        type: Relationship
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/StorageConfiguration. Represents the attributes that are configurable at service instantiation for storage service offerings. Subclass of InstantiationRequirement per the Gaia-X ontology; inherited properties are documented on the InstantiationRequirement model and not repeated here.
  required:
  - id
  - type
  - storageEncryption
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Storage
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/StorageConfiguration/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### StorageConfiguration NGSI-v2 key-values Example

Here is an example of a StorageConfiguration in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:StorageConfiguration:001",
  "type": "StorageConfiguration",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/StorageConfiguration/",
  "dataProvider": "Gaia-X AISBL",
  "storageCompression": ["lz4"],
  "storageDeduplication": ["inline"],
  "storageEncryption": ["urn:ngsi-ld:Encryption:001"],
  "storageRedundancyMechanism": ["erasure-coding"],
  "storageProtection": ["urn:ngsi-ld:DataProtectionPolicy:001"],
  "storageQoS": ["urn:ngsi-ld:QoS:001"],
  "blockSize": ["urn:ngsi-ld:MemorySize:4kb"]
}
```

</details>

#### StorageConfiguration NGSI-v2 normalized Example

Here is an example of a StorageConfiguration in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:StorageConfiguration:001",
  "type": "StorageConfiguration",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-08-20T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-08-20T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/StorageConfiguration/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "storageCompression": {
    "type": "StructuredValue",
    "value": [
      "lz4"
    ]
  },
  "storageDeduplication": {
    "type": "StructuredValue",
    "value": [
      "inline"
    ]
  },
  "storageEncryption": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Encryption:001"
    ]
  },
  "storageRedundancyMechanism": {
    "type": "StructuredValue",
    "value": [
      "erasure-coding"
    ]
  },
  "storageProtection": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:DataProtectionPolicy:001"
    ]
  },
  "storageQoS": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:QoS:001"
    ]
  },
  "blockSize": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:MemorySize:4kb"
    ]
  }
}
```

</details>

#### StorageConfiguration NGSI-LD key-values Example

Here is an example of a StorageConfiguration in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:StorageConfiguration:001",
  "type": "StorageConfiguration",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/StorageConfiguration/",
  "dataProvider": "Gaia-X AISBL",
  "storageCompression": [
    "lz4"
  ],
  "storageDeduplication": [
    "inline"
  ],
  "storageEncryption": [
    "urn:ngsi-ld:Encryption:001"
  ],
  "storageRedundancyMechanism": [
    "erasure-coding"
  ],
  "storageProtection": [
    "urn:ngsi-ld:DataProtectionPolicy:001"
  ],
  "storageQoS": [
    "urn:ngsi-ld:QoS:001"
  ],
  "blockSize": [
    "urn:ngsi-ld:MemorySize:4kb"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/StorageConfiguration/context.jsonld"
  ]
}
```

</details>

#### StorageConfiguration NGSI-LD normalized Example

Here is an example of a StorageConfiguration in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:StorageConfiguration:001",
  "type": "StorageConfiguration",
  "dateCreated": {
    "type": "Property",
    "value": "2026-08-20T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-08-20T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/StorageConfiguration/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "storageCompression": {
    "type": "Property",
    "value": [
      "lz4"
    ]
  },
  "storageDeduplication": {
    "type": "Property",
    "value": [
      "inline"
    ]
  },
  "storageEncryption": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Encryption:001"
    ]
  },
  "storageRedundancyMechanism": {
    "type": "Property",
    "value": [
      "erasure-coding"
    ]
  },
  "storageProtection": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:DataProtectionPolicy:001"
    ]
  },
  "storageQoS": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:QoS:001"
    ]
  },
  "blockSize": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:MemorySize:4kb"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/StorageConfiguration/context.jsonld"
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

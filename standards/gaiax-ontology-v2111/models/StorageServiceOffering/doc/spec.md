<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: StorageServiceOffering
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/StorageServiceOffering. A digital service available for order and offering storage capabilities. Subclass of InfrastructureServiceOffering per the Gaia-X ontology; inherited properties are documented on the InfrastructureServiceOffering model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'StorageServiceOffering'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `minimumSize[uri]`: Minimum capacity (value + unit) supported by the service. Links to a MemorySize entity.
- `maximumSize[uri]`: Maximum capacity (value + unit) supported by the service. Links to a MemorySize entity.
- `storageConfiguration[uri]`: Attributes that are configurable at service instantiation. Links to a StorageConfiguration entity.
- `lifetimeManagement[integer]`: Duration in hours data persists before external archival, deletion, or inaccessibility occurs.
- `versioning[boolean]`: Whether versioning is available on this storage service.
- `storageConsistency[string]`: Consistency model provided. Controlled-vocabulary value (ConsistencyType), enumeration not resolved in this pass.
- `dataViews[boolean]`: Capacity to create logical data views presenting data subsets as logical entities.
- `multipleViews[boolean]`: Capability for multiple views, e.g. viewing Objects as Files.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `storageConfiguration`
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
StorageServiceOffering:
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
      - StorageServiceOffering
      description: NGSI-LD Entity type. It must be equal to 'StorageServiceOffering'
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
    minimumSize:
      type: string
      format: uri
      description: Minimum capacity (value + unit) supported by the service. Links to a MemorySize entity.
      x-ngsi:
        type: Relationship
    maximumSize:
      type: string
      format: uri
      description: Maximum capacity (value + unit) supported by the service. Links to a MemorySize entity.
      x-ngsi:
        type: Relationship
    storageConfiguration:
      type: string
      format: uri
      description: Attributes that are configurable at service instantiation. Links to a StorageConfiguration entity.
      x-ngsi:
        type: Relationship
    lifetimeManagement:
      type: integer
      description: Duration in hours data persists before external archival, deletion, or inaccessibility occurs.
      x-ngsi:
        type: Property
    versioning:
      type: boolean
      description: Whether versioning is available on this storage service.
      x-ngsi:
        type: Property
    storageConsistency:
      type: string
      description: Consistency model provided. Controlled-vocabulary value (ConsistencyType), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    dataViews:
      type: boolean
      description: Capacity to create logical data views presenting data subsets as logical entities.
      x-ngsi:
        type: Property
    multipleViews:
      type: boolean
      description: Capability for multiple views, e.g. viewing Objects as Files.
      x-ngsi:
        type: Property
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/StorageServiceOffering. A digital service available for order and offering storage capabilities. Subclass of InfrastructureServiceOffering per the Gaia-X ontology; inherited properties are documented on the InfrastructureServiceOffering model and not repeated here.
  required:
  - id
  - type
  - storageConfiguration
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Storage,ServiceOffering
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/StorageServiceOffering/schema.json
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

#### StorageServiceOffering NGSI-v2 key-values Example

Here is an example of a StorageServiceOffering in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:StorageServiceOffering:001",
  "type": "StorageServiceOffering",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/StorageServiceOffering/",
  "dataProvider": "Gaia-X AISBL",
  "minimumSize": "urn:ngsi-ld:MemorySize:1gb",
  "maximumSize": "urn:ngsi-ld:MemorySize:100tb",
  "storageConfiguration": "urn:ngsi-ld:StorageConfiguration:001",
  "lifetimeManagement": 8760,
  "versioning": true,
  "storageConsistency": "strong",
  "dataViews": true,
  "multipleViews": false
}
```

</details>

#### StorageServiceOffering NGSI-v2 normalized Example

Here is an example of a StorageServiceOffering in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:StorageServiceOffering:001",
  "type": "StorageServiceOffering",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/StorageServiceOffering/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "minimumSize": {
    "type": "URL",
    "value": "urn:ngsi-ld:MemorySize:1gb"
  },
  "maximumSize": {
    "type": "URL",
    "value": "urn:ngsi-ld:MemorySize:100tb"
  },
  "storageConfiguration": {
    "type": "URL",
    "value": "urn:ngsi-ld:StorageConfiguration:001"
  },
  "lifetimeManagement": {
    "type": "Number",
    "value": 8760
  },
  "versioning": {
    "type": "Boolean",
    "value": true
  },
  "storageConsistency": {
    "type": "Text",
    "value": "strong"
  },
  "dataViews": {
    "type": "Boolean",
    "value": true
  },
  "multipleViews": {
    "type": "Boolean",
    "value": false
  }
}
```

</details>

#### StorageServiceOffering NGSI-LD key-values Example

Here is an example of a StorageServiceOffering in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:StorageServiceOffering:001",
  "type": "StorageServiceOffering",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/StorageServiceOffering/",
  "dataProvider": "Gaia-X AISBL",
  "minimumSize": "urn:ngsi-ld:MemorySize:1gb",
  "maximumSize": "urn:ngsi-ld:MemorySize:100tb",
  "storageConfiguration": "urn:ngsi-ld:StorageConfiguration:001",
  "lifetimeManagement": 8760,
  "versioning": true,
  "storageConsistency": "strong",
  "dataViews": true,
  "multipleViews": false,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/StorageServiceOffering/context.jsonld"
  ]
}
```

</details>

#### StorageServiceOffering NGSI-LD normalized Example

Here is an example of a StorageServiceOffering in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:StorageServiceOffering:001",
  "type": "StorageServiceOffering",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/StorageServiceOffering/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "minimumSize": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:MemorySize:1gb"
  },
  "maximumSize": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:MemorySize:100tb"
  },
  "storageConfiguration": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:StorageConfiguration:001"
  },
  "lifetimeManagement": {
    "type": "Property",
    "value": 8760
  },
  "versioning": {
    "type": "Property",
    "value": true
  },
  "storageConsistency": {
    "type": "Property",
    "value": "strong"
  },
  "dataViews": {
    "type": "Property",
    "value": true
  },
  "multipleViews": {
    "type": "Property",
    "value": false
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/StorageServiceOffering/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DataProtectionPolicy
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/DataProtectionPolicy. A container class for various data protection features, such as backup or replication. This is an abstract root class with three concrete subclasses in the Gaia-X ontology: BackupPolicy, SnapshotPolicy, and ReplicationPolicy, each modeled as its own entity.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DataProtectionPolicy'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `protectionFrequency[string]`: Frequency at which data are captured/protected. Controlled-vocabulary value (ProtectionFrequency), enumeration not resolved in this pass.
- `protectionRetention[uri]`: How long captured/protected data are kept available. Links to a RetentionDuration entity.
- `protectionMethod[string]`: Method used to protect data, e.g. full copy, incremental. Controlled-vocabulary value (ProtectionMethod), enumeration not resolved in this pass.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `protectionFrequency`
- `protectionRetention`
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
DataProtectionPolicy:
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
      - DataProtectionPolicy
      description: NGSI-LD Entity type. It must be equal to 'DataProtectionPolicy'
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
    protectionFrequency:
      type: string
      description: Frequency at which data are captured/protected. Controlled-vocabulary value (ProtectionFrequency), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    protectionRetention:
      type: string
      format: uri
      description: How long captured/protected data are kept available. Links to a RetentionDuration entity.
      x-ngsi:
        type: Relationship
    protectionMethod:
      type: string
      description: Method used to protect data, e.g. full copy, incremental. Controlled-vocabulary value (ProtectionMethod), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
  type: object
  description: 'https://w3id.org/gaia-x/2.1.11#class/DataProtectionPolicy. A container class for various data protection features, such as backup or replication. This is an abstract root class with three concrete subclasses in the Gaia-X ontology: BackupPolicy, SnapshotPolicy, and ReplicationPolicy, each modeled as its own entity.'
  required:
  - id
  - type
  - protectionFrequency
  - protectionRetention
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Storage,Security
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataProtectionPolicy/schema.json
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

#### DataProtectionPolicy NGSI-v2 key-values Example

Here is an example of a DataProtectionPolicy in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataProtectionPolicy:001",
  "type": "DataProtectionPolicy",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/DataProtectionPolicy/",
  "dataProvider": "Gaia-X AISBL",
  "protectionFrequency": "Daily",
  "protectionRetention": "urn:ngsi-ld:RetentionDuration:001",
  "protectionMethod": "Full copy"
}
```

</details>

#### DataProtectionPolicy NGSI-v2 normalized Example

Here is an example of a DataProtectionPolicy in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataProtectionPolicy:001",
  "type": "DataProtectionPolicy",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/DataProtectionPolicy/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "protectionFrequency": {
    "type": "Text",
    "value": "Daily"
  },
  "protectionRetention": {
    "type": "URL",
    "value": "urn:ngsi-ld:RetentionDuration:001"
  },
  "protectionMethod": {
    "type": "Text",
    "value": "Full copy"
  }
}
```

</details>

#### DataProtectionPolicy NGSI-LD key-values Example

Here is an example of a DataProtectionPolicy in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataProtectionPolicy:001",
  "type": "DataProtectionPolicy",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/DataProtectionPolicy/",
  "dataProvider": "Gaia-X AISBL",
  "protectionFrequency": "Daily",
  "protectionRetention": "urn:ngsi-ld:RetentionDuration:001",
  "protectionMethod": "Full copy",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataProtectionPolicy/context.jsonld"
  ]
}
```

</details>

#### DataProtectionPolicy NGSI-LD normalized Example

Here is an example of a DataProtectionPolicy in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataProtectionPolicy:001",
  "type": "DataProtectionPolicy",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/DataProtectionPolicy/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "protectionFrequency": {
    "type": "Property",
    "value": "Daily"
  },
  "protectionRetention": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:RetentionDuration:001"
  },
  "protectionMethod": {
    "type": "Property",
    "value": "Full copy"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataProtectionPolicy/context.jsonld"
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

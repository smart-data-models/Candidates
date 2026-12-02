<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CPU
===========
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/CPU. Computational processing unit of virtual and physical machines. Subclass of Device per the Gaia-X ontology; inherited properties are documented on the Device model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CPU'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `cpuArchitecture[string]`: Architecture of CPU as defined per QEMU x86 definitions; non-listed architectures designated as 'other'. Controlled-vocabulary value (Architectures), enumeration not resolved in this pass.
- `cpuFlag[array]`: CPU flags as documented by lscpu per Linux kernel definitions; unlisted flags marked as 'other'.
- `smtEnabled[boolean]`: Whether simultaneous multithreading (SMT) or hyper-threading (HT) is active. Defaults to false.
- `numberOfCores[integer]`: Number of cores of the CPU.
- `numberOfThreads[integer]`: Number of threads of the CPU.
- `baseFrequency[uri]`: Base frequency of the CPU. Links to a Frequency entity.
- `boostFrequency[uri]`: Boost frequency of the CPU. Links to a Frequency entity.
- `lastLevelCacheSize[uri]`: Last Level Cache size of the CPU. Links to a MemorySize entity.
- `thermalDesignPower[uri]`: CPU Thermal Design Power. Links to a Power entity.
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
CPU:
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
      - CPU
      description: NGSI-LD Entity type. It must be equal to 'CPU'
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
    cpuArchitecture:
      type: string
      description: Architecture of CPU as defined per QEMU x86 definitions; non-listed architectures designated as 'other'. Controlled-vocabulary value (Architectures), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    cpuFlag:
      type: array
      items:
        type: string
      description: CPU flags as documented by lscpu per Linux kernel definitions; unlisted flags marked as 'other'.
      x-ngsi:
        type: Property
    smtEnabled:
      type: boolean
      description: Whether simultaneous multithreading (SMT) or hyper-threading (HT) is active. Defaults to false.
      x-ngsi:
        type: Property
    numberOfCores:
      type: integer
      minimum: 1
      description: Number of cores of the CPU.
      x-ngsi:
        type: Property
    numberOfThreads:
      type: integer
      minimum: 1
      description: Number of threads of the CPU.
      x-ngsi:
        type: Property
    baseFrequency:
      type: string
      format: uri
      description: Base frequency of the CPU. Links to a Frequency entity.
      x-ngsi:
        type: Relationship
    boostFrequency:
      type: string
      format: uri
      description: Boost frequency of the CPU. Links to a Frequency entity.
      x-ngsi:
        type: Relationship
    lastLevelCacheSize:
      type: string
      format: uri
      description: Last Level Cache size of the CPU. Links to a MemorySize entity.
      x-ngsi:
        type: Relationship
    thermalDesignPower:
      type: string
      format: uri
      description: CPU Thermal Design Power. Links to a Power entity.
      x-ngsi:
        type: Relationship
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/CPU. Computational processing unit of virtual and physical machines. Subclass of Device per the Gaia-X ontology; inherited properties are documented on the Device model and not repeated here.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Infrastructure,Compute
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/CPU/schema.json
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

#### CPU NGSI-v2 key-values Example

Here is an example of a CPU in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CPU:001",
  "type": "CPU",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/CPU/",
  "dataProvider": "Gaia-X AISBL",
  "cpuArchitecture": "x86_64",
  "cpuFlag": [
    "avx2",
    "sse4_2"
  ],
  "smtEnabled": true,
  "numberOfCores": 16,
  "numberOfThreads": 32,
  "baseFrequency": "urn:ngsi-ld:Frequency:cpu-base-001",
  "boostFrequency": "urn:ngsi-ld:Frequency:cpu-boost-001",
  "lastLevelCacheSize": "urn:ngsi-ld:MemorySize:32mb",
  "thermalDesignPower": "urn:ngsi-ld:Power:105w"
}
```

</details>

#### CPU NGSI-v2 normalized Example

Here is an example of a CPU in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CPU:001",
  "type": "CPU",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/CPU/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "cpuArchitecture": {
    "type": "Text",
    "value": "x86_64"
  },
  "cpuFlag": {
    "type": "StructuredValue",
    "value": [
      "avx2",
      "sse4_2"
    ]
  },
  "smtEnabled": {
    "type": "Boolean",
    "value": true
  },
  "numberOfCores": {
    "type": "Number",
    "value": 16
  },
  "numberOfThreads": {
    "type": "Number",
    "value": 32
  },
  "baseFrequency": {
    "type": "URL",
    "value": "urn:ngsi-ld:Frequency:cpu-base-001"
  },
  "boostFrequency": {
    "type": "URL",
    "value": "urn:ngsi-ld:Frequency:cpu-boost-001"
  },
  "lastLevelCacheSize": {
    "type": "URL",
    "value": "urn:ngsi-ld:MemorySize:32mb"
  },
  "thermalDesignPower": {
    "type": "URL",
    "value": "urn:ngsi-ld:Power:105w"
  }
}
```

</details>

#### CPU NGSI-LD key-values Example

Here is an example of a CPU in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CPU:001",
  "type": "CPU",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/CPU/",
  "dataProvider": "Gaia-X AISBL",
  "cpuArchitecture": "x86_64",
  "cpuFlag": [
    "avx2",
    "sse4_2"
  ],
  "smtEnabled": true,
  "numberOfCores": 16,
  "numberOfThreads": 32,
  "baseFrequency": "urn:ngsi-ld:Frequency:cpu-base-001",
  "boostFrequency": "urn:ngsi-ld:Frequency:cpu-boost-001",
  "lastLevelCacheSize": "urn:ngsi-ld:MemorySize:32mb",
  "thermalDesignPower": "urn:ngsi-ld:Power:105w",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/CPU/context.jsonld"
  ]
}
```

</details>

#### CPU NGSI-LD normalized Example

Here is an example of a CPU in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CPU:001",
  "type": "CPU",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/CPU/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "cpuArchitecture": {
    "type": "Property",
    "value": "x86_64"
  },
  "cpuFlag": {
    "type": "Property",
    "value": [
      "avx2",
      "sse4_2"
    ]
  },
  "smtEnabled": {
    "type": "Property",
    "value": true
  },
  "numberOfCores": {
    "type": "Property",
    "value": 16
  },
  "numberOfThreads": {
    "type": "Property",
    "value": 32
  },
  "baseFrequency": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Frequency:cpu-base-001"
  },
  "boostFrequency": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Frequency:cpu-boost-001"
  },
  "lastLevelCacheSize": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:MemorySize:32mb"
  },
  "thermalDesignPower": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Power:105w"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/CPU/context.jsonld"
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

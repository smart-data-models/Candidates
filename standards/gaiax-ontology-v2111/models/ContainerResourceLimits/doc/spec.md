<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ContainerResourceLimits
===============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/ContainerResourceLimits. InstantiationRequirements for containers (available resources and associated limits). Subclass of InstantiationRequirement per the Gaia-X ontology; inherited properties are documented on the InstantiationRequirement model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ContainerResourceLimits'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `cpuRequirements[uri]`: CPU requirements. Links to a CPU entity.
- `numberOfCoresLimit[integer]`: Limit to the number of cores usable by a container (expressed in millicores).
- `memoryRequirements[uri]`: Container memory requirements. Links to a Memory entity.
- `memoryLimit[uri]`: Container memory limits. Links to a MemorySize entity.
- `gpuRequirements[uri]`: Number of GPUs required. Links to a GPU entity.
- `gpuLimit[integer]`: GPU number limit.
- `confidential[boolean]`: Indicates whether the container is of confidential nature.
- `confidentialComputingTechnology[uri]`: Details with respect to confidential computing requirements. Links to a ConfidentialComputing entity.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `confidential`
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
ContainerResourceLimits:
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
      - ContainerResourceLimits
      description: NGSI-LD Entity type. It must be equal to 'ContainerResourceLimits'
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
    cpuRequirements:
      type: string
      format: uri
      description: CPU requirements. Links to a CPU entity.
      x-ngsi:
        type: Relationship
    numberOfCoresLimit:
      type: integer
      description: Limit to the number of cores usable by a container (expressed in millicores).
      x-ngsi:
        type: Property
    memoryRequirements:
      type: string
      format: uri
      description: Container memory requirements. Links to a Memory entity.
      x-ngsi:
        type: Relationship
    memoryLimit:
      type: string
      format: uri
      description: Container memory limits. Links to a MemorySize entity.
      x-ngsi:
        type: Relationship
    gpuRequirements:
      type: string
      format: uri
      description: Number of GPUs required. Links to a GPU entity.
      x-ngsi:
        type: Relationship
    gpuLimit:
      type: integer
      description: GPU number limit.
      x-ngsi:
        type: Property
    confidential:
      type: boolean
      description: Indicates whether the container is of confidential nature.
      x-ngsi:
        type: Property
    confidentialComputingTechnology:
      type: string
      format: uri
      description: Details with respect to confidential computing requirements. Links to a ConfidentialComputing entity.
      x-ngsi:
        type: Relationship
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/ContainerResourceLimits. InstantiationRequirements for containers (available resources and associated limits). Subclass of InstantiationRequirement per the Gaia-X ontology; inherited properties are documented on the InstantiationRequirement model and not repeated here.
  required:
  - id
  - type
  - confidential
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Compute,Container
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ContainerResourceLimits/schema.json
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

#### ContainerResourceLimits NGSI-v2 key-values Example

Here is an example of a ContainerResourceLimits in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ContainerResourceLimits:001",
  "type": "ContainerResourceLimits",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/ContainerResourceLimits/",
  "dataProvider": "Gaia-X AISBL",
  "cpuRequirements": "urn:ngsi-ld:CPU:001",
  "numberOfCoresLimit": 2000,
  "memoryRequirements": "urn:ngsi-ld:Memory:001",
  "memoryLimit": "urn:ngsi-ld:MemorySize:4gb",
  "gpuRequirements": "urn:ngsi-ld:GPU:001",
  "gpuLimit": 1,
  "confidential": false
}
```

</details>

#### ContainerResourceLimits NGSI-v2 normalized Example

Here is an example of a ContainerResourceLimits in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ContainerResourceLimits:001",
  "type": "ContainerResourceLimits",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/ContainerResourceLimits/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "cpuRequirements": {
    "type": "URL",
    "value": "urn:ngsi-ld:CPU:001"
  },
  "numberOfCoresLimit": {
    "type": "Number",
    "value": 2000
  },
  "memoryRequirements": {
    "type": "URL",
    "value": "urn:ngsi-ld:Memory:001"
  },
  "memoryLimit": {
    "type": "URL",
    "value": "urn:ngsi-ld:MemorySize:4gb"
  },
  "gpuRequirements": {
    "type": "URL",
    "value": "urn:ngsi-ld:GPU:001"
  },
  "gpuLimit": {
    "type": "Number",
    "value": 1
  },
  "confidential": {
    "type": "Boolean",
    "value": false
  }
}
```

</details>

#### ContainerResourceLimits NGSI-LD key-values Example

Here is an example of a ContainerResourceLimits in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ContainerResourceLimits:001",
  "type": "ContainerResourceLimits",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/ContainerResourceLimits/",
  "dataProvider": "Gaia-X AISBL",
  "cpuRequirements": "urn:ngsi-ld:CPU:001",
  "numberOfCoresLimit": 2000,
  "memoryRequirements": "urn:ngsi-ld:Memory:001",
  "memoryLimit": "urn:ngsi-ld:MemorySize:4gb",
  "gpuRequirements": "urn:ngsi-ld:GPU:001",
  "gpuLimit": 1,
  "confidential": false,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ContainerResourceLimits/context.jsonld"
  ]
}
```

</details>

#### ContainerResourceLimits NGSI-LD normalized Example

Here is an example of a ContainerResourceLimits in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ContainerResourceLimits:001",
  "type": "ContainerResourceLimits",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/ContainerResourceLimits/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "cpuRequirements": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CPU:001"
  },
  "numberOfCoresLimit": {
    "type": "Property",
    "value": 2000
  },
  "memoryRequirements": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Memory:001"
  },
  "memoryLimit": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:MemorySize:4gb"
  },
  "gpuRequirements": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:GPU:001"
  },
  "gpuLimit": {
    "type": "Property",
    "value": 1
  },
  "confidential": {
    "type": "Property",
    "value": false
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ContainerResourceLimits/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ServerFlavor
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/ServerFlavor. Description of the available hardware configuration, such as processor, ram and disk capacities, of a physical or virtual server that can be launched. Subclass of InstantiationRequirement per the Gaia-X ontology; inherited properties are documented on the InstantiationRequirement model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ServerFlavor'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `cpu[uri]`: Capabilities of the virtual CPUs available in the flavor. Links to a CpuCapabilities entity.
- `memory[uri]`: Defines how much memory the given flavor provides. Links to a MemoryCapabilities entity.
- `gpu[uri]`: GPU capabilities of the flavor. Links to a GPU entity.
- `network[string]`: Network capabilities of the flavor.
- `bootVolume[uri]`: Boot volume capabilities of the flavor. Links to a Disk entity.
- `additionalVolume[array]`: Additional volume capabilities of the flavor. Links to one or more Disk entities.
- `confidentialComputing[uri]`: Details with respect to confidential computing capabilities of the flavor. Links to a ConfidentialComputing entity.
- `hypervisor[uri]`: Hypervisor as Gaia-X software resource. Links to a Hypervisor entity.
- `hardwareAssistedVirtualization[boolean]`: Hardware-assisted virtualization enables full virtualization of unmodified guest operating systems in complete isolation by emulating complete hardware environments.
- `hwRngTypeOfFlavor[string]`: Type of physical phenomena the hardware random number generator (RNG) of this flavor is based on. Controlled-vocabulary value (RNGTypes), enumeration not resolved in this pass.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `bootVolume`
- `cpu`
- `id`
- `memory`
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
ServerFlavor:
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
      - ServerFlavor
      description: NGSI-LD Entity type. It must be equal to 'ServerFlavor'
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
    cpu:
      type: string
      format: uri
      description: Capabilities of the virtual CPUs available in the flavor. Links to a CpuCapabilities entity.
      x-ngsi:
        type: Relationship
    memory:
      type: string
      format: uri
      description: Defines how much memory the given flavor provides. Links to a MemoryCapabilities entity.
      x-ngsi:
        type: Relationship
    gpu:
      type: string
      format: uri
      description: GPU capabilities of the flavor. Links to a GPU entity.
      x-ngsi:
        type: Relationship
    network:
      type: string
      description: Network capabilities of the flavor.
      x-ngsi:
        type: Property
    bootVolume:
      type: string
      format: uri
      description: Boot volume capabilities of the flavor. Links to a Disk entity.
      x-ngsi:
        type: Relationship
    additionalVolume:
      type: array
      items:
        type: string
        format: uri
      description: Additional volume capabilities of the flavor. Links to one or more Disk entities.
      x-ngsi:
        type: Relationship
    confidentialComputing:
      type: string
      format: uri
      description: Details with respect to confidential computing capabilities of the flavor. Links to a ConfidentialComputing entity.
      x-ngsi:
        type: Relationship
    hypervisor:
      type: string
      format: uri
      description: Hypervisor as Gaia-X software resource. Links to a Hypervisor entity.
      x-ngsi:
        type: Relationship
    hardwareAssistedVirtualization:
      type: boolean
      description: Hardware-assisted virtualization enables full virtualization of unmodified guest operating systems in complete isolation by emulating complete hardware environments.
      x-ngsi:
        type: Property
    hwRngTypeOfFlavor:
      type: string
      description: Type of physical phenomena the hardware random number generator (RNG) of this flavor is based on. Controlled-vocabulary value (RNGTypes), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/ServerFlavor. Description of the available hardware configuration, such as processor, ram and disk capacities, of a physical or virtual server that can be launched. Subclass of InstantiationRequirement per the Gaia-X ontology; inherited properties are documented on the InstantiationRequirement model and not repeated here.
  required:
  - id
  - type
  - cpu
  - memory
  - bootVolume
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Compute,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ServerFlavor/schema.json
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

#### ServerFlavor NGSI-v2 key-values Example

Here is an example of a ServerFlavor in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServerFlavor:001",
  "type": "ServerFlavor",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/ServerFlavor/",
  "dataProvider": "Gaia-X AISBL",
  "cpu": "urn:ngsi-ld:CpuCapabilities:001",
  "memory": "urn:ngsi-ld:MemoryCapabilities:001",
  "gpu": "urn:ngsi-ld:GPU:001",
  "network": "up to 25 Gbps",
  "bootVolume": "urn:ngsi-ld:Disk:001",
  "additionalVolume": [
    "urn:ngsi-ld:Disk:002"
  ],
  "confidentialComputing": "urn:ngsi-ld:ConfidentialComputing:001",
  "hypervisor": "urn:ngsi-ld:Hypervisor:001",
  "hardwareAssistedVirtualization": true,
  "hwRngTypeOfFlavor": "thermal-noise"
}
```

</details>

#### ServerFlavor NGSI-v2 normalized Example

Here is an example of a ServerFlavor in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServerFlavor:001",
  "type": "ServerFlavor",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/ServerFlavor/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "cpu": {
    "type": "URL",
    "value": "urn:ngsi-ld:CpuCapabilities:001"
  },
  "memory": {
    "type": "URL",
    "value": "urn:ngsi-ld:MemoryCapabilities:001"
  },
  "gpu": {
    "type": "URL",
    "value": "urn:ngsi-ld:GPU:001"
  },
  "network": {
    "type": "Text",
    "value": "up to 25 Gbps"
  },
  "bootVolume": {
    "type": "URL",
    "value": "urn:ngsi-ld:Disk:001"
  },
  "additionalVolume": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Disk:002"
    ]
  },
  "confidentialComputing": {
    "type": "URL",
    "value": "urn:ngsi-ld:ConfidentialComputing:001"
  },
  "hypervisor": {
    "type": "URL",
    "value": "urn:ngsi-ld:Hypervisor:001"
  },
  "hardwareAssistedVirtualization": {
    "type": "Boolean",
    "value": true
  },
  "hwRngTypeOfFlavor": {
    "type": "Text",
    "value": "thermal-noise"
  }
}
```

</details>

#### ServerFlavor NGSI-LD key-values Example

Here is an example of a ServerFlavor in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServerFlavor:001",
  "type": "ServerFlavor",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/ServerFlavor/",
  "dataProvider": "Gaia-X AISBL",
  "cpu": "urn:ngsi-ld:CpuCapabilities:001",
  "memory": "urn:ngsi-ld:MemoryCapabilities:001",
  "gpu": "urn:ngsi-ld:GPU:001",
  "network": "up to 25 Gbps",
  "bootVolume": "urn:ngsi-ld:Disk:001",
  "additionalVolume": [
    "urn:ngsi-ld:Disk:002"
  ],
  "confidentialComputing": "urn:ngsi-ld:ConfidentialComputing:001",
  "hypervisor": "urn:ngsi-ld:Hypervisor:001",
  "hardwareAssistedVirtualization": true,
  "hwRngTypeOfFlavor": "thermal-noise",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ServerFlavor/context.jsonld"
  ]
}
```

</details>

#### ServerFlavor NGSI-LD normalized Example

Here is an example of a ServerFlavor in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServerFlavor:001",
  "type": "ServerFlavor",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/ServerFlavor/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "cpu": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CpuCapabilities:001"
  },
  "memory": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:MemoryCapabilities:001"
  },
  "gpu": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:GPU:001"
  },
  "network": {
    "type": "Property",
    "value": "up to 25 Gbps"
  },
  "bootVolume": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Disk:001"
  },
  "additionalVolume": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Disk:002"
    ]
  },
  "confidentialComputing": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ConfidentialComputing:001"
  },
  "hypervisor": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Hypervisor:001"
  },
  "hardwareAssistedVirtualization": {
    "type": "Property",
    "value": true
  },
  "hwRngTypeOfFlavor": {
    "type": "Property",
    "value": "thermal-noise"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ServerFlavor/context.jsonld"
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

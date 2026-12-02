<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Image
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/Image. A software piece that can be executed by a virtual or bare metal Compute service. It is a subclass of OperatingSystem and CodeArtifact in the source ontology; modeled here as a subclass of CodeArtifact per system_prompt.md single-parent guidance, inheriting CodeArtifact's (and transitively SoftwareResource's) properties, not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Image'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `fileSize[uri]`: Size of the image. Links to a MemorySize entity.
- `operatingSystem[uri]`: Resolvable link to the Gaia-X credential of the operating system offered by the image. Links to an OperatingSystem entity.
- `cpuReq[uri]`: CPU capabilities required to run the image. Links to a CPU entity.
- `gpuReq[uri]`: GPU capabilities required to run the image. Links to a GPU entity.
- `ramReq[uri]`: Minimal RAM size required to run the image. Links to a Memory entity.
- `videoRamSize[uri]`: Maximum RAM amount for the video image. Links to a MemorySize entity.
- `rootDiskReq[uri]`: Minimal root disk size required to run the image. Links to a Disk entity.
- `encryption[uri]`: Details on encryption of the image. Links to an Encryption entity.
- `secureBoot[boolean]`: If true, instances only start with valid software signatures.
- `vPMU[boolean]`: If true, virtual performance monitoring unit is enabled in the guest.
- `multiQueues[boolean]`: If true, one queue set is used for each virtual CPU.
- `updateStrategy[string]`: Provider's image update strategy details. Controlled-vocabulary value (UpdateStrategyEnum), enumeration not resolved in this pass.
- `licenseIncluded[boolean]`: Indicates if the service fee includes a commercial license.
- `maintenance[uri]`: Maintenance capabilities of the image OS vendor. Links to a MaintenanceSubscription entity.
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
Image:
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
      - Image
      description: NGSI-LD Entity type. It must be equal to 'Image'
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
    fileSize:
      type: string
      format: uri
      description: Size of the image. Links to a MemorySize entity.
      x-ngsi:
        type: Relationship
    operatingSystem:
      type: string
      format: uri
      description: Resolvable link to the Gaia-X credential of the operating system offered by the image. Links to an OperatingSystem entity.
      x-ngsi:
        type: Relationship
    cpuReq:
      type: string
      format: uri
      description: CPU capabilities required to run the image. Links to a CPU entity.
      x-ngsi:
        type: Relationship
    gpuReq:
      type: string
      format: uri
      description: GPU capabilities required to run the image. Links to a GPU entity.
      x-ngsi:
        type: Relationship
    ramReq:
      type: string
      format: uri
      description: Minimal RAM size required to run the image. Links to a Memory entity.
      x-ngsi:
        type: Relationship
    videoRamSize:
      type: string
      format: uri
      description: Maximum RAM amount for the video image. Links to a MemorySize entity.
      x-ngsi:
        type: Relationship
    rootDiskReq:
      type: string
      format: uri
      description: Minimal root disk size required to run the image. Links to a Disk entity.
      x-ngsi:
        type: Relationship
    encryption:
      type: string
      format: uri
      description: Details on encryption of the image. Links to an Encryption entity.
      x-ngsi:
        type: Relationship
    secureBoot:
      type: boolean
      description: If true, instances only start with valid software signatures.
      x-ngsi:
        type: Property
    vPMU:
      type: boolean
      description: If true, virtual performance monitoring unit is enabled in the guest.
      x-ngsi:
        type: Property
    multiQueues:
      type: boolean
      description: If true, one queue set is used for each virtual CPU.
      x-ngsi:
        type: Property
    updateStrategy:
      type: string
      description: Provider's image update strategy details. Controlled-vocabulary value (UpdateStrategyEnum), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    licenseIncluded:
      type: boolean
      description: Indicates if the service fee includes a commercial license.
      x-ngsi:
        type: Property
    maintenance:
      type: string
      format: uri
      description: Maintenance capabilities of the image OS vendor. Links to a MaintenanceSubscription entity.
      x-ngsi:
        type: Relationship
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/Image. A software piece that can be executed by a virtual or bare metal Compute service. It is a subclass of OperatingSystem and CodeArtifact in the source ontology; modeled here as a subclass of CodeArtifact per system_prompt.md single-parent guidance, inheriting CodeArtifact's (and transitively SoftwareResource's) properties, not repeated here.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Compute,Software
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/Image/schema.json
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

#### Image NGSI-v2 key-values Example

Here is an example of a Image in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Image:001",
  "type": "Image",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/Image/",
  "dataProvider": "Gaia-X AISBL",
  "fileSize": "urn:ngsi-ld:MemorySize:2gb",
  "operatingSystem": "urn:ngsi-ld:OperatingSystem:001",
  "cpuReq": "urn:ngsi-ld:CPU:001",
  "gpuReq": "urn:ngsi-ld:GPU:001",
  "ramReq": "urn:ngsi-ld:Memory:4gb",
  "videoRamSize": "urn:ngsi-ld:MemorySize:1gb",
  "rootDiskReq": "urn:ngsi-ld:Disk:001",
  "encryption": "urn:ngsi-ld:Encryption:001",
  "secureBoot": true,
  "vPMU": false,
  "multiQueues": true,
  "updateStrategy": "automatic-minor",
  "licenseIncluded": false,
  "maintenance": "urn:ngsi-ld:MaintenanceSubscription:001"
}
```

</details>

#### Image NGSI-v2 normalized Example

Here is an example of a Image in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Image:001",
  "type": "Image",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/Image/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "fileSize": {
    "type": "URL",
    "value": "urn:ngsi-ld:MemorySize:2gb"
  },
  "operatingSystem": {
    "type": "URL",
    "value": "urn:ngsi-ld:OperatingSystem:001"
  },
  "cpuReq": {
    "type": "URL",
    "value": "urn:ngsi-ld:CPU:001"
  },
  "gpuReq": {
    "type": "URL",
    "value": "urn:ngsi-ld:GPU:001"
  },
  "ramReq": {
    "type": "URL",
    "value": "urn:ngsi-ld:Memory:4gb"
  },
  "videoRamSize": {
    "type": "URL",
    "value": "urn:ngsi-ld:MemorySize:1gb"
  },
  "rootDiskReq": {
    "type": "URL",
    "value": "urn:ngsi-ld:Disk:001"
  },
  "encryption": {
    "type": "URL",
    "value": "urn:ngsi-ld:Encryption:001"
  },
  "secureBoot": {
    "type": "Boolean",
    "value": true
  },
  "vPMU": {
    "type": "Boolean",
    "value": false
  },
  "multiQueues": {
    "type": "Boolean",
    "value": true
  },
  "updateStrategy": {
    "type": "Text",
    "value": "automatic-minor"
  },
  "licenseIncluded": {
    "type": "Boolean",
    "value": false
  },
  "maintenance": {
    "type": "URL",
    "value": "urn:ngsi-ld:MaintenanceSubscription:001"
  }
}
```

</details>

#### Image NGSI-LD key-values Example

Here is an example of a Image in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Image:001",
  "type": "Image",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/Image/",
  "dataProvider": "Gaia-X AISBL",
  "fileSize": "urn:ngsi-ld:MemorySize:2gb",
  "operatingSystem": "urn:ngsi-ld:OperatingSystem:001",
  "cpuReq": "urn:ngsi-ld:CPU:001",
  "gpuReq": "urn:ngsi-ld:GPU:001",
  "ramReq": "urn:ngsi-ld:Memory:4gb",
  "videoRamSize": "urn:ngsi-ld:MemorySize:1gb",
  "rootDiskReq": "urn:ngsi-ld:Disk:001",
  "encryption": "urn:ngsi-ld:Encryption:001",
  "secureBoot": true,
  "vPMU": false,
  "multiQueues": true,
  "updateStrategy": "automatic-minor",
  "licenseIncluded": false,
  "maintenance": "urn:ngsi-ld:MaintenanceSubscription:001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/Image/context.jsonld"
  ]
}
```

</details>

#### Image NGSI-LD normalized Example

Here is an example of a Image in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Image:001",
  "type": "Image",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/Image/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "fileSize": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:MemorySize:2gb"
  },
  "operatingSystem": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OperatingSystem:001"
  },
  "cpuReq": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CPU:001"
  },
  "gpuReq": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:GPU:001"
  },
  "ramReq": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Memory:4gb"
  },
  "videoRamSize": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:MemorySize:1gb"
  },
  "rootDiskReq": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Disk:001"
  },
  "encryption": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Encryption:001"
  },
  "secureBoot": {
    "type": "Property",
    "value": true
  },
  "vPMU": {
    "type": "Property",
    "value": false
  },
  "multiQueues": {
    "type": "Property",
    "value": true
  },
  "updateStrategy": {
    "type": "Property",
    "value": "automatic-minor"
  },
  "licenseIncluded": {
    "type": "Property",
    "value": false
  },
  "maintenance": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:MaintenanceSubscription:001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/Image/context.jsonld"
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

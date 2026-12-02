<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VMImage
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/VMImage. Image for virtual machines. Subclass of Image per the Gaia-X ontology; inherited properties are documented on the Image model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VMImage'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `vmImageDiskFormat[string]`: Disk format of the VM image. Default 'RAW'. Controlled-vocabulary value (VMDiskType), enumeration not resolved in this pass.
- `hypervisorType[string]`: Hypervisor type required by the image. Controlled-vocabulary value (HypervisorType), enumeration not resolved in this pass.
- `firmwareType[string]`: Type of firmware with which guests are booted. Controlled-vocabulary value (FirmType), enumeration not resolved in this pass.
- `hwRngTypeOfImage[string]`: Type of physical phenomena the hardware random number generator (RNG) this image prefers is based on. Controlled-vocabulary value (RNGTypes), enumeration not resolved in this pass.
- `watchDogAction[string]`: The action to be performed if the server hangs. Controlled-vocabulary value (WatchDogActions), enumeration not resolved in this pass.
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
VMImage:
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
      - VMImage
      description: NGSI-LD Entity type. It must be equal to 'VMImage'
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
    vmImageDiskFormat:
      type: string
      description: Disk format of the VM image. Default 'RAW'. Controlled-vocabulary value (VMDiskType), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    hypervisorType:
      type: string
      description: Hypervisor type required by the image. Controlled-vocabulary value (HypervisorType), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    firmwareType:
      type: string
      description: Type of firmware with which guests are booted. Controlled-vocabulary value (FirmType), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    hwRngTypeOfImage:
      type: string
      description: Type of physical phenomena the hardware random number generator (RNG) this image prefers is based on. Controlled-vocabulary value (RNGTypes), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    watchDogAction:
      type: string
      description: The action to be performed if the server hangs. Controlled-vocabulary value (WatchDogActions), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/VMImage. Image for virtual machines. Subclass of Image per the Gaia-X ontology; inherited properties are documented on the Image model and not repeated here.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Compute,Software
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/VMImage/schema.json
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

#### VMImage NGSI-v2 key-values Example

Here is an example of a VMImage in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VMImage:001",
  "type": "VMImage",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/VMImage/",
  "dataProvider": "Gaia-X AISBL",
  "vmImageDiskFormat": "qcow2",
  "hypervisorType": "KVM",
  "firmwareType": "UEFI",
  "hwRngTypeOfImage": "thermal-noise",
  "watchDogAction": "reset"
}
```

</details>

#### VMImage NGSI-v2 normalized Example

Here is an example of a VMImage in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VMImage:001",
  "type": "VMImage",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/VMImage/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "vmImageDiskFormat": {
    "type": "Text",
    "value": "qcow2"
  },
  "hypervisorType": {
    "type": "Text",
    "value": "KVM"
  },
  "firmwareType": {
    "type": "Text",
    "value": "UEFI"
  },
  "hwRngTypeOfImage": {
    "type": "Text",
    "value": "thermal-noise"
  },
  "watchDogAction": {
    "type": "Text",
    "value": "reset"
  }
}
```

</details>

#### VMImage NGSI-LD key-values Example

Here is an example of a VMImage in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VMImage:001",
  "type": "VMImage",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/VMImage/",
  "dataProvider": "Gaia-X AISBL",
  "vmImageDiskFormat": "qcow2",
  "hypervisorType": "KVM",
  "firmwareType": "UEFI",
  "hwRngTypeOfImage": "thermal-noise",
  "watchDogAction": "reset",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/VMImage/context.jsonld"
  ]
}
```

</details>

#### VMImage NGSI-LD normalized Example

Here is an example of a VMImage in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VMImage:001",
  "type": "VMImage",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/VMImage/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "vmImageDiskFormat": {
    "type": "Property",
    "value": "qcow2"
  },
  "hypervisorType": {
    "type": "Property",
    "value": "KVM"
  },
  "firmwareType": {
    "type": "Property",
    "value": "UEFI"
  },
  "hwRngTypeOfImage": {
    "type": "Property",
    "value": "thermal-noise"
  },
  "watchDogAction": {
    "type": "Property",
    "value": "reset"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/VMImage/context.jsonld"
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

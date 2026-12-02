<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PowerProfile
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/PowerProfile. A way to model curves of power and energy over time, which also provides definitions for the modelling of power scheduling including alternative plans. With a PowerProfile, a device (or power sequences server) exposes the power sequences that are potentially relevant for the CEM (or power sequences client). Subclass of Profile (https://saref.etsi.org/core/Profile, not itself translated in this candidate).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PowerProfile'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `consistsOf[uri]`: Relationship to AlternativesGroup.
- `belongsTo[uri]`: A relationship identifying the ownership of an entity. In particular, a slot belongs to a power sequence, a power sequence belongs to an alternative, an alternative belongs to a power profile, a power profile belongs to a device. Relationship to Device.
- `nodeRemoteControllable[boolean]`: Indicates whether the power profile of a device is configured for remote control (e.g., by an energy management system).This refers to the selection chosen by the user on the remote control feature of the device. If nodeRemoteControllable is equal to FALSE, all the supported power sequences shall set the sequenceRemoteControllable property to FALSE. If nodeRemoteControllable is equal to TRUE, at least one power sequence shall be remotely controllable by setting the sequenceRemoteControllable property to TRUE.
- `supportsReselection[boolean]`: If set toTRUE, the power profile of a device does not restrict the number of power sequence re-selections by the CEM, i.e. within a given alternative the CEM may first choose one power sequence, alter the selection by configuring another sequence later on, then alter the selection again, etc. (provided the process rules and data still permit configuration). If supportsReselection is set to FALSE, the device permits the CEM to select a power sequence of an alternative only once.
- `supportsSingleSlotSchedulingOnly[boolean]`: If set toTRUE, the power profile of a device does NOT permit the modification of more than one slot per configuration command.
- `totalSequencesCountMax[integer]`: Represents the total number of power sequences supported by the power profile of a device
- `hasPowerSequenceContainer[uri]`: The various power sequence containers contained within an S2 Power Profile. The containers have to executed one after the other. Each container contains various Power Sequence anong which the EMS can choose the appropriate Power Sequence for the current energy demands. Relationship to PowerSequenceContainer.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `nodeRemoteControllable`
- `supportsReselection`
- `supportsSingleSlotSchedulingOnly`
- `totalSequencesCountMax`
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
PowerProfile:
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
      - PowerProfile
      description: NGSI-LD Entity type. It must be equal to 'PowerProfile'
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
    consistsOf:
      type: string
      format: uri
      description: Relationship to AlternativesGroup.
      x-ngsi:
        type: Relationship
    belongsTo:
      type: string
      format: uri
      description: A relationship identifying the ownership of an entity. In particular, a slot belongs to a power sequence, a power sequence belongs to an alternative, an alternative belongs to a power profile, a power profile belongs to a device. Relationship to Device.
      x-ngsi:
        type: Relationship
    nodeRemoteControllable:
      type: boolean
      description: Indicates whether the power profile of a device is configured for remote control (e.g., by an energy management system).This refers to the selection chosen by the user on the remote control feature of the device. If nodeRemoteControllable is equal to FALSE, all the supported power sequences shall set the sequenceRemoteControllable property to FALSE. If nodeRemoteControllable is equal to TRUE, at least one power sequence shall be remotely controllable by setting the sequenceRemoteControllable property to TRUE.
      x-ngsi:
        type: Property
    supportsReselection:
      type: boolean
      description: If set toTRUE, the power profile of a device does not restrict the number of power sequence re-selections by the CEM, i.e. within a given alternative the CEM may first choose one power sequence, alter the selection by configuring another sequence later on, then alter the selection again, etc. (provided the process rules and data still permit configuration). If supportsReselection is set to FALSE, the device permits the CEM to select a power sequence of an alternative only once.
      x-ngsi:
        type: Property
    supportsSingleSlotSchedulingOnly:
      type: boolean
      description: If set toTRUE, the power profile of a device does NOT permit the modification of more than one slot per configuration command.
      x-ngsi:
        type: Property
    totalSequencesCountMax:
      type: integer
      description: Represents the total number of power sequences supported by the power profile of a device
      x-ngsi:
        type: Property
    hasPowerSequenceContainer:
      type: string
      format: uri
      description: The various power sequence containers contained within an S2 Power Profile. The containers have to executed one after the other. Each container contains various Power Sequence anong which the EMS can choose the appropriate Power Sequence for the current energy demands. Relationship to PowerSequenceContainer.
      x-ngsi:
        type: Relationship
  type: object
  description: https://saref.etsi.org/saref4ener/PowerProfile. A way to model curves of power and energy over time, which also provides definitions for the modelling of power scheduling including alternative plans. With a PowerProfile, a device (or power sequences server) exposes the power sequences that are potentially relevant for the CEM (or power sequences client). Subclass of Profile (https://saref.etsi.org/core/Profile, not itself translated in this candidate).
  required:
  - id
  - type
  - nodeRemoteControllable
  - supportsReselection
  - supportsSingleSlotSchedulingOnly
  - totalSequencesCountMax
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,FlexibilityProfile
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerProfile/schema.json
  x-license-url: https://spdx.org/licenses/BSD-3-Clause.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### PowerProfile NGSI-v2 key-values Example

Here is an example of a PowerProfile in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerProfile:001",
  "type": "PowerProfile",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "consistsOf": "urn:ngsi-ld:AlternativesGroup:001",
  "belongsTo": "urn:ngsi-ld:Device:001",
  "nodeRemoteControllable": true,
  "supportsReselection": true,
  "supportsSingleSlotSchedulingOnly": true,
  "totalSequencesCountMax": 3,
  "hasPowerSequenceContainer": "urn:ngsi-ld:PowerSequenceContainer:001"
}
```

</details>

#### PowerProfile NGSI-v2 normalized Example

Here is an example of a PowerProfile in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerProfile:001",
  "type": "PowerProfile",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4ener/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "ETSI"
  },
  "consistsOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:AlternativesGroup:001"
  },
  "belongsTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:Device:001"
  },
  "nodeRemoteControllable": {
    "type": "Boolean",
    "value": true
  },
  "supportsReselection": {
    "type": "Boolean",
    "value": true
  },
  "supportsSingleSlotSchedulingOnly": {
    "type": "Boolean",
    "value": true
  },
  "totalSequencesCountMax": {
    "type": "Number",
    "value": 3
  },
  "hasPowerSequenceContainer": {
    "type": "URL",
    "value": "urn:ngsi-ld:PowerSequenceContainer:001"
  }
}
```

</details>

#### PowerProfile NGSI-LD key-values Example

Here is an example of a PowerProfile in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerProfile:001",
  "type": "PowerProfile",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "consistsOf": "urn:ngsi-ld:AlternativesGroup:001",
  "belongsTo": "urn:ngsi-ld:Device:001",
  "nodeRemoteControllable": true,
  "supportsReselection": true,
  "supportsSingleSlotSchedulingOnly": true,
  "totalSequencesCountMax": 3,
  "hasPowerSequenceContainer": "urn:ngsi-ld:PowerSequenceContainer:001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerProfile/context.jsonld"
  ]
}
```

</details>

#### PowerProfile NGSI-LD normalized Example

Here is an example of a PowerProfile in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerProfile:001",
  "type": "PowerProfile",
  "dateCreated": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4ener/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "ETSI"
  },
  "consistsOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:AlternativesGroup:001"
  },
  "belongsTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Device:001"
  },
  "nodeRemoteControllable": {
    "type": "Property",
    "value": true
  },
  "supportsReselection": {
    "type": "Property",
    "value": true
  },
  "supportsSingleSlotSchedulingOnly": {
    "type": "Property",
    "value": true
  },
  "totalSequencesCountMax": {
    "type": "Property",
    "value": 3
  },
  "hasPowerSequenceContainer": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PowerSequenceContainer:001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerProfile/context.jsonld"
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

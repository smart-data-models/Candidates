<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PowerSequenceContainer
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/PowerSequenceContainer. A container containing the various Power Sequences among which the EMS may choose for the appropriate Power Sequence at a given time. Subclass of Thing (http://www.w3.org/2002/07/owl#Thing, not itself translated in this candidate).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PowerSequenceContainer'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasPowerSequence[uri]`: The various Sequences contained in a Power Sequence Container among which the EMS can choose the proper PowerSequence for the current energy demands. Relationship to PowerSequence.
- `hasPowerSequenceStatus[string]`: This property indicates the current status of this Power Sequence. Controlled vocabulary (PowerSequenceStatus).
- `progress[string]`: Time that has passed since the selected sequence has started. A value must be provided, unless no sequence has been selected or the selected sequence hasn't started yet. ISO 8601 duration (e.g. 'PT30M').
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
PowerSequenceContainer:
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
      - PowerSequenceContainer
      description: NGSI-LD Entity type. It must be equal to 'PowerSequenceContainer'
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
    hasPowerSequence:
      type: string
      format: uri
      description: The various Sequences contained in a Power Sequence Container among which the EMS can choose the proper PowerSequence for the current energy demands. Relationship to PowerSequence.
      x-ngsi:
        type: Relationship
    hasPowerSequenceStatus:
      type: string
      enum:
      - Aborted
      - Executing
      - Finished
      - Interrupted
      - NotScheduled
      description: This property indicates the current status of this Power Sequence. Controlled vocabulary (PowerSequenceStatus).
      x-ngsi:
        type: Property
    progress:
      type: string
      description: Time that has passed since the selected sequence has started. A value must be provided, unless no sequence has been selected or the selected sequence hasn't started yet. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4ener/PowerSequenceContainer. A container containing the various Power Sequences among which the EMS may choose for the appropriate Power Sequence at a given time. Subclass of Thing (http://www.w3.org/2002/07/owl#Thing, not itself translated in this candidate).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,PowerSequenceStructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerSequenceContainer/schema.json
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

#### PowerSequenceContainer NGSI-v2 key-values Example

Here is an example of a PowerSequenceContainer in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerSequenceContainer:001",
  "type": "PowerSequenceContainer",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasPowerSequence": "urn:ngsi-ld:PowerSequence:001",
  "hasPowerSequenceStatus": "Executing",
  "progress": "PT30M"
}
```

</details>

#### PowerSequenceContainer NGSI-v2 normalized Example

Here is an example of a PowerSequenceContainer in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerSequenceContainer:001",
  "type": "PowerSequenceContainer",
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
  "hasPowerSequence": {
    "type": "URL",
    "value": "urn:ngsi-ld:PowerSequence:001"
  },
  "hasPowerSequenceStatus": {
    "type": "Text",
    "value": "Executing"
  },
  "progress": {
    "type": "Text",
    "value": "PT30M"
  }
}
```

</details>

#### PowerSequenceContainer NGSI-LD key-values Example

Here is an example of a PowerSequenceContainer in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerSequenceContainer:001",
  "type": "PowerSequenceContainer",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasPowerSequence": "urn:ngsi-ld:PowerSequence:001",
  "hasPowerSequenceStatus": "Executing",
  "progress": "PT30M",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerSequenceContainer/context.jsonld"
  ]
}
```

</details>

#### PowerSequenceContainer NGSI-LD normalized Example

Here is an example of a PowerSequenceContainer in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerSequenceContainer:001",
  "type": "PowerSequenceContainer",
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
  "hasPowerSequence": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PowerSequence:001"
  },
  "hasPowerSequenceStatus": {
    "type": "Property",
    "value": "Executing"
  },
  "progress": {
    "type": "Property",
    "value": "PT30M"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerSequenceContainer/context.jsonld"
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

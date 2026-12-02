<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PPBCInstruction
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/PPBCInstruction. An instruction for a Power Profile Based Flexibility Profile. Subclass of FlexibilityInstruction per the SAREF4ENER ontology; inherited properties are documented on the FlexibilityInstruction model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PPBCInstruction'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `relatesToPowerProfile[uri]`: ID of the PPBC.PowerProfileDefinition of which the PPBC.PowerSequence is being selected and scheduled by the CEM. Relationship to PowerProfile.
- `relatesToPowerProfileSequence[uri]`: ID of the PPBC.PowerSequence that is being selected and scheduled by the CEM. Relationship to PowerSequence.
- `relatesToPowerProfileSequenceContainer[uri]`: ID of the PPBC.PowerSequnceContainer of which the PPBC.PowerSequence is being selected and scheduled by the CEM. Relationship to PowerSequenceContainer.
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
PPBCInstruction:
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
      - PPBCInstruction
      description: NGSI-LD Entity type. It must be equal to 'PPBCInstruction'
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
    relatesToPowerProfile:
      type: string
      format: uri
      description: ID of the PPBC.PowerProfileDefinition of which the PPBC.PowerSequence is being selected and scheduled by the CEM. Relationship to PowerProfile.
      x-ngsi:
        type: Relationship
    relatesToPowerProfileSequence:
      type: string
      format: uri
      description: ID of the PPBC.PowerSequence that is being selected and scheduled by the CEM. Relationship to PowerSequence.
      x-ngsi:
        type: Relationship
    relatesToPowerProfileSequenceContainer:
      type: string
      format: uri
      description: ID of the PPBC.PowerSequnceContainer of which the PPBC.PowerSequence is being selected and scheduled by the CEM. Relationship to PowerSequenceContainer.
      x-ngsi:
        type: Relationship
  type: object
  description: https://saref.etsi.org/saref4ener/PPBCInstruction. An instruction for a Power Profile Based Flexibility Profile. Subclass of FlexibilityInstruction per the SAREF4ENER ontology; inherited properties are documented on the FlexibilityInstruction model and not repeated here.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,FlexibilityInstructions
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PPBCInstruction/schema.json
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

#### PPBCInstruction NGSI-v2 key-values Example

Here is an example of a PPBCInstruction in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PPBCInstruction:001",
  "type": "PPBCInstruction",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "relatesToPowerProfile": "urn:ngsi-ld:PowerProfile:001",
  "relatesToPowerProfileSequence": "urn:ngsi-ld:PowerSequence:001",
  "relatesToPowerProfileSequenceContainer": "urn:ngsi-ld:PowerSequenceContainer:001"
}
```

</details>

#### PPBCInstruction NGSI-v2 normalized Example

Here is an example of a PPBCInstruction in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PPBCInstruction:001",
  "type": "PPBCInstruction",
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
  "relatesToPowerProfile": {
    "type": "URL",
    "value": "urn:ngsi-ld:PowerProfile:001"
  },
  "relatesToPowerProfileSequence": {
    "type": "URL",
    "value": "urn:ngsi-ld:PowerSequence:001"
  },
  "relatesToPowerProfileSequenceContainer": {
    "type": "URL",
    "value": "urn:ngsi-ld:PowerSequenceContainer:001"
  }
}
```

</details>

#### PPBCInstruction NGSI-LD key-values Example

Here is an example of a PPBCInstruction in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PPBCInstruction:001",
  "type": "PPBCInstruction",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "relatesToPowerProfile": "urn:ngsi-ld:PowerProfile:001",
  "relatesToPowerProfileSequence": "urn:ngsi-ld:PowerSequence:001",
  "relatesToPowerProfileSequenceContainer": "urn:ngsi-ld:PowerSequenceContainer:001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PPBCInstruction/context.jsonld"
  ]
}
```

</details>

#### PPBCInstruction NGSI-LD normalized Example

Here is an example of a PPBCInstruction in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PPBCInstruction:001",
  "type": "PPBCInstruction",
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
  "relatesToPowerProfile": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PowerProfile:001"
  },
  "relatesToPowerProfileSequence": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PowerSequence:001"
  },
  "relatesToPowerProfileSequenceContainer": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PowerSequenceContainer:001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PPBCInstruction/context.jsonld"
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

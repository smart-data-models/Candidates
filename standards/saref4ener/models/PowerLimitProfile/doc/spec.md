<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PowerLimitProfile
=========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/PowerLimitProfile. This profile describes the energy flexibility of a device via a set of power limits, following the SPINE documentation Subclass of FlexibilityProfile per the SAREF4ENER ontology; inherited properties are documented on the FlexibilityProfile model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PowerLimitProfile'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `isBoundTo[uri]`: The relationship between a device and its contractual power limit Relationship to ContractualPowerLimit.
- `isLimitedWith[uri]`: The relationship between device and failsafe power limit Relationship to FailsafePowerLimit.
- `isProtectedBy[uri]`: The relationship between the device and the nominal power limit Relationship to NominalPowerLimit.
- `receivesPowerLimit[uri]`: The relationship between a power limit profile and the power limit it has received for its device to follow Relationship to PowerLimit.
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
PowerLimitProfile:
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
      - PowerLimitProfile
      description: NGSI-LD Entity type. It must be equal to 'PowerLimitProfile'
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
    isBoundTo:
      type: string
      format: uri
      description: The relationship between a device and its contractual power limit Relationship to ContractualPowerLimit.
      x-ngsi:
        type: Relationship
    isLimitedWith:
      type: string
      format: uri
      description: The relationship between device and failsafe power limit Relationship to FailsafePowerLimit.
      x-ngsi:
        type: Relationship
    isProtectedBy:
      type: string
      format: uri
      description: The relationship between the device and the nominal power limit Relationship to NominalPowerLimit.
      x-ngsi:
        type: Relationship
    receivesPowerLimit:
      type: string
      format: uri
      description: The relationship between a power limit profile and the power limit it has received for its device to follow Relationship to PowerLimit.
      x-ngsi:
        type: Relationship
  type: object
  description: https://saref.etsi.org/saref4ener/PowerLimitProfile. This profile describes the energy flexibility of a device via a set of power limits, following the SPINE documentation Subclass of FlexibilityProfile per the SAREF4ENER ontology; inherited properties are documented on the FlexibilityProfile model and not repeated here.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,FlexibilityProfile
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerLimitProfile/schema.json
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

#### PowerLimitProfile NGSI-v2 key-values Example

Here is an example of a PowerLimitProfile in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerLimitProfile:001",
  "type": "PowerLimitProfile",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "isBoundTo": "urn:ngsi-ld:ContractualPowerLimit:001",
  "isLimitedWith": "urn:ngsi-ld:FailsafePowerLimit:001",
  "isProtectedBy": "urn:ngsi-ld:NominalPowerLimit:001",
  "receivesPowerLimit": "urn:ngsi-ld:PowerLimit:001"
}
```

</details>

#### PowerLimitProfile NGSI-v2 normalized Example

Here is an example of a PowerLimitProfile in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerLimitProfile:001",
  "type": "PowerLimitProfile",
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
  "isBoundTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:ContractualPowerLimit:001"
  },
  "isLimitedWith": {
    "type": "URL",
    "value": "urn:ngsi-ld:FailsafePowerLimit:001"
  },
  "isProtectedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:NominalPowerLimit:001"
  },
  "receivesPowerLimit": {
    "type": "URL",
    "value": "urn:ngsi-ld:PowerLimit:001"
  }
}
```

</details>

#### PowerLimitProfile NGSI-LD key-values Example

Here is an example of a PowerLimitProfile in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerLimitProfile:001",
  "type": "PowerLimitProfile",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "isBoundTo": "urn:ngsi-ld:ContractualPowerLimit:001",
  "isLimitedWith": "urn:ngsi-ld:FailsafePowerLimit:001",
  "isProtectedBy": "urn:ngsi-ld:NominalPowerLimit:001",
  "receivesPowerLimit": "urn:ngsi-ld:PowerLimit:001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerLimitProfile/context.jsonld"
  ]
}
```

</details>

#### PowerLimitProfile NGSI-LD normalized Example

Here is an example of a PowerLimitProfile in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerLimitProfile:001",
  "type": "PowerLimitProfile",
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
  "isBoundTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ContractualPowerLimit:001"
  },
  "isLimitedWith": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:FailsafePowerLimit:001"
  },
  "isProtectedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NominalPowerLimit:001"
  },
  "receivesPowerLimit": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PowerLimit:001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerLimitProfile/context.jsonld"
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

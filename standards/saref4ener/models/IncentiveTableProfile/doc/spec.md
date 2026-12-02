<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: IncentiveTableProfile
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/IncentiveTableProfile. This flexibility profile describes the usage of an incentive table to describe an incentive type in the form of costs (relative or absolute), CO2 emissions or renewable energy percentage that can be associated to power values (expressed as a time-series of power data-points). Subclass of FlexibilityProfile per the SAREF4ENER ontology; inherited properties are documented on the FlexibilityProfile model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'IncentiveTableProfile'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `isChangeable[boolean]`: A relationship indicating that this element can be changed by its operator. The boolean value indicates whether it is indeed changeable. In the SAREF4ENER extension this property is intended for PowerLimits and IncentiveTable elements, such as the IncentiveTableProfile, IncentiveTableSlot, and the IncentiveTableTier.
- `requiresUpdate[boolean]`: The relationship between the incentive table element and the boolean data indicating whether the incentive table requires an update. In the SAREF4ENER extension this property is intended for the following classes: - IncentiveTableProfile - IncentiveTableTier - IncentiveTableSlot
- `hasScopeType[string]`: The relationship between the incentive table and the scope type Controlled vocabulary (ScopeType).
- `hasPowerPlan[uri]`: A reference to a power plan indicating the preliminary or committed usage of the energy smart device for a specific period. Relationship to PowerPlan.
- `hasTier[string]`: The relationship between the incentive table and the tiers it consists of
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
IncentiveTableProfile:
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
      - IncentiveTableProfile
      description: NGSI-LD Entity type. It must be equal to 'IncentiveTableProfile'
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
    isChangeable:
      type: boolean
      description: A relationship indicating that this element can be changed by its operator. The boolean value indicates whether it is indeed changeable. In the SAREF4ENER extension this property is intended for PowerLimits and IncentiveTable elements, such as the IncentiveTableProfile, IncentiveTableSlot, and the IncentiveTableTier.
      x-ngsi:
        type: Property
    requiresUpdate:
      type: boolean
      description: 'The relationship between the incentive table element and the boolean data indicating whether the incentive table requires an update. In the SAREF4ENER extension this property is intended for the following classes: - IncentiveTableProfile - IncentiveTableTier - IncentiveTableSlot'
      x-ngsi:
        type: Property
    hasScopeType:
      type: string
      enum:
      - Committed
      - Preliminary
      description: The relationship between the incentive table and the scope type Controlled vocabulary (ScopeType).
      x-ngsi:
        type: Property
    hasPowerPlan:
      type: string
      format: uri
      description: A reference to a power plan indicating the preliminary or committed usage of the energy smart device for a specific period. Relationship to PowerPlan.
      x-ngsi:
        type: Relationship
    hasTier:
      type: string
      description: The relationship between the incentive table and the tiers it consists of
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4ener/IncentiveTableProfile. This flexibility profile describes the usage of an incentive table to describe an incentive type in the form of costs (relative or absolute), CO2 emissions or renewable energy percentage that can be associated to power values (expressed as a time-series of power data-points). Subclass of FlexibilityProfile per the SAREF4ENER ontology; inherited properties are documented on the FlexibilityProfile model and not repeated here.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,FlexibilityProfile
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/IncentiveTableProfile/schema.json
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

#### IncentiveTableProfile NGSI-v2 key-values Example

Here is an example of a IncentiveTableProfile in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IncentiveTableProfile:001",
  "type": "IncentiveTableProfile",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "isChangeable": true,
  "requiresUpdate": true,
  "hasScopeType": "Committed",
  "hasPowerPlan": "urn:ngsi-ld:PowerPlan:001",
  "hasTier": "example-hasTier"
}
```

</details>

#### IncentiveTableProfile NGSI-v2 normalized Example

Here is an example of a IncentiveTableProfile in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IncentiveTableProfile:001",
  "type": "IncentiveTableProfile",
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
  "isChangeable": {
    "type": "Boolean",
    "value": true
  },
  "requiresUpdate": {
    "type": "Boolean",
    "value": true
  },
  "hasScopeType": {
    "type": "Text",
    "value": "Committed"
  },
  "hasPowerPlan": {
    "type": "URL",
    "value": "urn:ngsi-ld:PowerPlan:001"
  },
  "hasTier": {
    "type": "Text",
    "value": "example-hasTier"
  }
}
```

</details>

#### IncentiveTableProfile NGSI-LD key-values Example

Here is an example of a IncentiveTableProfile in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IncentiveTableProfile:001",
  "type": "IncentiveTableProfile",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "isChangeable": true,
  "requiresUpdate": true,
  "hasScopeType": "Committed",
  "hasPowerPlan": "urn:ngsi-ld:PowerPlan:001",
  "hasTier": "example-hasTier",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/IncentiveTableProfile/context.jsonld"
  ]
}
```

</details>

#### IncentiveTableProfile NGSI-LD normalized Example

Here is an example of a IncentiveTableProfile in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IncentiveTableProfile:001",
  "type": "IncentiveTableProfile",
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
  "isChangeable": {
    "type": "Property",
    "value": true
  },
  "requiresUpdate": {
    "type": "Property",
    "value": true
  },
  "hasScopeType": {
    "type": "Property",
    "value": "Committed"
  },
  "hasPowerPlan": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PowerPlan:001"
  },
  "hasTier": {
    "type": "Property",
    "value": "example-hasTier"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/IncentiveTableProfile/context.jsonld"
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

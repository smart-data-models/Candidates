<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PowerLimit
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/PowerLimit. A power limit is defined as the maximum value for power consumption and/or production that must not be exceeded by e.g. a (group of) device(s), a building, or also a district. Subclass of AllowedLimitRange per the SAREF4ENER ontology; inherited properties are documented on the AllowedLimitRange model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PowerLimit'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `isChangeable[boolean]`: A relationship indicating that this element can be changed by its operator. The boolean value indicates whether it is indeed changeable. In the SAREF4ENER extension this property is intended for PowerLimits and IncentiveTable elements, such as the IncentiveTableProfile, IncentiveTableSlot, and the IncentiveTableTier.
- `isObligatory[boolean]`: A relationship between the power limit and the boolean value indicating whether the power limit is obligatory
- `hasPowerLimitConsumptionMax[object]`: The relationship between the power limit and the value indicating the max limit consumption. Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.
  - `value[number]`: Numeric value.
  - `unitCode[string]`: Unit of measure code (UN/CEFACT common code where applicable).
- `hasPowerLimitProductionMax[object]`: The relationship between the power limit and the value indicating the max limit production. Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.
  - `value[number]`: Numeric value.
  - `unitCode[string]`: Unit of measure code (UN/CEFACT common code where applicable).
- `hasPowerLimitState[string]`: The relationship between the power limit state and its state (active/ inactive).
- `hasPowerLimitDuration[string]`: The relationship between the power limit and its duration. Power limit may come with a time period of validity based on duration ISO 8601 duration (e.g. 'PT30M').
- `isActive[boolean]`: Indicates whether the power limit is currently active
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
PowerLimit:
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
      - PowerLimit
      description: NGSI-LD Entity type. It must be equal to 'PowerLimit'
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
    isObligatory:
      type: boolean
      description: A relationship between the power limit and the boolean value indicating whether the power limit is obligatory
      x-ngsi:
        type: Property
    hasPowerLimitConsumptionMax:
      type: object
      properties:
        value:
          type: number
          description: Numeric value.
        unitCode:
          type: string
          description: Unit of measure code (UN/CEFACT common code where applicable).
      description: 'The relationship between the power limit and the value indicating the max limit consumption. Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.'
      x-ngsi:
        type: Property
    hasPowerLimitProductionMax:
      type: object
      properties:
        value:
          type: number
          description: Numeric value.
        unitCode:
          type: string
          description: Unit of measure code (UN/CEFACT common code where applicable).
      description: 'The relationship between the power limit and the value indicating the max limit production. Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.'
      x-ngsi:
        type: Property
    hasPowerLimitState:
      type: string
      description: The relationship between the power limit state and its state (active/ inactive).
      x-ngsi:
        type: Property
    hasPowerLimitDuration:
      type: string
      description: The relationship between the power limit and its duration. Power limit may come with a time period of validity based on duration ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    isActive:
      type: boolean
      description: Indicates whether the power limit is currently active
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4ener/PowerLimit. A power limit is defined as the maximum value for power consumption and/or production that must not be exceeded by e.g. a (group of) device(s), a building, or also a district. Subclass of AllowedLimitRange per the SAREF4ENER ontology; inherited properties are documented on the AllowedLimitRange model and not repeated here.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,PowerLimitation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerLimit/schema.json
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

#### PowerLimit NGSI-v2 key-values Example

Here is an example of a PowerLimit in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerLimit:001",
  "type": "PowerLimit",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "isChangeable": true,
  "isObligatory": true,
  "hasPowerLimitConsumptionMax": {
    "value": 2.5,
    "unitCode": "KWH"
  },
  "hasPowerLimitProductionMax": {
    "value": 2.5,
    "unitCode": "KWH"
  },
  "hasPowerLimitState": "example-hasPowerLimitState",
  "hasPowerLimitDuration": "PT30M",
  "isActive": true
}
```

</details>

#### PowerLimit NGSI-v2 normalized Example

Here is an example of a PowerLimit in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerLimit:001",
  "type": "PowerLimit",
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
  "isObligatory": {
    "type": "Boolean",
    "value": true
  },
  "hasPowerLimitConsumptionMax": {
    "type": "StructuredValue",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  },
  "hasPowerLimitProductionMax": {
    "type": "StructuredValue",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  },
  "hasPowerLimitState": {
    "type": "Text",
    "value": "example-hasPowerLimitState"
  },
  "hasPowerLimitDuration": {
    "type": "Text",
    "value": "PT30M"
  },
  "isActive": {
    "type": "Boolean",
    "value": true
  }
}
```

</details>

#### PowerLimit NGSI-LD key-values Example

Here is an example of a PowerLimit in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerLimit:001",
  "type": "PowerLimit",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "isChangeable": true,
  "isObligatory": true,
  "hasPowerLimitConsumptionMax": {
    "value": 2.5,
    "unitCode": "KWH"
  },
  "hasPowerLimitProductionMax": {
    "value": 2.5,
    "unitCode": "KWH"
  },
  "hasPowerLimitState": "example-hasPowerLimitState",
  "hasPowerLimitDuration": "PT30M",
  "isActive": true,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerLimit/context.jsonld"
  ]
}
```

</details>

#### PowerLimit NGSI-LD normalized Example

Here is an example of a PowerLimit in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerLimit:001",
  "type": "PowerLimit",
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
  "isObligatory": {
    "type": "Property",
    "value": true
  },
  "hasPowerLimitConsumptionMax": {
    "type": "Property",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  },
  "hasPowerLimitProductionMax": {
    "type": "Property",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  },
  "hasPowerLimitState": {
    "type": "Property",
    "value": "example-hasPowerLimitState"
  },
  "hasPowerLimitDuration": {
    "type": "Property",
    "value": "PT30M"
  },
  "isActive": {
    "type": "Property",
    "value": true
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerLimit/context.jsonld"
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

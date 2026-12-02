<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ContractualPowerLimit
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/ContractualPowerLimit. The contractual power limit of a device Subclass of PowerLimit per the SAREF4ENER ontology; inherited properties are documented on the PowerLimit model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ContractualPowerLimit'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasContractualConsumptionMax[object]`: The relationship between the contractual power limit and the value indicating the max limit consumption. Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.
  - `value[number]`: Numeric value.
  - `unitCode[string]`: Unit of measure code (UN/CEFACT common code where applicable).
- `hasContractualProductionMax[object]`: The relationship between the contractual power limit and the value indicating the max limit production. Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.
  - `value[number]`: Numeric value.
  - `unitCode[string]`: Unit of measure code (UN/CEFACT common code where applicable).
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
ContractualPowerLimit:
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
      - ContractualPowerLimit
      description: NGSI-LD Entity type. It must be equal to 'ContractualPowerLimit'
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
    hasContractualConsumptionMax:
      type: object
      properties:
        value:
          type: number
          description: Numeric value.
        unitCode:
          type: string
          description: Unit of measure code (UN/CEFACT common code where applicable).
      description: 'The relationship between the contractual power limit and the value indicating the max limit consumption. Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.'
      x-ngsi:
        type: Property
    hasContractualProductionMax:
      type: object
      properties:
        value:
          type: number
          description: Numeric value.
        unitCode:
          type: string
          description: Unit of measure code (UN/CEFACT common code where applicable).
      description: 'The relationship between the contractual power limit and the value indicating the max limit production. Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.'
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4ener/ContractualPowerLimit. The contractual power limit of a device Subclass of PowerLimit per the SAREF4ENER ontology; inherited properties are documented on the PowerLimit model and not repeated here.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,PowerLimitation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/ContractualPowerLimit/schema.json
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

#### ContractualPowerLimit NGSI-v2 key-values Example

Here is an example of a ContractualPowerLimit in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ContractualPowerLimit:001",
  "type": "ContractualPowerLimit",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasContractualConsumptionMax": {
    "value": 2.5,
    "unitCode": "KWH"
  },
  "hasContractualProductionMax": {
    "value": 2.5,
    "unitCode": "KWH"
  }
}
```

</details>

#### ContractualPowerLimit NGSI-v2 normalized Example

Here is an example of a ContractualPowerLimit in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ContractualPowerLimit:001",
  "type": "ContractualPowerLimit",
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
  "hasContractualConsumptionMax": {
    "type": "StructuredValue",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  },
  "hasContractualProductionMax": {
    "type": "StructuredValue",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  }
}
```

</details>

#### ContractualPowerLimit NGSI-LD key-values Example

Here is an example of a ContractualPowerLimit in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ContractualPowerLimit:001",
  "type": "ContractualPowerLimit",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasContractualConsumptionMax": {
    "value": 2.5,
    "unitCode": "KWH"
  },
  "hasContractualProductionMax": {
    "value": 2.5,
    "unitCode": "KWH"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/ContractualPowerLimit/context.jsonld"
  ]
}
```

</details>

#### ContractualPowerLimit NGSI-LD normalized Example

Here is an example of a ContractualPowerLimit in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ContractualPowerLimit:001",
  "type": "ContractualPowerLimit",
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
  "hasContractualConsumptionMax": {
    "type": "Property",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  },
  "hasContractualProductionMax": {
    "type": "Property",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/ContractualPowerLimit/context.jsonld"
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

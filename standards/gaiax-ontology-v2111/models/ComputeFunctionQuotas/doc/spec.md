<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ComputeFunctionQuotas
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/ComputeFunctionQuotas. Attributes describing quotas for compute functions.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ComputeFunctionQuotas'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `functionMaximumNumber[integer]`: Maximum number of functions that can be created.
- `functionStorageLimit[uri]`: Storage limit for deployed functions. Links to a MemorySize entity.
- `functionTimeLimit[uri]`: Maximum execution time for a function. Links to a Time entity.
- `functionMemoryLimit[uri]`: Maximum amount of memory usable by a function. Links to a MemorySize entity.
- `functionSizeLimit[uri]`: Maximum size of a deployed function. Links to a MemorySize entity.
- `functionConcurrencyLimit[integer]`: Maximum number of concurrent executions of a function.
- `functionRequestSizeLimit[uri]`: Maximum size for an incoming request (or triggering event) for a function. Links to a MemorySize entity.
- `functionResponseSizeLimit[uri]`: Maximum size for a function response. Links to a MemorySize entity.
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
ComputeFunctionQuotas:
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
      - ComputeFunctionQuotas
      description: NGSI-LD Entity type. It must be equal to 'ComputeFunctionQuotas'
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
    functionMaximumNumber:
      type: integer
      description: Maximum number of functions that can be created.
      x-ngsi:
        type: Property
    functionStorageLimit:
      type: string
      format: uri
      description: Storage limit for deployed functions. Links to a MemorySize entity.
      x-ngsi:
        type: Relationship
    functionTimeLimit:
      type: string
      format: uri
      description: Maximum execution time for a function. Links to a Time entity.
      x-ngsi:
        type: Relationship
    functionMemoryLimit:
      type: string
      format: uri
      description: Maximum amount of memory usable by a function. Links to a MemorySize entity.
      x-ngsi:
        type: Relationship
    functionSizeLimit:
      type: string
      format: uri
      description: Maximum size of a deployed function. Links to a MemorySize entity.
      x-ngsi:
        type: Relationship
    functionConcurrencyLimit:
      type: integer
      description: Maximum number of concurrent executions of a function.
      x-ngsi:
        type: Property
    functionRequestSizeLimit:
      type: string
      format: uri
      description: Maximum size for an incoming request (or triggering event) for a function. Links to a MemorySize entity.
      x-ngsi:
        type: Relationship
    functionResponseSizeLimit:
      type: string
      format: uri
      description: Maximum size for a function response. Links to a MemorySize entity.
      x-ngsi:
        type: Relationship
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/ComputeFunctionQuotas. Attributes describing quotas for compute functions.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Compute,FaaS
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ComputeFunctionQuotas/schema.json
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

#### ComputeFunctionQuotas NGSI-v2 key-values Example

Here is an example of a ComputeFunctionQuotas in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ComputeFunctionQuotas:001",
  "type": "ComputeFunctionQuotas",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/ComputeFunctionQuotas/",
  "dataProvider": "Gaia-X AISBL",
  "functionMaximumNumber": 1000,
  "functionStorageLimit": "urn:ngsi-ld:MemorySize:512mb",
  "functionTimeLimit": "urn:ngsi-ld:Time:15min",
  "functionMemoryLimit": "urn:ngsi-ld:MemorySize:3008mb",
  "functionSizeLimit": "urn:ngsi-ld:MemorySize:250mb",
  "functionConcurrencyLimit": 1000,
  "functionRequestSizeLimit": "urn:ngsi-ld:MemorySize:6mb",
  "functionResponseSizeLimit": "urn:ngsi-ld:MemorySize:6mb"
}
```

</details>

#### ComputeFunctionQuotas NGSI-v2 normalized Example

Here is an example of a ComputeFunctionQuotas in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ComputeFunctionQuotas:001",
  "type": "ComputeFunctionQuotas",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/ComputeFunctionQuotas/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "functionMaximumNumber": {
    "type": "Number",
    "value": 1000
  },
  "functionStorageLimit": {
    "type": "URL",
    "value": "urn:ngsi-ld:MemorySize:512mb"
  },
  "functionTimeLimit": {
    "type": "URL",
    "value": "urn:ngsi-ld:Time:15min"
  },
  "functionMemoryLimit": {
    "type": "URL",
    "value": "urn:ngsi-ld:MemorySize:3008mb"
  },
  "functionSizeLimit": {
    "type": "URL",
    "value": "urn:ngsi-ld:MemorySize:250mb"
  },
  "functionConcurrencyLimit": {
    "type": "Number",
    "value": 1000
  },
  "functionRequestSizeLimit": {
    "type": "URL",
    "value": "urn:ngsi-ld:MemorySize:6mb"
  },
  "functionResponseSizeLimit": {
    "type": "URL",
    "value": "urn:ngsi-ld:MemorySize:6mb"
  }
}
```

</details>

#### ComputeFunctionQuotas NGSI-LD key-values Example

Here is an example of a ComputeFunctionQuotas in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ComputeFunctionQuotas:001",
  "type": "ComputeFunctionQuotas",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/ComputeFunctionQuotas/",
  "dataProvider": "Gaia-X AISBL",
  "functionMaximumNumber": 1000,
  "functionStorageLimit": "urn:ngsi-ld:MemorySize:512mb",
  "functionTimeLimit": "urn:ngsi-ld:Time:15min",
  "functionMemoryLimit": "urn:ngsi-ld:MemorySize:3008mb",
  "functionSizeLimit": "urn:ngsi-ld:MemorySize:250mb",
  "functionConcurrencyLimit": 1000,
  "functionRequestSizeLimit": "urn:ngsi-ld:MemorySize:6mb",
  "functionResponseSizeLimit": "urn:ngsi-ld:MemorySize:6mb",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ComputeFunctionQuotas/context.jsonld"
  ]
}
```

</details>

#### ComputeFunctionQuotas NGSI-LD normalized Example

Here is an example of a ComputeFunctionQuotas in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ComputeFunctionQuotas:001",
  "type": "ComputeFunctionQuotas",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/ComputeFunctionQuotas/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "functionMaximumNumber": {
    "type": "Property",
    "value": 1000
  },
  "functionStorageLimit": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:MemorySize:512mb"
  },
  "functionTimeLimit": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Time:15min"
  },
  "functionMemoryLimit": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:MemorySize:3008mb"
  },
  "functionSizeLimit": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:MemorySize:250mb"
  },
  "functionConcurrencyLimit": {
    "type": "Property",
    "value": 1000
  },
  "functionRequestSizeLimit": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:MemorySize:6mb"
  },
  "functionResponseSizeLimit": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:MemorySize:6mb"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ComputeFunctionQuotas/context.jsonld"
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

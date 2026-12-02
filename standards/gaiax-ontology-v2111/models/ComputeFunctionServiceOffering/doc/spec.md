<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ComputeFunctionServiceOffering
======================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/ComputeFunctionServiceOffering. A digital service available for order and providing compute functions capabilities. Subclass of ComputeServiceOffering per the Gaia-X ontology; inherited properties are documented on the ComputeServiceOffering model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ComputeFunctionServiceOffering'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `computeFunctionConfiguration[uri]`: Attributes configurable at service instantiation. Links to a ComputeFunctionConfiguration entity.
- `computeFunctionDebugTools[boolean]`: Indicates whether the service includes debugging tools.
- `computeFunctionEditor[boolean]`: Indicates whether the service includes a code editor.
- `computeFunctionAllowQuota[boolean]`: Indicates whether the service allows defining resource quotas for functions (typically memory).
- `computeFunctionAllowTimeout[boolean]`: Indicates whether the service allows defining timeouts for functions.
- `computeFunctionAllowVersioning[boolean]`: Indicates whether the service allows code versioning for functions.
- `computeFunctionAllowAutoScaling[boolean]`: Indicates whether the service supports auto-scaling of functions.
- `computeFunctionAllowFSMount[boolean]`: Indicates whether the service supports mounting and using external file systems in functions.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `computeFunctionConfiguration`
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
ComputeFunctionServiceOffering:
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
      - ComputeFunctionServiceOffering
      description: NGSI-LD Entity type. It must be equal to 'ComputeFunctionServiceOffering'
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
    computeFunctionConfiguration:
      type: string
      format: uri
      description: Attributes configurable at service instantiation. Links to a ComputeFunctionConfiguration entity.
      x-ngsi:
        type: Relationship
    computeFunctionDebugTools:
      type: boolean
      description: Indicates whether the service includes debugging tools.
      x-ngsi:
        type: Property
    computeFunctionEditor:
      type: boolean
      description: Indicates whether the service includes a code editor.
      x-ngsi:
        type: Property
    computeFunctionAllowQuota:
      type: boolean
      description: Indicates whether the service allows defining resource quotas for functions (typically memory).
      x-ngsi:
        type: Property
    computeFunctionAllowTimeout:
      type: boolean
      description: Indicates whether the service allows defining timeouts for functions.
      x-ngsi:
        type: Property
    computeFunctionAllowVersioning:
      type: boolean
      description: Indicates whether the service allows code versioning for functions.
      x-ngsi:
        type: Property
    computeFunctionAllowAutoScaling:
      type: boolean
      description: Indicates whether the service supports auto-scaling of functions.
      x-ngsi:
        type: Property
    computeFunctionAllowFSMount:
      type: boolean
      description: Indicates whether the service supports mounting and using external file systems in functions.
      x-ngsi:
        type: Property
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/ComputeFunctionServiceOffering. A digital service available for order and providing compute functions capabilities. Subclass of ComputeServiceOffering per the Gaia-X ontology; inherited properties are documented on the ComputeServiceOffering model and not repeated here.
  required:
  - id
  - type
  - computeFunctionConfiguration
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Compute,FaaS,ServiceOffering
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ComputeFunctionServiceOffering/schema.json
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

#### ComputeFunctionServiceOffering NGSI-v2 key-values Example

Here is an example of a ComputeFunctionServiceOffering in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ComputeFunctionServiceOffering:001",
  "type": "ComputeFunctionServiceOffering",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/ComputeFunctionServiceOffering/",
  "dataProvider": "Gaia-X AISBL",
  "computeFunctionConfiguration": "urn:ngsi-ld:ComputeFunctionConfiguration:001",
  "computeFunctionDebugTools": true,
  "computeFunctionEditor": true,
  "computeFunctionAllowQuota": true,
  "computeFunctionAllowTimeout": true,
  "computeFunctionAllowVersioning": true,
  "computeFunctionAllowAutoScaling": true,
  "computeFunctionAllowFSMount": false
}
```

</details>

#### ComputeFunctionServiceOffering NGSI-v2 normalized Example

Here is an example of a ComputeFunctionServiceOffering in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ComputeFunctionServiceOffering:001",
  "type": "ComputeFunctionServiceOffering",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/ComputeFunctionServiceOffering/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "computeFunctionConfiguration": {
    "type": "URL",
    "value": "urn:ngsi-ld:ComputeFunctionConfiguration:001"
  },
  "computeFunctionDebugTools": {
    "type": "Boolean",
    "value": true
  },
  "computeFunctionEditor": {
    "type": "Boolean",
    "value": true
  },
  "computeFunctionAllowQuota": {
    "type": "Boolean",
    "value": true
  },
  "computeFunctionAllowTimeout": {
    "type": "Boolean",
    "value": true
  },
  "computeFunctionAllowVersioning": {
    "type": "Boolean",
    "value": true
  },
  "computeFunctionAllowAutoScaling": {
    "type": "Boolean",
    "value": true
  },
  "computeFunctionAllowFSMount": {
    "type": "Boolean",
    "value": false
  }
}
```

</details>

#### ComputeFunctionServiceOffering NGSI-LD key-values Example

Here is an example of a ComputeFunctionServiceOffering in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ComputeFunctionServiceOffering:001",
  "type": "ComputeFunctionServiceOffering",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/ComputeFunctionServiceOffering/",
  "dataProvider": "Gaia-X AISBL",
  "computeFunctionConfiguration": "urn:ngsi-ld:ComputeFunctionConfiguration:001",
  "computeFunctionDebugTools": true,
  "computeFunctionEditor": true,
  "computeFunctionAllowQuota": true,
  "computeFunctionAllowTimeout": true,
  "computeFunctionAllowVersioning": true,
  "computeFunctionAllowAutoScaling": true,
  "computeFunctionAllowFSMount": false,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ComputeFunctionServiceOffering/context.jsonld"
  ]
}
```

</details>

#### ComputeFunctionServiceOffering NGSI-LD normalized Example

Here is an example of a ComputeFunctionServiceOffering in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ComputeFunctionServiceOffering:001",
  "type": "ComputeFunctionServiceOffering",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/ComputeFunctionServiceOffering/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "computeFunctionConfiguration": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ComputeFunctionConfiguration:001"
  },
  "computeFunctionDebugTools": {
    "type": "Property",
    "value": true
  },
  "computeFunctionEditor": {
    "type": "Property",
    "value": true
  },
  "computeFunctionAllowQuota": {
    "type": "Property",
    "value": true
  },
  "computeFunctionAllowTimeout": {
    "type": "Property",
    "value": true
  },
  "computeFunctionAllowVersioning": {
    "type": "Property",
    "value": true
  },
  "computeFunctionAllowAutoScaling": {
    "type": "Property",
    "value": true
  },
  "computeFunctionAllowFSMount": {
    "type": "Property",
    "value": false
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ComputeFunctionServiceOffering/context.jsonld"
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

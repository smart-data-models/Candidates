<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DataProductConfigurationParameter
=========================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/DataProductConfigurationParameter. A configuration parameter enabling a Data Product consumer to define the scope/extent of a service instance.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DataProductConfigurationParameter'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `parameterName[string]`: Human readable name.
- `parameterDescription[string]`: A short textual description.
- `parameterAdmissibleValues[array]`: A textual description of the possible values and their meaning/scope.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `parameterAdmissibleValues`
- `parameterDescription`
- `parameterName`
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
DataProductConfigurationParameter:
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
      - DataProductConfigurationParameter
      description: NGSI-LD Entity type. It must be equal to 'DataProductConfigurationParameter'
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
    parameterName:
      type: string
      description: Human readable name.
      x-ngsi:
        type: Property
    parameterDescription:
      type: string
      description: A short textual description.
      x-ngsi:
        type: Property
    parameterAdmissibleValues:
      type: array
      items:
        type: string
      description: A textual description of the possible values and their meaning/scope.
      x-ngsi:
        type: Property
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/DataProductConfigurationParameter. A configuration parameter enabling a Data Product consumer to define the scope/extent of a service instance.
  required:
  - id
  - type
  - parameterName
  - parameterDescription
  - parameterAdmissibleValues
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,DataProduct
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataProductConfigurationParameter/schema.json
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

#### DataProductConfigurationParameter NGSI-v2 key-values Example

Here is an example of a DataProductConfigurationParameter in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataProductConfigurationParameter:001",
  "type": "DataProductConfigurationParameter",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/DataProductConfigurationParameter/",
  "dataProvider": "Gaia-X AISBL",
  "parameterName": "region",
  "parameterDescription": "Geographic region to scope the data extract to.",
  "parameterAdmissibleValues": [
    "EU",
    "DE",
    "FR"
  ]
}
```

</details>

#### DataProductConfigurationParameter NGSI-v2 normalized Example

Here is an example of a DataProductConfigurationParameter in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataProductConfigurationParameter:001",
  "type": "DataProductConfigurationParameter",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/DataProductConfigurationParameter/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "parameterName": {
    "type": "Text",
    "value": "region"
  },
  "parameterDescription": {
    "type": "Text",
    "value": "Geographic region to scope the data extract to."
  },
  "parameterAdmissibleValues": {
    "type": "StructuredValue",
    "value": [
      "EU",
      "DE",
      "FR"
    ]
  }
}
```

</details>

#### DataProductConfigurationParameter NGSI-LD key-values Example

Here is an example of a DataProductConfigurationParameter in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataProductConfigurationParameter:001",
  "type": "DataProductConfigurationParameter",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/DataProductConfigurationParameter/",
  "dataProvider": "Gaia-X AISBL",
  "parameterName": "region",
  "parameterDescription": "Geographic region to scope the data extract to.",
  "parameterAdmissibleValues": [
    "EU",
    "DE",
    "FR"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataProductConfigurationParameter/context.jsonld"
  ]
}
```

</details>

#### DataProductConfigurationParameter NGSI-LD normalized Example

Here is an example of a DataProductConfigurationParameter in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataProductConfigurationParameter:001",
  "type": "DataProductConfigurationParameter",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/DataProductConfigurationParameter/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "parameterName": {
    "type": "Property",
    "value": "region"
  },
  "parameterDescription": {
    "type": "Property",
    "value": "Geographic region to scope the data extract to."
  },
  "parameterAdmissibleValues": {
    "type": "Property",
    "value": [
      "EU",
      "DE",
      "FR"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataProductConfigurationParameter/context.jsonld"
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

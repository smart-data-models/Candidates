<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DataProductDescription
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/DataProductDescription. The full description of the Data Product service offering.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DataProductDescription'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `dataSets[array]`: Description of the data sets provided by the Data Product, using DCAT-3 form.
- `dataProductConfigurationParameters[array]`: The parameters enabling definition of the scope/extent of the service instance. Links to one or more DataProductConfigurationParameter entities.
- `dataLicense[uri]`: List of data access and data usage constraints defined by the data Rights Holder. Links to a DataLicense entity.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `dataProductConfigurationParameters`
- `dataSets`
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
DataProductDescription:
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
      - DataProductDescription
      description: NGSI-LD Entity type. It must be equal to 'DataProductDescription'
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
    dataSets:
      type: array
      items:
        type: string
      description: Description of the data sets provided by the Data Product, using DCAT-3 form.
      x-ngsi:
        type: Property
    dataProductConfigurationParameters:
      type: array
      items:
        type: string
        format: uri
      description: The parameters enabling definition of the scope/extent of the service instance. Links to one or more DataProductConfigurationParameter entities.
      x-ngsi:
        type: Relationship
    dataLicense:
      type: string
      format: uri
      description: List of data access and data usage constraints defined by the data Rights Holder. Links to a DataLicense entity.
      x-ngsi:
        type: Relationship
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/DataProductDescription. The full description of the Data Product service offering.
  required:
  - id
  - type
  - dataSets
  - dataProductConfigurationParameters
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,DataProduct
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataProductDescription/schema.json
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

#### DataProductDescription NGSI-v2 key-values Example

Here is an example of a DataProductDescription in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataProductDescription:001",
  "type": "DataProductDescription",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/DataProductDescription/",
  "dataProvider": "Gaia-X AISBL",
  "dataSets": [
    "EU air-quality sensor readings, DCAT-3 dataset description"
  ],
  "dataProductConfigurationParameters": [
    "urn:ngsi-ld:DataProductConfigurationParameter:001"
  ],
  "dataLicense": "urn:ngsi-ld:DataLicense:001"
}
```

</details>

#### DataProductDescription NGSI-v2 normalized Example

Here is an example of a DataProductDescription in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataProductDescription:001",
  "type": "DataProductDescription",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/DataProductDescription/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "dataSets": {
    "type": "StructuredValue",
    "value": [
      "EU air-quality sensor readings, DCAT-3 dataset description"
    ]
  },
  "dataProductConfigurationParameters": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:DataProductConfigurationParameter:001"
    ]
  },
  "dataLicense": {
    "type": "URL",
    "value": "urn:ngsi-ld:DataLicense:001"
  }
}
```

</details>

#### DataProductDescription NGSI-LD key-values Example

Here is an example of a DataProductDescription in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataProductDescription:001",
  "type": "DataProductDescription",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/DataProductDescription/",
  "dataProvider": "Gaia-X AISBL",
  "dataSets": [
    "EU air-quality sensor readings, DCAT-3 dataset description"
  ],
  "dataProductConfigurationParameters": [
    "urn:ngsi-ld:DataProductConfigurationParameter:001"
  ],
  "dataLicense": "urn:ngsi-ld:DataLicense:001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataProductDescription/context.jsonld"
  ]
}
```

</details>

#### DataProductDescription NGSI-LD normalized Example

Here is an example of a DataProductDescription in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataProductDescription:001",
  "type": "DataProductDescription",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/DataProductDescription/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "dataSets": {
    "type": "Property",
    "value": [
      "EU air-quality sensor readings, DCAT-3 dataset description"
    ]
  },
  "dataProductConfigurationParameters": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:DataProductConfigurationParameter:001"
    ]
  },
  "dataLicense": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DataLicense:001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataProductDescription/context.jsonld"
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

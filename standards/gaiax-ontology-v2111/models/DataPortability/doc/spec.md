<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DataPortability
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/DataPortability. Which resource of the service offering is concerned by this data portability measure. For example, backup files, stored personal data, infrastructure description file (IaaS), etc.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DataPortability'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `resource[string]`: Resource of the service offering concerned by data portability.
- `contactInformation[uri]`: Allows providing a specific provider contact point for data portability. Links to a ContactInformation entity.
- `means[array]`: Means used to transfer the customer's stored data to another provider.
- `documentations[array]`: Documentation(s) explaining how data portability can be done.
- `legalDocument[uri]`: Legal document describing the data portability agreement between the Provider and the Customer. Links to a LegalDocument entity.
- `deletionMethods[array]`: Methods used to delete the customer's data.
- `deletionTimeframe[string]`: Timeframe within which the customer's data will be deleted.
- `formats[array]`: Technical formats for Provider support in importation/exportation processes.
- `pricing[uri]`: Link to the service's pricing page.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `deletionMethods`
- `deletionTimeframe`
- `documentations`
- `formats`
- `id`
- `legalDocument`
- `means`
- `pricing`
- `resource`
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
DataPortability:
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
      - DataPortability
      description: NGSI-LD Entity type. It must be equal to 'DataPortability'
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
    resource:
      type: string
      description: Resource of the service offering concerned by data portability.
      x-ngsi:
        type: Property
    contactInformation:
      type: string
      format: uri
      description: Allows providing a specific provider contact point for data portability. Links to a ContactInformation entity.
      x-ngsi:
        type: Relationship
    means:
      type: array
      items:
        type: string
      description: Means used to transfer the customer's stored data to another provider.
      x-ngsi:
        type: Property
    documentations:
      type: array
      items:
        type: string
        format: uri
      description: Documentation(s) explaining how data portability can be done.
      x-ngsi:
        type: Property
    legalDocument:
      type: string
      format: uri
      description: Legal document describing the data portability agreement between the Provider and the Customer. Links to a LegalDocument entity.
      x-ngsi:
        type: Relationship
    deletionMethods:
      type: array
      items:
        type: string
      description: Methods used to delete the customer's data.
      x-ngsi:
        type: Property
    deletionTimeframe:
      type: string
      description: Timeframe within which the customer's data will be deleted.
      x-ngsi:
        type: Property
    formats:
      type: array
      items:
        type: string
      description: Technical formats for Provider support in importation/exportation processes.
      x-ngsi:
        type: Property
    pricing:
      type: string
      format: uri
      description: Link to the service's pricing page.
      x-ngsi:
        type: Property
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/DataPortability. Which resource of the service offering is concerned by this data portability measure. For example, backup files, stored personal data, infrastructure description file (IaaS), etc.
  required:
  - id
  - type
  - resource
  - means
  - documentations
  - legalDocument
  - deletionMethods
  - deletionTimeframe
  - formats
  - pricing
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,DataProduct,DataPortability
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataPortability/schema.json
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

#### DataPortability NGSI-v2 key-values Example

Here is an example of a DataPortability in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataPortability:001",
  "type": "DataPortability",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/DataPortability/",
  "dataProvider": "Gaia-X AISBL",
  "resource": "Object storage bucket contents",
  "contactInformation": "urn:ngsi-ld:ContactInformation:001",
  "means": [
    "API export",
    "signed download link"
  ],
  "documentations": [
    "https://example.org/docs/data-export"
  ],
  "legalDocument": "urn:ngsi-ld:LegalDocument:003",
  "deletionMethods": [
    "cryptographic erasure"
  ],
  "deletionTimeframe": "30 days after contract termination",
  "formats": [
    "CSV",
    "JSON"
  ],
  "pricing": "https://example.org/pricing"
}
```

</details>

#### DataPortability NGSI-v2 normalized Example

Here is an example of a DataPortability in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataPortability:001",
  "type": "DataPortability",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/DataPortability/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "resource": {
    "type": "Text",
    "value": "Object storage bucket contents"
  },
  "contactInformation": {
    "type": "URL",
    "value": "urn:ngsi-ld:ContactInformation:001"
  },
  "means": {
    "type": "StructuredValue",
    "value": [
      "API export",
      "signed download link"
    ]
  },
  "documentations": {
    "type": "URL",
    "value": [
      "https://example.org/docs/data-export"
    ]
  },
  "legalDocument": {
    "type": "URL",
    "value": "urn:ngsi-ld:LegalDocument:003"
  },
  "deletionMethods": {
    "type": "StructuredValue",
    "value": [
      "cryptographic erasure"
    ]
  },
  "deletionTimeframe": {
    "type": "Text",
    "value": "30 days after contract termination"
  },
  "formats": {
    "type": "StructuredValue",
    "value": [
      "CSV",
      "JSON"
    ]
  },
  "pricing": {
    "type": "URL",
    "value": "https://example.org/pricing"
  }
}
```

</details>

#### DataPortability NGSI-LD key-values Example

Here is an example of a DataPortability in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataPortability:001",
  "type": "DataPortability",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/DataPortability/",
  "dataProvider": "Gaia-X AISBL",
  "resource": "Object storage bucket contents",
  "contactInformation": "urn:ngsi-ld:ContactInformation:001",
  "means": [
    "API export",
    "signed download link"
  ],
  "documentations": [
    "https://example.org/docs/data-export"
  ],
  "legalDocument": "urn:ngsi-ld:LegalDocument:003",
  "deletionMethods": [
    "cryptographic erasure"
  ],
  "deletionTimeframe": "30 days after contract termination",
  "formats": [
    "CSV",
    "JSON"
  ],
  "pricing": "https://example.org/pricing",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataPortability/context.jsonld"
  ]
}
```

</details>

#### DataPortability NGSI-LD normalized Example

Here is an example of a DataPortability in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataPortability:001",
  "type": "DataPortability",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/DataPortability/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "resource": {
    "type": "Property",
    "value": "Object storage bucket contents"
  },
  "contactInformation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ContactInformation:001"
  },
  "means": {
    "type": "Property",
    "value": [
      "API export",
      "signed download link"
    ]
  },
  "documentations": {
    "type": "Relationship",
    "object": [
      "https://example.org/docs/data-export"
    ]
  },
  "legalDocument": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LegalDocument:003"
  },
  "deletionMethods": {
    "type": "Property",
    "value": [
      "cryptographic erasure"
    ]
  },
  "deletionTimeframe": {
    "type": "Property",
    "value": "30 days after contract termination"
  },
  "formats": {
    "type": "Property",
    "value": [
      "CSV",
      "JSON"
    ]
  },
  "pricing": {
    "type": "Relationship",
    "object": "https://example.org/pricing"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataPortability/context.jsonld"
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

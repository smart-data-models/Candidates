<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SecondaryRawResource
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4envi/SecondaryRawResource. Resource that is obtained from one that has already been processed or used (source: ISO 59004:2024, clause 3.3.5). Subclass of s4envi:Resource (ETSI TS 103 410-2 clause 6.3.3.2.5); location is inherited from the Resource model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SecondaryRawResource'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasCreationDate[date]`: Final waste and secondary raw resources have a creation date that corresponds to the date on which their creation was completed. (ontology restriction: maximum 1). Model: [https://saref.etsi.org/saref4envi/hasCreationDate](https://saref.etsi.org/saref4envi/hasCreationDate)
- `resourceKind[string]`: Open/enumerated vocabulary, flattened from saref:hasFeatureKind whose range is s4envi:SecondaryRawResourceKind. Known individuals (non-exhaustive): 'Compost', 'SecondaryElectricity', 'SecondaryEnergy', 'SecondaryHeat'.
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
SecondaryRawResource:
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
      - SecondaryRawResource
      description: NGSI-LD Entity type. It must be equal to 'SecondaryRawResource'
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
    hasCreationDate:
      type: string
      format: date
      description: 'Final waste and secondary raw resources have a creation date that corresponds to the date on which their creation was completed. (ontology restriction: maximum 1).'
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/hasCreationDate
    resourceKind:
      type: string
      description: 'Open/enumerated vocabulary, flattened from saref:hasFeatureKind whose range is s4envi:SecondaryRawResourceKind. Known individuals (non-exhaustive): ''Compost'', ''SecondaryElectricity'', ''SecondaryEnergy'', ''SecondaryHeat''.'
      x-ngsi:
        type: Property
  type: object
  description: 'https://saref.etsi.org/saref4envi/SecondaryRawResource. Resource that is obtained from one that has already been processed or used (source: ISO 59004:2024, clause 3.3.5). Subclass of s4envi:Resource (ETSI TS 103 410-2 clause 6.3.3.2.5); location is inherited from the Resource model and not repeated here.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENVI,WasteManagement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/SecondaryRawResource/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### SecondaryRawResource NGSI-v2 key-values Example

Here is an example of a SecondaryRawResource in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SecondaryRawResource:compost-batch-2026-0920",
  "type": "SecondaryRawResource",
  "dateCreated": "2026-09-20T07:00:00Z",
  "dateModified": "2026-09-20T07:00:00Z",
  "source": "https://example.org/waste-management/secondary-raw-resources/compost-batch-2026-0920",
  "dataProvider": "WasteProcessingCompanyBCN",
  "hasCreationDate": "2026-09-20",
  "resourceKind": "Compost"
}
```

</details>

#### SecondaryRawResource NGSI-v2 normalized Example

Here is an example of a SecondaryRawResource in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SecondaryRawResource:compost-batch-2026-0920",
  "type": "SecondaryRawResource",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-09-20T07:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-09-20T07:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://example.org/waste-management/secondary-raw-resources/compost-batch-2026-0920"
  },
  "dataProvider": {
    "type": "Text",
    "value": "WasteProcessingCompanyBCN"
  },
  "hasCreationDate": {
    "type": "DateTime",
    "value": "2026-09-20"
  },
  "resourceKind": {
    "type": "Text",
    "value": "Compost"
  }
}
```

</details>

#### SecondaryRawResource NGSI-LD key-values Example

Here is an example of a SecondaryRawResource in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SecondaryRawResource:compost-batch-2026-0920",
  "type": "SecondaryRawResource",
  "dateCreated": "2026-09-20T07:00:00Z",
  "dateModified": "2026-09-20T07:00:00Z",
  "source": "https://example.org/waste-management/secondary-raw-resources/compost-batch-2026-0920",
  "dataProvider": "WasteProcessingCompanyBCN",
  "hasCreationDate": "2026-09-20",
  "resourceKind": "Compost",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/SecondaryRawResource/context.jsonld"
  ]
}
```

</details>

#### SecondaryRawResource NGSI-LD normalized Example

Here is an example of a SecondaryRawResource in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SecondaryRawResource:compost-batch-2026-0920",
  "type": "SecondaryRawResource",
  "dateCreated": {
    "type": "Property",
    "value": "2026-09-20T07:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-09-20T07:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://example.org/waste-management/secondary-raw-resources/compost-batch-2026-0920"
  },
  "dataProvider": {
    "type": "Property",
    "value": "WasteProcessingCompanyBCN"
  },
  "hasCreationDate": {
    "type": "Property",
    "value": "2026-09-20"
  },
  "resourceKind": {
    "type": "Property",
    "value": "Compost"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/SecondaryRawResource/context.jsonld"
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

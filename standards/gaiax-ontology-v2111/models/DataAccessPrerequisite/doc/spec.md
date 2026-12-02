<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DataAccessPrerequisite
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/DataAccessPrerequisite. A condition that the Data Consumer must fulfill to be given access to an instance of the data sets.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DataAccessPrerequisite'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `dataAccessPolicy[string]`: A text expressing a specific condition applicable (ODRL recommended); may also be a resolvable URI.
- `permissibleEvidences[uri]`: Evidence to demonstrate that a policy is fulfilled. Links to an EvidenceTemplate entity.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `dataAccessPolicy`
- `id`
- `permissibleEvidences`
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
DataAccessPrerequisite:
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
      - DataAccessPrerequisite
      description: NGSI-LD Entity type. It must be equal to 'DataAccessPrerequisite'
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
    dataAccessPolicy:
      type: string
      description: A text expressing a specific condition applicable (ODRL recommended); may also be a resolvable URI.
      x-ngsi:
        type: Property
    permissibleEvidences:
      type: string
      format: uri
      description: Evidence to demonstrate that a policy is fulfilled. Links to an EvidenceTemplate entity.
      x-ngsi:
        type: Relationship
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/DataAccessPrerequisite. A condition that the Data Consumer must fulfill to be given access to an instance of the data sets.
  required:
  - id
  - type
  - dataAccessPolicy
  - permissibleEvidences
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,DataProduct,Policy
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataAccessPrerequisite/schema.json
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

#### DataAccessPrerequisite NGSI-v2 key-values Example

Here is an example of a DataAccessPrerequisite in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataAccessPrerequisite:001",
  "type": "DataAccessPrerequisite",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/DataAccessPrerequisite/",
  "dataProvider": "Gaia-X AISBL",
  "dataAccessPolicy": "odrl:constraint leftOperand=purpose rightOperand=research",
  "permissibleEvidences": "urn:ngsi-ld:EvidenceTemplate:001"
}
```

</details>

#### DataAccessPrerequisite NGSI-v2 normalized Example

Here is an example of a DataAccessPrerequisite in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataAccessPrerequisite:001",
  "type": "DataAccessPrerequisite",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/DataAccessPrerequisite/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "dataAccessPolicy": {
    "type": "Text",
    "value": "odrl:constraint leftOperand=purpose rightOperand=research"
  },
  "permissibleEvidences": {
    "type": "URL",
    "value": "urn:ngsi-ld:EvidenceTemplate:001"
  }
}
```

</details>

#### DataAccessPrerequisite NGSI-LD key-values Example

Here is an example of a DataAccessPrerequisite in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataAccessPrerequisite:001",
  "type": "DataAccessPrerequisite",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/DataAccessPrerequisite/",
  "dataProvider": "Gaia-X AISBL",
  "dataAccessPolicy": "odrl:constraint leftOperand=purpose rightOperand=research",
  "permissibleEvidences": "urn:ngsi-ld:EvidenceTemplate:001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataAccessPrerequisite/context.jsonld"
  ]
}
```

</details>

#### DataAccessPrerequisite NGSI-LD normalized Example

Here is an example of a DataAccessPrerequisite in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataAccessPrerequisite:001",
  "type": "DataAccessPrerequisite",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/DataAccessPrerequisite/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "dataAccessPolicy": {
    "type": "Property",
    "value": "odrl:constraint leftOperand=purpose rightOperand=research"
  },
  "permissibleEvidences": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:EvidenceTemplate:001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DataAccessPrerequisite/context.jsonld"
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

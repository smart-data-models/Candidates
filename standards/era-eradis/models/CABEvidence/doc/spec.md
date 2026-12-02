<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CABEvidence
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-eradis)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Evidence from a CAB (era:CABEvidence's own definition, verbatim, in the source ontology): A `era:DocumentSet` which mainly contains Certification Level Documents or Certificates of Conformity from a Conformity Assessment Body. Inherits attributes from era:DocumentSet/era:Evidence (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CABEvidence'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `statesCompliance[uri]`: stating, through a collective set of evidence providing documents, a (non)compliance, instantiated as a `vpa:Compliance` Target type (Compliance) is not published as its own SDM model yet.
- `submittedFor[uri]`: supporting, holding evidence of compliance in order to enable the Permitting Body to verify and permit Target type (Request) is not published as its own SDM model yet.
- `supportsCase[uri]`: supporting, as a collective set of evidence providing documents, a specific case, as such also supporting the request Target type (Case) is not published as its own SDM model yet.
- `supportsScope[uri]`: supporting, as a collective set of evidence providing documents, a specific, material scope within a case, as such also supporting the request Target type (Scope) is not published as its own SDM model yet.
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
CABEvidence:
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
      - CABEvidence
      description: NGSI-LD Entity type. It must be equal to 'CABEvidence'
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
    statesCompliance:
      type: string
      format: uri
      description: stating, through a collective set of evidence providing documents, a (non)compliance, instantiated as a `vpa:Compliance` Target type (Compliance) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    submittedFor:
      type: string
      format: uri
      description: supporting, holding evidence of compliance in order to enable the Permitting Body to verify and permit Target type (Request) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    supportsCase:
      type: string
      format: uri
      description: supporting, as a collective set of evidence providing documents, a specific case, as such also supporting the request Target type (Case) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    supportsScope:
      type: string
      format: uri
      description: supporting, as a collective set of evidence providing documents, a specific, material scope within a case, as such also supporting the request Target type (Scope) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Evidence from a CAB (era:CABEvidence''s own definition, verbatim, in the source ontology): A `era:DocumentSet` which mainly contains Certification Level Documents or Certificates of Conformity from a Conformity Assessment Body. Inherits attributes from era:DocumentSet/era:Evidence (inlined here rather than via schema $ref, per this repo''s convention).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,ERADIS,Railway,Certification,Compliance
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eradis/models/CABEvidence/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-eradis
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### CABEvidence NGSI-v2 key-values Example

Here is an example of a CABEvidence in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CABEvidence:cabev1",
  "type": "CABEvidence",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "statesCompliance": "urn:ngsi-ld:Compliance:compliance1",
  "submittedFor": "urn:ngsi-ld:Request:req1",
  "supportsCase": "urn:ngsi-ld:Case:case1",
  "supportsScope": "urn:ngsi-ld:Scope:scope1"
}
```

</details>

#### CABEvidence NGSI-v2 normalized Example

Here is an example of a CABEvidence in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CABEvidence:cabev1",
  "type": "CABEvidence",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "European Union Agency for Railways (ERA)"
  },
  "statesCompliance": {
    "type": "URL",
    "value": "urn:ngsi-ld:Compliance:compliance1"
  },
  "submittedFor": {
    "type": "URL",
    "value": "urn:ngsi-ld:Request:req1"
  },
  "supportsCase": {
    "type": "URL",
    "value": "urn:ngsi-ld:Case:case1"
  },
  "supportsScope": {
    "type": "URL",
    "value": "urn:ngsi-ld:Scope:scope1"
  }
}
```

</details>

#### CABEvidence NGSI-LD key-values Example

Here is an example of a CABEvidence in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CABEvidence:cabev1",
  "type": "CABEvidence",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "statesCompliance": "urn:ngsi-ld:Compliance:compliance1",
  "submittedFor": "urn:ngsi-ld:Request:req1",
  "supportsCase": "urn:ngsi-ld:Case:case1",
  "supportsScope": "urn:ngsi-ld:Scope:scope1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eradis/models/CABEvidence/context.jsonld"
  ]
}
```

</details>

#### CABEvidence NGSI-LD normalized Example

Here is an example of a CABEvidence in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CABEvidence:cabev1",
  "type": "CABEvidence",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "European Union Agency for Railways (ERA)"
  },
  "statesCompliance": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Compliance:compliance1"
  },
  "submittedFor": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Request:req1"
  },
  "supportsCase": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Case:case1"
  },
  "supportsScope": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Scope:scope1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eradis/models/CABEvidence/context.jsonld"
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

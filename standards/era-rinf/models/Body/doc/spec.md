<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Body
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Body (era:Body's own definition, verbatim, in the source ontology): Is an organisation or a physical person**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Body'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `alternativeCode[string]`: Alternative code resulting of the integration of RISC into SRMO for managing organisation code
- `faxNumber[string]`: Fax number of a body.
- `organisationCode[string]`: Four alpha-numeric code allocated by ERA to a body. It represents the Infrastructure Manager (IM) code in RINF. Infrastructure manager means any body or firm responsible in particular for establishing, managing and maintaining railway infrastructure, including traffic management and control-command signalling; the functions of the infrastructure manager on a network or part of a network may be allocated to different bodies or firms. Definition in (Article 3(2)) (RINF register parameter index: 1.1.0.0.0.1, 1.1.1.1.8.1, 1.2.1.0.0.1, 1.2.1.0.5.1, 1.2.1.0.6.1, 1.2.2.0.0.1, 1.2.2.0.5.1)
- `organisationSize[uri]`: The size of a given organisation or body. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Organisation sizes' SKOS concept scheme (http://data.europa.eu/949/concepts/org-size/OrgSizes), 4 concepts, enumerated below from era-skos.
- `role[uri]`: Indicates the relationship of a Body to the organisation roles that it can play.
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
Body:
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
      - Body
      description: NGSI-LD Entity type. It must be equal to 'Body'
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
    alternativeCode:
      type: string
      description: Alternative code resulting of the integration of RISC into SRMO for managing organisation code
      x-ngsi:
        type: Property
    faxNumber:
      type: string
      description: Fax number of a body.
      x-ngsi:
        type: Property
    organisationCode:
      type: string
      description: "Four alpha-numeric code allocated by ERA to a body. It represents the Infrastructure Manager (IM) code in RINF.\nInfrastructure manager means any body or firm responsible in particular for establishing, managing and maintaining railway infrastructure, including traffic management and control-command signalling; \nthe functions of the infrastructure manager on a network or part of a network may be allocated to different bodies or firms. Definition in (Article 3(2)) (RINF register parameter index: 1.1.0.0.0.1, 1.1.1.1.8.1, 1.2.1.0.0.1, 1.2.1.0.5.1, 1.2.1.0.6.1, 1.2.2.0.0.1, 1.2.2.0.5.1)"
      x-ngsi:
        type: Property
    organisationSize:
      type: string
      format: uri
      description: 'The size of a given organisation or body. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Organisation sizes'' SKOS concept scheme (http://data.europa.eu/949/concepts/org-size/OrgSizes), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/org-size/10
      - http://data.europa.eu/949/concepts/org-size/20
      - http://data.europa.eu/949/concepts/org-size/30
      - http://data.europa.eu/949/concepts/org-size/40
    role:
      type: string
      format: uri
      description: Indicates the relationship of a Body to the organisation roles that it can play.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Body (era:Body''s own definition, verbatim, in the source ontology): Is an organisation or a physical person'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/Body/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Body NGSI-v2 key-values Example

Here is an example of a Body in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Body:im-fictrail",
  "type": "Body",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "alternativeCode": "FICT-ALT",
  "faxNumber": "+33100000000",
  "organisationCode": "FICT",
  "organisationSize": "http://data.europa.eu/949/concepts/org-size/10",
  "role": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
}
```

</details>

#### Body NGSI-v2 normalized Example

Here is an example of a Body in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Body:im-fictrail",
  "type": "Body",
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
  "alternativeCode": {
    "type": "Text",
    "value": "FICT-ALT"
  },
  "faxNumber": {
    "type": "Text",
    "value": "+33100000000"
  },
  "organisationCode": {
    "type": "Text",
    "value": "FICT"
  },
  "organisationSize": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/org-size/10"
  },
  "role": {
    "type": "URL",
    "value": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  }
}
```

</details>

#### Body NGSI-LD key-values Example

Here is an example of a Body in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Body:im-fictrail",
  "type": "Body",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "alternativeCode": "FICT-ALT",
  "faxNumber": "+33100000000",
  "organisationCode": "FICT",
  "organisationSize": "http://data.europa.eu/949/concepts/org-size/10",
  "role": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/Body/context.jsonld"
  ]
}
```

</details>

#### Body NGSI-LD normalized Example

Here is an example of a Body in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Body:im-fictrail",
  "type": "Body",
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
  "alternativeCode": {
    "type": "Property",
    "value": "FICT-ALT"
  },
  "faxNumber": {
    "type": "Property",
    "value": "+33100000000"
  },
  "organisationCode": {
    "type": "Property",
    "value": "FICT"
  },
  "organisationSize": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/org-size/10"
  },
  "role": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/Body/context.jsonld"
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

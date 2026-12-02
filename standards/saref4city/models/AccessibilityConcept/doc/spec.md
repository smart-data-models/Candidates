<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AccessibilityConcept
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4city)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4city/AccessibilityConcept. SKOS concept used to list the accessibility modes (e.g. metro, wheelchair access, hearing loop, sign-language interpretation) that can be linked to an Event via hasAccessibility. Subclass of skos:Concept (http://www.w3.org/2004/02/skos/core#Concept). SAREF4CITY defines no datatype property of its own for this class; its identity and meaning are carried entirely by its `id` (a URI identifying the specific accessibility mode, e.g. urn:ngsi-ld:AccessibilityConcept:metro), consistent with how the normative ETSI TS 103 410-4 worked example uses a bare individual (ex:metro) without any additional literal attribute.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AccessibilityConcept'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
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
AccessibilityConcept:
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
      - AccessibilityConcept
      description: NGSI-LD Entity type. It must be equal to 'AccessibilityConcept'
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
  type: object
  description: https://saref.etsi.org/saref4city/AccessibilityConcept. SKOS concept used to list the accessibility modes (e.g. metro, wheelchair access, hearing loop, sign-language interpretation) that can be linked to an Event via hasAccessibility. Subclass of skos:Concept (http://www.w3.org/2004/02/skos/core#Concept). SAREF4CITY defines no datatype property of its own for this class; its identity and meaning are carried entirely by its `id` (a URI identifying the specific accessibility mode, e.g. urn:ngsi-ld:AccessibilityConcept:metro), consistent with how the normative ETSI TS 103 410-4 worked example uses a bare individual (ex:metro) without any additional literal attribute.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4CITY,SmartCity,Accessibility,ControlledVocabulary
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/AccessibilityConcept/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4city
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### AccessibilityConcept NGSI-v2 key-values Example

Here is an example of a AccessibilityConcept in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccessibilityConcept:metro",
  "type": "AccessibilityConcept",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-01-10T09:00:00Z",
  "source": "https://www.etsi.org/deliver/etsi_ts/103400_103499/10341004/02.01.01_60/ts_10341004v020101p.pdf",
  "dataProvider": "Ayuntamiento de Madrid"
}
```

</details>

#### AccessibilityConcept NGSI-v2 normalized Example

Here is an example of a AccessibilityConcept in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccessibilityConcept:metro",
  "type": "AccessibilityConcept",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://www.etsi.org/deliver/etsi_ts/103400_103499/10341004/02.01.01_60/ts_10341004v020101p.pdf"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Ayuntamiento de Madrid"
  }
}
```

</details>

#### AccessibilityConcept NGSI-LD key-values Example

Here is an example of a AccessibilityConcept in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccessibilityConcept:metro",
  "type": "AccessibilityConcept",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-01-10T09:00:00Z",
  "source": "https://www.etsi.org/deliver/etsi_ts/103400_103499/10341004/02.01.01_60/ts_10341004v020101p.pdf",
  "dataProvider": "Ayuntamiento de Madrid",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/AccessibilityConcept/context.jsonld"
  ]
}
```

</details>

#### AccessibilityConcept NGSI-LD normalized Example

Here is an example of a AccessibilityConcept in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccessibilityConcept:metro",
  "type": "AccessibilityConcept",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://www.etsi.org/deliver/etsi_ts/103400_103499/10341004/02.01.01_60/ts_10341004v020101p.pdf"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Ayuntamiento de Madrid"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/AccessibilityConcept/context.jsonld"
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

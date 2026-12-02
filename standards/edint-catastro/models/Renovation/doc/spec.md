<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Renovation
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Event or process of renovating a construction: when it occurred and what type of renovation was performed (edintcat:Renovation).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Renovation'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `renovationOf[uri]`: The CadastralConstruction this renovation event applies to (edintcat:renovationOf).
- `renovationDate[date]`: Date the renovation was performed (edintcat:renovationDate).
- `renovationType[string]`: Type of renovation performed (edintcat:renovationType). The source ontology does not constrain this to a controlled vocabulary.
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
Renovation:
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
      - Renovation
      description: NGSI-LD Entity type. It must be equal to 'Renovation'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    name:
      type: string
      description: Name of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/name
    alternateName:
      type: string
      description: An alternative name for this item.
      x-ngsi:
        type: Property
        model: https://schema.org/alternateName
    description:
      type: string
      description: Description of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/description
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
    seeAlso:
      type: array
      items:
        type: string
        format: uri
      description: list of uri pointing to additional resources about the item.
      x-ngsi:
        type: Property
        model: https://schema.org/URL
    renovationOf:
      type: string
      format: uri
      description: The CadastralConstruction this renovation event applies to (edintcat:renovationOf).
      x-ngsi:
        type: Relationship
    renovationDate:
      type: string
      format: date
      description: Date the renovation was performed (edintcat:renovationDate).
      x-ngsi:
        type: Property
    renovationType:
      type: string
      description: Type of renovation performed (edintcat:renovationType). The source ontology does not constrain this to a controlled vocabulary.
      x-ngsi:
        type: Property
  type: object
  description: 'Event or process of renovating a construction: when it occurred and what type of renovation was performed (edintcat:Renovation).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/Renovation/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Renovation NGSI-v2 key-values Example

Here is an example of a Renovation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Renovation:8942103VK2793S0001UO-2020",
  "type": "Renovation",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-catastro",
  "renovationOf": "urn:ngsi-ld:CadastralConstruction:3-n2-01",
  "renovationDate": "2020-05-15",
  "renovationType": "Roof waterproofing"
}
```

</details>

#### Renovation NGSI-v2 normalized Example

Here is an example of a Renovation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Renovation:8942103VK2793S0001UO-2020",
  "type": "Renovation",
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-catastro"
  },
  "renovationOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:CadastralConstruction:3-n2-01"
  },
  "renovationDate": {
    "type": "DateTime",
    "value": "2020-05-15"
  },
  "renovationType": {
    "type": "Text",
    "value": "Roof waterproofing"
  }
}
```

</details>

#### Renovation NGSI-LD key-values Example

Here is an example of a Renovation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Renovation:8942103VK2793S0001UO-2020",
  "type": "Renovation",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-catastro",
  "renovationOf": "urn:ngsi-ld:CadastralConstruction:3-n2-01",
  "renovationDate": "2020-05-15",
  "renovationType": "Roof waterproofing",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/Renovation/context.jsonld"
  ]
}
```

</details>

#### Renovation NGSI-LD normalized Example

Here is an example of a Renovation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Renovation:8942103VK2793S0001UO-2020",
  "type": "Renovation",
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-catastro"
  },
  "renovationOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CadastralConstruction:3-n2-01"
  },
  "renovationDate": {
    "type": "Property",
    "value": "2020-05-15"
  },
  "renovationType": {
    "type": "Property",
    "value": "Roof waterproofing"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/Renovation/context.jsonld"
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

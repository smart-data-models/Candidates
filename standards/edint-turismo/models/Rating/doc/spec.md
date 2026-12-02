<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Rating
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A rating of a tourism resource, service or organisation (estur:Rating, SEGITTUR Core Tourism Ontology). NOTE: the source ontology's own SHACL shapes define a different, incompatible field set for Rating (bookingValue/googleReviewValue/tripAdvisorValue as floats, plus a flat 'stars' integer directly on Hotel) that does not match either the OWL property definitions or any real example data found. This candidate follows ratingUnit/ratingValue because that is what the real, published open-data examples (and the OWL definitions) actually use — check with SEGITTUR before assuming either naming scheme is final.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Rating'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `ratingUnit[string]`: Unit associated to the rating of a resource, service or organisation, e.g. 'stars' for a hotel star rating (estur:ratingUnit).
- `ratingValue[string]`: Value associated to the rating, e.g. '3' for a 3-star rating (estur:ratingValue).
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
Rating:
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
      - Rating
      description: NGSI-LD Entity type. It must be equal to 'Rating'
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
      description: Timestamp of the last modification of the entity.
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
    seeAlso:
      type: array
      items:
        type: string
        format: uri
      description: list of uri pointing to additional resources about the item.
      x-ngsi:
        type: Property
        model: https://schema.org/URL
    ratingUnit:
      type: string
      description: Unit associated to the rating of a resource, service or organisation, e.g. 'stars' for a hotel star rating (estur:ratingUnit).
      x-ngsi:
        type: Property
    ratingValue:
      type: string
      description: Value associated to the rating, e.g. '3' for a 3-star rating (estur:ratingValue).
      x-ngsi:
        type: Property
  type: object
  description: 'A rating of a tourism resource, service or organisation (estur:Rating, SEGITTUR Core Tourism Ontology). NOTE: the source ontology''s own SHACL shapes define a different, incompatible field set for Rating (bookingValue/googleReviewValue/tripAdvisorValue as floats, plus a flat ''stars'' integer directly on Hotel) that does not match either the OWL property definitions or any real example data found. This candidate follows ratingUnit/ratingValue because that is what the real, published open-data examples (and the OWL definitions) actually use — check with SEGITTUR before assuming either naming scheme is final.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,SEGITTUR,Tourism
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/Rating/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-SA-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Rating NGSI-v2 key-values Example

Here is an example of a Rating in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Rating:aragon-1",
  "type": "Rating",
  "ratingUnit": "stars",
  "ratingValue": "3"
}
```

</details>

#### Rating NGSI-v2 normalized Example

Here is an example of a Rating in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Rating:aragon-1",
  "type": "Rating",
  "ratingUnit": {
    "type": "Text",
    "value": "stars"
  },
  "ratingValue": {
    "type": "Text",
    "value": "3"
  }
}
```

</details>

#### Rating NGSI-LD key-values Example

Here is an example of a Rating in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Rating:aragon-1",
  "type": "Rating",
  "ratingUnit": "stars",
  "ratingValue": "3",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/Rating/context.jsonld"
  ]
}
```

</details>

#### Rating NGSI-LD normalized Example

Here is an example of a Rating in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Rating:aragon-1",
  "type": "Rating",
  "ratingUnit": {
    "type": "Property",
    "value": "stars"
  },
  "ratingValue": {
    "type": "Property",
    "value": "3"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/Rating/context.jsonld"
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

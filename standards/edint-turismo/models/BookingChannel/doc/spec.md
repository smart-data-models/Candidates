<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: BookingChannel
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A channel through which a tourism resource, service or organisation can be booked (estur:BookingChannel, a ContactPoint subclass, SEGITTUR Core Tourism Ontology).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'BookingChannel'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `email[string]`: Inherited from ContactPoint. Model: [https://schema.org/email](https://schema.org/email)
- `telephone[string]`: Inherited from ContactPoint. Model: [https://schema.org/telephone](https://schema.org/telephone)
- `url[array]`: One or more booking URLs; inherited from ContactPoint. Modeled as an array because the source ontology's own documentation example uses multiple values for the same channel (e.g. a direct booking URL and a central reservations URL). Model: [https://schema.org/URL](https://schema.org/URL)
- `app[string]`: Inherited from ContactPoint.
- `instantMessagingService[string]`: Inherited from ContactPoint.
- `onSite[uri]`: The Place where this booking channel operates on-site (estur:onSite).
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
BookingChannel:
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
      - BookingChannel
      description: NGSI-LD Entity type. It must be equal to 'BookingChannel'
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
    email:
      type: string
      description: Inherited from ContactPoint.
      x-ngsi:
        type: Property
        model: https://schema.org/email
    telephone:
      type: string
      description: Inherited from ContactPoint.
      x-ngsi:
        type: Property
        model: https://schema.org/telephone
    url:
      type: array
      items:
        type: string
      description: One or more booking URLs; inherited from ContactPoint. Modeled as an array because the source ontology's own documentation example uses multiple values for the same channel (e.g. a direct booking URL and a central reservations URL).
      x-ngsi:
        type: Property
        model: https://schema.org/URL
    app:
      type: string
      description: Inherited from ContactPoint.
      x-ngsi:
        type: Property
    instantMessagingService:
      type: string
      description: Inherited from ContactPoint.
      x-ngsi:
        type: Property
    onSite:
      type: string
      format: uri
      description: The Place where this booking channel operates on-site (estur:onSite).
      x-ngsi:
        type: Relationship
  type: object
  description: A channel through which a tourism resource, service or organisation can be booked (estur:BookingChannel, a ContactPoint subclass, SEGITTUR Core Tourism Ontology).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,SEGITTUR,Tourism
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/BookingChannel/schema.json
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

#### BookingChannel NGSI-v2 key-values Example

Here is an example of a BookingChannel in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BookingChannel:hotel1-web",
  "type": "BookingChannel",
  "name": "Canales de contratación del hotel 1",
  "url": [
    "https://example.org/Hotel1/compra",
    "https://example.org/CentralReservas1/"
  ]
}
```

</details>

#### BookingChannel NGSI-v2 normalized Example

Here is an example of a BookingChannel in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BookingChannel:hotel1-web",
  "type": "BookingChannel",
  "name": {
    "type": "Text",
    "value": "Canales de contratación del hotel 1"
  },
  "url": {
    "type": "URL",
    "value": [
      "https://example.org/Hotel1/compra",
      "https://example.org/CentralReservas1/"
    ]
  }
}
```

</details>

#### BookingChannel NGSI-LD key-values Example

Here is an example of a BookingChannel in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BookingChannel:hotel1-web",
  "type": "BookingChannel",
  "name": "Canales de contratación del hotel 1",
  "url": [
    "https://example.org/Hotel1/compra",
    "https://example.org/CentralReservas1/"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/BookingChannel/context.jsonld"
  ]
}
```

</details>

#### BookingChannel NGSI-LD normalized Example

Here is an example of a BookingChannel in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BookingChannel:hotel1-web",
  "type": "BookingChannel",
  "name": {
    "type": "Property",
    "value": "Canales de contratación del hotel 1"
  },
  "url": {
    "type": "Relationship",
    "object": [
      "https://example.org/Hotel1/compra",
      "https://example.org/CentralReservas1/"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/BookingChannel/context.jsonld"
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

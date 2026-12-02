<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Amphitheatre
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Amphitheatre, a specialization of HistoricalOrCulturalResource (estur:HistoricalOrCulturalResource, SEGITTUR Core Tourism Ontology) — one of 43 such subclasses in the full ontology (others include Museum, Castle, Cathedral, Monastery, etc.), of which this candidate only covers the three demonstrated with real example data. NOTE: the source repository's example data uses the misspellings 'Amphiteatre' and 'Acueduct'; the authoritative ontology spells these 'Amphitheatre' and 'Aqueduct', which are used here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Amphitheatre'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `name[string]`: Name of this resource (estur:name). Model: [https://schema.org/name](https://schema.org/name)
- `hasLocation[uri]`: The Location of this resource (estur:hasLocation).
- `hasContactPoint[uri]`: The ContactPoint of this resource, if any (estur:hasContactPoint).
- `hasDescription[uri]`: The Description of this resource (estur:hasDescription).
- `hasBookingChannel[array]`: The BookingChannel(s) through which a visit to this resource can be booked, if applicable (estur:hasBookingChannel). Formally consistent here: HistoricalOrCulturalResource is a direct subclass of TourismResource, which is in hasBookingChannel's declared domain.
- `hasMultimedia[array]`: Multimedia resources associated with this resource (estur:hasMultimedia).
- `hasOpeningHours[uri]`: The opening hours of this resource (estur:hasOpeningHours).
- `offersAdditionalHistoricalAndCulturalResourceService[array]`: Additional services offered at this resource, from the HistoricalAndCulturalResourceService controlled vocabulary (estur:offersAdditionalHistoricalAndCulturalResourceService).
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
Amphitheatre:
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
      - Amphitheatre
      description: NGSI-LD Entity type. It must be equal to 'Amphitheatre'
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
    name:
      type: string
      description: Name of this resource (estur:name).
      x-ngsi:
        type: Property
        model: https://schema.org/name
    hasLocation:
      type: string
      format: uri
      description: The Location of this resource (estur:hasLocation).
      x-ngsi:
        type: Relationship
    hasContactPoint:
      type: string
      format: uri
      description: The ContactPoint of this resource, if any (estur:hasContactPoint).
      x-ngsi:
        type: Relationship
    hasDescription:
      type: string
      format: uri
      description: The Description of this resource (estur:hasDescription).
      x-ngsi:
        type: Relationship
    hasBookingChannel:
      type: array
      items:
        type: string
        format: uri
      description: 'The BookingChannel(s) through which a visit to this resource can be booked, if applicable (estur:hasBookingChannel). Formally consistent here: HistoricalOrCulturalResource is a direct subclass of TourismResource, which is in hasBookingChannel''s declared domain.'
      x-ngsi:
        type: Relationship
    hasMultimedia:
      type: array
      items:
        type: string
        format: uri
      description: Multimedia resources associated with this resource (estur:hasMultimedia).
      x-ngsi:
        type: Relationship
    hasOpeningHours:
      type: string
      format: uri
      description: The opening hours of this resource (estur:hasOpeningHours).
      x-ngsi:
        type: Relationship
    offersAdditionalHistoricalAndCulturalResourceService:
      type: array
      items:
        type: string
        format: uri
      description: Additional services offered at this resource, from the HistoricalAndCulturalResourceService controlled vocabulary (estur:offersAdditionalHistoricalAndCulturalResourceService).
      x-ngsi:
        type: Relationship
  type: object
  description: 'Amphitheatre, a specialization of HistoricalOrCulturalResource (estur:HistoricalOrCulturalResource, SEGITTUR Core Tourism Ontology) — one of 43 such subclasses in the full ontology (others include Museum, Castle, Cathedral, Monastery, etc.), of which this candidate only covers the three demonstrated with real example data. NOTE: the source repository''s example data uses the misspellings ''Amphiteatre'' and ''Acueduct''; the authoritative ontology spells these ''Amphitheatre'' and ''Aqueduct'', which are used here.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,SEGITTUR,Tourism
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/Amphitheatre/schema.json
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

#### Amphitheatre NGSI-v2 key-values Example

Here is an example of a Amphitheatre in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Amphitheatre:alcala-1",
  "type": "Amphitheatre",
  "name": "Complutum",
  "hasDescription": "urn:ngsi-ld:Description:alcala-1",
  "hasLocation": "urn:ngsi-ld:Location:alcala-1"
}
```

</details>

#### Amphitheatre NGSI-v2 normalized Example

Here is an example of a Amphitheatre in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Amphitheatre:alcala-1",
  "type": "Amphitheatre",
  "name": {
    "type": "Text",
    "value": "Complutum"
  },
  "hasDescription": {
    "type": "URL",
    "value": "urn:ngsi-ld:Description:alcala-1"
  },
  "hasLocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:Location:alcala-1"
  }
}
```

</details>

#### Amphitheatre NGSI-LD key-values Example

Here is an example of a Amphitheatre in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Amphitheatre:alcala-1",
  "type": "Amphitheatre",
  "name": "Complutum",
  "hasDescription": "urn:ngsi-ld:Description:alcala-1",
  "hasLocation": "urn:ngsi-ld:Location:alcala-1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/Amphitheatre/context.jsonld"
  ]
}
```

</details>

#### Amphitheatre NGSI-LD normalized Example

Here is an example of a Amphitheatre in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Amphitheatre:alcala-1",
  "type": "Amphitheatre",
  "name": {
    "type": "Property",
    "value": "Complutum"
  },
  "hasDescription": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Description:alcala-1"
  },
  "hasLocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Location:alcala-1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/Amphitheatre/context.jsonld"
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

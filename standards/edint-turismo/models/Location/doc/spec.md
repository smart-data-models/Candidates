<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Location
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The location of a tourism entity (accommodation, historical/cultural resource, etc.), modeled as a standalone, referenceable resource, matching the source ontology's own design (estur:Location, SEGITTUR Core Tourism Ontology).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Location'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `location[object]`: Geojson reference to the item. Point providing the WGS84 geographical position, derived from the source ontology's gsp:lat/gsp:long values.
  - `type[string]`
  - `coordinates[array]`: Coordinates in WGS84 [longitude, latitude] order.
- `streetAddress[string]`: . Model: [https://schema.org/streetAddress.](https://schema.org/streetAddress.)
- `locality[string]`: The locality/municipality (estur:locality). NOTE: one illustrative example in the source repository used a non-standard 'estur:city' term for this same concept; 'locality' is the property actually used in the real open-data examples and is kept here as the faithful mapping.
- `county[string]`: The county/comarca (estur:county).
- `province[string]`: The province (estur:province).
- `autonomousCommunity[string]`: The autonomous community / region (estur:autonomousCommunity).
- `country[string]`: The country (estur:country).
- `postalCode[string]`: . Model: [https://schema.org/postalCode.](https://schema.org/postalCode.)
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
Location:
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
      - Location
      description: NGSI-LD Entity type. It must be equal to 'Location'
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
    location:
      type: object
      description: Geojson reference to the item. Point providing the WGS84 geographical position, derived from the source ontology's gsp:lat/gsp:long values.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          minItems: 2
          items:
            type: number
          description: Coordinates in WGS84 [longitude, latitude] order.
          x-ngsi:
            type: Property
      required:
      - type
      - coordinates
    streetAddress:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://schema.org/streetAddress.
    locality:
      type: string
      description: 'The locality/municipality (estur:locality). NOTE: one illustrative example in the source repository used a non-standard ''estur:city'' term for this same concept; ''locality'' is the property actually used in the real open-data examples and is kept here as the faithful mapping.'
      x-ngsi:
        type: Property
    county:
      type: string
      description: The county/comarca (estur:county).
      x-ngsi:
        type: Property
    province:
      type: string
      description: The province (estur:province).
      x-ngsi:
        type: Property
    autonomousCommunity:
      type: string
      description: The autonomous community / region (estur:autonomousCommunity).
      x-ngsi:
        type: Property
    country:
      type: string
      description: The country (estur:country).
      x-ngsi:
        type: Property
    postalCode:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://schema.org/postalCode.
  type: object
  description: The location of a tourism entity (accommodation, historical/cultural resource, etc.), modeled as a standalone, referenceable resource, matching the source ontology's own design (estur:Location, SEGITTUR Core Tourism Ontology).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,SEGITTUR,Tourism
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/Location/schema.json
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

#### Location NGSI-v2 key-values Example

Here is an example of a Location in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Location:aragon-1",
  "type": "Location",
  "dateCreated": "2026-07-23T00:00:00Z",
  "location": {
    "type": "Point",
    "coordinates": [
      -1.7268,
      41.9031
    ]
  },
  "streetAddress": "PLAZA ESPAÑA, 9 BIS",
  "locality": "TARAZONA",
  "county": "Tarazona y el Moncayo",
  "province": "Zaragoza",
  "autonomousCommunity": "Aragón",
  "country": "España",
  "postalCode": "50500"
}
```

</details>

#### Location NGSI-v2 normalized Example

Here is an example of a Location in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Location:aragon-1",
  "type": "Location",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-07-23T00:00:00Z"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -1.7268,
        41.9031
      ]
    }
  },
  "streetAddress": {
    "type": "Text",
    "value": "PLAZA ESPAÑA, 9 BIS"
  },
  "locality": {
    "type": "Text",
    "value": "TARAZONA"
  },
  "county": {
    "type": "Text",
    "value": "Tarazona y el Moncayo"
  },
  "province": {
    "type": "Text",
    "value": "Zaragoza"
  },
  "autonomousCommunity": {
    "type": "Text",
    "value": "Aragón"
  },
  "country": {
    "type": "Text",
    "value": "España"
  },
  "postalCode": {
    "type": "Text",
    "value": "50500"
  }
}
```

</details>

#### Location NGSI-LD key-values Example

Here is an example of a Location in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Location:aragon-1",
  "type": "Location",
  "dateCreated": "2026-07-23T00:00:00Z",
  "location": {
    "type": "Point",
    "coordinates": [
      -1.7268,
      41.9031
    ]
  },
  "streetAddress": "PLAZA ESPAÑA, 9 BIS",
  "locality": "TARAZONA",
  "county": "Tarazona y el Moncayo",
  "province": "Zaragoza",
  "autonomousCommunity": "Aragón",
  "country": "España",
  "postalCode": "50500",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/Location/context.jsonld"
  ]
}
```

</details>

#### Location NGSI-LD normalized Example

Here is an example of a Location in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Location:aragon-1",
  "type": "Location",
  "dateCreated": {
    "type": "Property",
    "value": "2026-07-23T00:00:00Z"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -1.7268,
        41.9031
      ]
    }
  },
  "streetAddress": {
    "type": "Property",
    "value": "PLAZA ESPAÑA, 9 BIS"
  },
  "locality": {
    "type": "Property",
    "value": "TARAZONA"
  },
  "county": {
    "type": "Property",
    "value": "Tarazona y el Moncayo"
  },
  "province": {
    "type": "Property",
    "value": "Zaragoza"
  },
  "autonomousCommunity": {
    "type": "Property",
    "value": "Aragón"
  },
  "country": {
    "type": "Property",
    "value": "España"
  },
  "postalCode": {
    "type": "Property",
    "value": "50500"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/Location/context.jsonld"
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

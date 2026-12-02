<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Building
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4envi/Building. Construction works that has the provision of shelter for its occupants or contents as one of its main purposes, usually partially or totally enclosed and designed to stand permanently in one place (source: ISO 6707-1:2020, clause 3.1.1.3). Subclass of s4envi:Perimeter (ETSI TS 103 410-2 clause 6.2.1.1.3); location, consistsOf and population are inherited from the Perimeter model and not repeated here. Base class for s4envi:ResidentialBuilding and s4envi:NonResidentialBuilding.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Building'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `address[object]`: A building has at most one postal address (ontology restriction: maximum 1, target class vcard:Address). Modelled as a structured civic-address object per common SDM convention. Model: [https://www.w3.org/2006/vcard/ns#hasAddress](https://www.w3.org/2006/vcard/ns#hasAddress)
  - `streetAddress[string]`
  - `addressLocality[string]`
  - `postalCode[string]`
  - `addressCountry[string]`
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
Building:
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
      - Building
      description: NGSI-LD Entity type. It must be equal to 'Building'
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
    address:
      type: object
      description: 'A building has at most one postal address (ontology restriction: maximum 1, target class vcard:Address). Modelled as a structured civic-address object per common SDM convention.'
      x-ngsi:
        type: Property
        model: https://www.w3.org/2006/vcard/ns#hasAddress
      properties:
        streetAddress:
          type: string
        addressLocality:
          type: string
        postalCode:
          type: string
        addressCountry:
          type: string
  type: object
  description: 'https://saref.etsi.org/saref4envi/Building. Construction works that has the provision of shelter for its occupants or contents as one of its main purposes, usually partially or totally enclosed and designed to stand permanently in one place (source: ISO 6707-1:2020, clause 3.1.1.3). Subclass of s4envi:Perimeter (ETSI TS 103 410-2 clause 6.2.1.1.3); location, consistsOf and population are inherited from the Perimeter model and not repeated here. Base class for s4envi:ResidentialBuilding and s4envi:NonResidentialBuilding.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENVI,SmartCities
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Building/schema.json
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

#### Building NGSI-v2 key-values Example

Here is an example of a Building in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Building:barcelona-eixample-block-123",
  "type": "Building",
  "dateCreated": "2026-02-01T09:30:00Z",
  "dateModified": "2026-09-15T14:00:00Z",
  "source": "https://example.org/urban-planning/buildings/123",
  "dataProvider": "AjuntamentDeBarcelona",
  "address": {
    "streetAddress": "Carrer de Valencia 123",
    "addressLocality": "Barcelona",
    "postalCode": "08011",
    "addressCountry": "ES"
  }
}
```

</details>

#### Building NGSI-v2 normalized Example

Here is an example of a Building in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Building:barcelona-eixample-block-123",
  "type": "Building",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-02-01T09:30:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-09-15T14:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://example.org/urban-planning/buildings/123"
  },
  "dataProvider": {
    "type": "Text",
    "value": "AjuntamentDeBarcelona"
  },
  "address": {
    "type": "StructuredValue",
    "value": {
      "streetAddress": "Carrer de Valencia 123",
      "addressLocality": "Barcelona",
      "postalCode": "08011",
      "addressCountry": "ES"
    }
  }
}
```

</details>

#### Building NGSI-LD key-values Example

Here is an example of a Building in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Building:barcelona-eixample-block-123",
  "type": "Building",
  "dateCreated": "2026-02-01T09:30:00Z",
  "dateModified": "2026-09-15T14:00:00Z",
  "source": "https://example.org/urban-planning/buildings/123",
  "dataProvider": "AjuntamentDeBarcelona",
  "address": {
    "streetAddress": "Carrer de Valencia 123",
    "addressLocality": "Barcelona",
    "postalCode": "08011",
    "addressCountry": "ES"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Building/context.jsonld"
  ]
}
```

</details>

#### Building NGSI-LD normalized Example

Here is an example of a Building in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Building:barcelona-eixample-block-123",
  "type": "Building",
  "dateCreated": {
    "type": "Property",
    "value": "2026-02-01T09:30:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-09-15T14:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://example.org/urban-planning/buildings/123"
  },
  "dataProvider": {
    "type": "Property",
    "value": "AjuntamentDeBarcelona"
  },
  "address": {
    "type": "Property",
    "value": {
      "streetAddress": "Carrer de Valencia 123",
      "addressLocality": "Barcelona",
      "postalCode": "08011",
      "addressCountry": "ES"
    }
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Building/context.jsonld"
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

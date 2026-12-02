<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: LoyaltyMember
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **LoyaltyMember (TM Forum TMF658 LoyaltySwagger 1.0, Swagger definition LoyaltyMember; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:LoyaltyMember:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'LoyaltyMember'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:LoyaltyMember:&lt;tmfId&gt;. Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyMember/properties/id](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyMember/properties/id)
- `status[string]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyMember/properties/status.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyMember/properties/status.)
- `name[string]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyMember/properties/name.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyMember/properties/name.)
- `validFor[object]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyMember/properties/validFor.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyMember/properties/validFor.)
  - `startDateTime[string]`
  - `endDateTime[string]`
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
LoyaltyMember:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:LoyaltyMember:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - LoyaltyMember
      description: NGSI-LD Entity type. It must be equal to 'LoyaltyMember'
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
      description: A sequence of characters giving the original source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:LoyaltyMember:<tmfId>.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyMember/properties/id
    status:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyMember/properties/status.
    name:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyMember/properties/name.
    validFor:
      title: ValidFor
      type: object
      properties:
        startDateTime:
          type: string
        endDateTime:
          type: string
      required:
      - startDateTime
      - endDateTime
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyMember/properties/validFor.
  type: object
  description: LoyaltyMember (TM Forum TMF658 LoyaltySwagger 1.0, Swagger definition LoyaltyMember; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/LoyaltyMember/schema.json
  x-license-url: https://spdx.org/licenses/Apache-2.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### LoyaltyMember NGSI-v2 key-values Example

Here is an example of a LoyaltyMember in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LoyaltyMember:3611574f-0000-4000-8000-4f88a1101a6e",
  "type": "LoyaltyMember",
  "tmfId": "3611574f-0000-4000-8000-4f88a1101a6e",
  "status": "example status",
  "name": "Example LoyaltyMember",
  "validFor": {
    "startDateTime": "2026-01-15T10:00:00Z",
    "endDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF658 LoyaltySwagger 1.0 Swagger schema (the specification has no example payload for LoyaltyMember); values are placeholders, not real data."
}
```

</details>

#### LoyaltyMember NGSI-v2 normalized Example

Here is an example of a LoyaltyMember in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LoyaltyMember:3611574f-0000-4000-8000-4f88a1101a6e",
  "type": "LoyaltyMember",
  "tmfId": {
    "type": "Text",
    "value": "3611574f-0000-4000-8000-4f88a1101a6e"
  },
  "status": {
    "type": "Text",
    "value": "example status"
  },
  "name": {
    "type": "Text",
    "value": "Example LoyaltyMember"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2026-01-15T10:00:00Z",
      "endDateTime": "2026-01-15T10:00:00Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF658 LoyaltySwagger 1.0 Swagger schema (the specification has no example payload for LoyaltyMember); values are placeholders, not real data."
  }
}
```

</details>

#### LoyaltyMember NGSI-LD key-values Example

Here is an example of a LoyaltyMember in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LoyaltyMember:3611574f-0000-4000-8000-4f88a1101a6e",
  "type": "LoyaltyMember",
  "tmfId": "3611574f-0000-4000-8000-4f88a1101a6e",
  "status": "example status",
  "name": "Example LoyaltyMember",
  "validFor": {
    "startDateTime": "2026-01-15T10:00:00Z",
    "endDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF658 LoyaltySwagger 1.0 Swagger schema (the specification has no example payload for LoyaltyMember); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/LoyaltyMember/context.jsonld"
  ]
}
```

</details>

#### LoyaltyMember NGSI-LD normalized Example

Here is an example of a LoyaltyMember in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LoyaltyMember:3611574f-0000-4000-8000-4f88a1101a6e",
  "type": "LoyaltyMember",
  "tmfId": {
    "type": "Property",
    "value": "3611574f-0000-4000-8000-4f88a1101a6e"
  },
  "status": {
    "type": "Property",
    "value": "example status"
  },
  "name": {
    "type": "Property",
    "value": "Example LoyaltyMember"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2026-01-15T10:00:00Z",
      "endDateTime": "2026-01-15T10:00:00Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF658 LoyaltySwagger 1.0 Swagger schema (the specification has no example payload for LoyaltyMember); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/LoyaltyMember/context.jsonld"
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

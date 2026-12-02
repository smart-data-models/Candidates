<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ProgramProductSpec
==========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **ProgramProductSpec (TM Forum TMF658 LoyaltySwagger 1.0, Swagger definition ProgramProductSpec; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ProgramProductSpec:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ProgramProductSpec'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProgramProductSpec:&lt;tmfId&gt;. Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/id](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/id)
- `name[string]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/name.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/name.)
- `productNumber[string]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/productNumber.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/productNumber.)
- `description[string]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/description.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/description.)
- `needsLoyaltyAccount[boolean]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/needsLoyaltyAccount.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/needsLoyaltyAccount.)
- `lifeCycleStatus[string]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/lifeCycleStatus.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/lifeCycleStatus.)
- `brand[string]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/brand.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/brand.)
- `validFor[object]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/validFor.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/validFor.)
  - `startDateTime[string]`
  - `endDateTime[string]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `brand`
- `description`
- `id`
- `lifeCycleStatus`
- `name`
- `needsLoyaltyAccount`
- `productNumber`
- `tmfId`
- `type`
- `validFor`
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
ProgramProductSpec:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ProgramProductSpec:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ProgramProductSpec
      description: NGSI-LD Entity type. It must be equal to 'ProgramProductSpec'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProgramProductSpec:<tmfId>.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/id
    name:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/name.
    productNumber:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/productNumber.
    description:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/description.
    needsLoyaltyAccount:
      type: boolean
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/needsLoyaltyAccount.
    lifeCycleStatus:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/lifeCycleStatus.
    brand:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/brand.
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
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/ProgramProductSpec/properties/validFor.
  type: object
  description: ProgramProductSpec (TM Forum TMF658 LoyaltySwagger 1.0, Swagger definition ProgramProductSpec; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfId
  - name
  - productNumber
  - description
  - needsLoyaltyAccount
  - lifeCycleStatus
  - brand
  - validFor
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProgramProductSpec/schema.json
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

#### ProgramProductSpec NGSI-v2 key-values Example

Here is an example of a ProgramProductSpec in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProgramProductSpec:11c22a50-0000-4000-8000-90e042ef3349",
  "type": "ProgramProductSpec",
  "tmfId": "11c22a50-0000-4000-8000-90e042ef3349",
  "name": "Example ProgramProductSpec",
  "productNumber": "example productNumber",
  "description": "Illustrative ProgramProductSpec (synthetic example generated from the TMF658 schema).",
  "needsLoyaltyAccount": true,
  "lifeCycleStatus": "example lifeCycleStatus",
  "brand": "example brand",
  "validFor": {
    "startDateTime": "2026-01-15T10:00:00Z",
    "endDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF658 LoyaltySwagger 1.0 Swagger schema (the specification has no example payload for ProgramProductSpec); values are placeholders, not real data."
}
```

</details>

#### ProgramProductSpec NGSI-v2 normalized Example

Here is an example of a ProgramProductSpec in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProgramProductSpec:11c22a50-0000-4000-8000-90e042ef3349",
  "type": "ProgramProductSpec",
  "tmfId": {
    "type": "Text",
    "value": "11c22a50-0000-4000-8000-90e042ef3349"
  },
  "name": {
    "type": "Text",
    "value": "Example ProgramProductSpec"
  },
  "productNumber": {
    "type": "Text",
    "value": "example productNumber"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative ProgramProductSpec (synthetic example generated from the TMF658 schema)."
  },
  "needsLoyaltyAccount": {
    "type": "Boolean",
    "value": true
  },
  "lifeCycleStatus": {
    "type": "Text",
    "value": "example lifeCycleStatus"
  },
  "brand": {
    "type": "Text",
    "value": "example brand"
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
    "value": "Synthetic example generated from the TMF658 LoyaltySwagger 1.0 Swagger schema (the specification has no example payload for ProgramProductSpec); values are placeholders, not real data."
  }
}
```

</details>

#### ProgramProductSpec NGSI-LD key-values Example

Here is an example of a ProgramProductSpec in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProgramProductSpec:11c22a50-0000-4000-8000-90e042ef3349",
  "type": "ProgramProductSpec",
  "tmfId": "11c22a50-0000-4000-8000-90e042ef3349",
  "name": "Example ProgramProductSpec",
  "productNumber": "example productNumber",
  "description": "Illustrative ProgramProductSpec (synthetic example generated from the TMF658 schema).",
  "needsLoyaltyAccount": true,
  "lifeCycleStatus": "example lifeCycleStatus",
  "brand": "example brand",
  "validFor": {
    "startDateTime": "2026-01-15T10:00:00Z",
    "endDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF658 LoyaltySwagger 1.0 Swagger schema (the specification has no example payload for ProgramProductSpec); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProgramProductSpec/context.jsonld"
  ]
}
```

</details>

#### ProgramProductSpec NGSI-LD normalized Example

Here is an example of a ProgramProductSpec in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProgramProductSpec:11c22a50-0000-4000-8000-90e042ef3349",
  "type": "ProgramProductSpec",
  "tmfId": {
    "type": "Property",
    "value": "11c22a50-0000-4000-8000-90e042ef3349"
  },
  "name": {
    "type": "Property",
    "value": "Example ProgramProductSpec"
  },
  "productNumber": {
    "type": "Property",
    "value": "example productNumber"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative ProgramProductSpec (synthetic example generated from the TMF658 schema)."
  },
  "needsLoyaltyAccount": {
    "type": "Property",
    "value": true
  },
  "lifeCycleStatus": {
    "type": "Property",
    "value": "example lifeCycleStatus"
  },
  "brand": {
    "type": "Property",
    "value": "example brand"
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
    "value": "Synthetic example generated from the TMF658 LoyaltySwagger 1.0 Swagger schema (the specification has no example payload for ProgramProductSpec); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProgramProductSpec/context.jsonld"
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

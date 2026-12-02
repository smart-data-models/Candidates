<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: LoyaltyAction
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **LoyaltyAction (TM Forum TMF658 LoyaltySwagger 1.0, Swagger definition LoyaltyAction; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:LoyaltyAction:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'LoyaltyAction'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:LoyaltyAction:&lt;tmfId&gt;. Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/id](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/id)
- `tmfTypeAttribute[string]`: Renamed from TMF 'type' (NGSI-LD reserved term). Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/type](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/type)
- `actionAttributes[object]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/actionAttributes.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/actionAttributes.)
- `body[object]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/body.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/body.)
- `headers[object]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/headers.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/headers.)
- `commonName[string]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/commonName.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/commonName.)
- `description[string]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/description.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/description.)
- `action[string]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/action.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/action.)
- `endpoint[string]`: . Model: [https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/endpoint.](https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/endpoint.)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `action`
- `endpoint`
- `id`
- `tmfTypeAttribute`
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
LoyaltyAction:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:LoyaltyAction:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - LoyaltyAction
      description: NGSI-LD Entity type. It must be equal to 'LoyaltyAction'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:LoyaltyAction:<tmfId>.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/id
    tmfTypeAttribute:
      type: string
      description: Renamed from TMF 'type' (NGSI-LD reserved term).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/type
    actionAttributes:
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/actionAttributes.
    body:
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/body.
    headers:
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/headers.
    commonName:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/commonName.
    description:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/description.
    action:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/action.
    endpoint:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF658_LoyaltyManagement/blob/5487fe03e53a5d57a6a885490529979020de3e18/Loyalty_Management.admin.swagger.json#/definitions/LoyaltyAction/properties/endpoint.
  type: object
  description: LoyaltyAction (TM Forum TMF658 LoyaltySwagger 1.0, Swagger definition LoyaltyAction; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfTypeAttribute
  - action
  - endpoint
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/LoyaltyAction/schema.json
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

#### LoyaltyAction NGSI-v2 key-values Example

Here is an example of a LoyaltyAction in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LoyaltyAction:8a5c68e1-0000-4000-8000-0570c1c7f247",
  "type": "LoyaltyAction",
  "tmfId": "8a5c68e1-0000-4000-8000-0570c1c7f247",
  "tmfTypeAttribute": "example type",
  "commonName": "example commonName",
  "description": "Illustrative LoyaltyAction (synthetic example generated from the TMF658 schema).",
  "action": "example action",
  "endpoint": "example endpoint",
  "source": "Synthetic example generated from the TMF658 LoyaltySwagger 1.0 Swagger schema (the specification has no example payload for LoyaltyAction); values are placeholders, not real data."
}
```

</details>

#### LoyaltyAction NGSI-v2 normalized Example

Here is an example of a LoyaltyAction in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LoyaltyAction:8a5c68e1-0000-4000-8000-0570c1c7f247",
  "type": "LoyaltyAction",
  "tmfId": {
    "type": "Text",
    "value": "8a5c68e1-0000-4000-8000-0570c1c7f247"
  },
  "tmfTypeAttribute": {
    "type": "Text",
    "value": "example type"
  },
  "commonName": {
    "type": "Text",
    "value": "example commonName"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative LoyaltyAction (synthetic example generated from the TMF658 schema)."
  },
  "action": {
    "type": "Text",
    "value": "example action"
  },
  "endpoint": {
    "type": "Text",
    "value": "example endpoint"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF658 LoyaltySwagger 1.0 Swagger schema (the specification has no example payload for LoyaltyAction); values are placeholders, not real data."
  }
}
```

</details>

#### LoyaltyAction NGSI-LD key-values Example

Here is an example of a LoyaltyAction in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LoyaltyAction:8a5c68e1-0000-4000-8000-0570c1c7f247",
  "type": "LoyaltyAction",
  "tmfId": "8a5c68e1-0000-4000-8000-0570c1c7f247",
  "tmfTypeAttribute": "example type",
  "commonName": "example commonName",
  "description": "Illustrative LoyaltyAction (synthetic example generated from the TMF658 schema).",
  "action": "example action",
  "endpoint": "example endpoint",
  "source": "Synthetic example generated from the TMF658 LoyaltySwagger 1.0 Swagger schema (the specification has no example payload for LoyaltyAction); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/LoyaltyAction/context.jsonld"
  ]
}
```

</details>

#### LoyaltyAction NGSI-LD normalized Example

Here is an example of a LoyaltyAction in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LoyaltyAction:8a5c68e1-0000-4000-8000-0570c1c7f247",
  "type": "LoyaltyAction",
  "tmfId": {
    "type": "Property",
    "value": "8a5c68e1-0000-4000-8000-0570c1c7f247"
  },
  "tmfTypeAttribute": {
    "type": "Property",
    "value": "example type"
  },
  "commonName": {
    "type": "Property",
    "value": "example commonName"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative LoyaltyAction (synthetic example generated from the TMF658 schema)."
  },
  "action": {
    "type": "Property",
    "value": "example action"
  },
  "endpoint": {
    "type": "Property",
    "value": "example endpoint"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF658 LoyaltySwagger 1.0 Swagger schema (the specification has no example payload for LoyaltyAction); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/LoyaltyAction/context.jsonld"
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

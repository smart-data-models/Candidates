<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: User
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Generic User structure used to define commonalities between sub concepts of PartyUser and Financial User. (TM Forum TMF914 IoT Service Management Component Suite 4.0.0, Swagger definition User; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:User:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'User'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:User:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/id](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/href](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/href)
- `description[string]`: . Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/description.](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/description.)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/@baseType](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/@schemaLocation](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'User' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/@type](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/@type)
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
User:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:User:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - User
      description: NGSI-LD Entity type. It must be equal to 'User'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:User:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/href
    description:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/description.
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''User'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/User/properties/@type
  type: object
  description: Generic User structure used to define commonalities between sub concepts of PartyUser and Financial User. (TM Forum TMF914 IoT Service Management Component Suite 4.0.0, Swagger definition User; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/User/schema.json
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

#### User NGSI-v2 key-values Example

Here is an example of a User in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:User:8f9bfe9d-0000-4000-8000-1345237cb3b2",
  "type": "User",
  "tmfId": "8f9bfe9d-0000-4000-8000-1345237cb3b2",
  "tmfType": "User",
  "description": "Illustrative User (synthetic example generated from the TMF914 schema).",
  "source": "Synthetic example generated from the TMF914 IoT Service Management Component Suite 4.0.0 Swagger schema (the specification has no example payload for User); values are placeholders, not real data."
}
```

</details>

#### User NGSI-v2 normalized Example

Here is an example of a User in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:User:8f9bfe9d-0000-4000-8000-1345237cb3b2",
  "type": "User",
  "tmfId": {
    "type": "Text",
    "value": "8f9bfe9d-0000-4000-8000-1345237cb3b2"
  },
  "tmfType": {
    "type": "Text",
    "value": "User"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative User (synthetic example generated from the TMF914 schema)."
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF914 IoT Service Management Component Suite 4.0.0 Swagger schema (the specification has no example payload for User); values are placeholders, not real data."
  }
}
```

</details>

#### User NGSI-LD key-values Example

Here is an example of a User in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:User:8f9bfe9d-0000-4000-8000-1345237cb3b2",
  "type": "User",
  "tmfId": "8f9bfe9d-0000-4000-8000-1345237cb3b2",
  "tmfType": "User",
  "description": "Illustrative User (synthetic example generated from the TMF914 schema).",
  "source": "Synthetic example generated from the TMF914 IoT Service Management Component Suite 4.0.0 Swagger schema (the specification has no example payload for User); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/User/context.jsonld"
  ]
}
```

</details>

#### User NGSI-LD normalized Example

Here is an example of a User in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:User:8f9bfe9d-0000-4000-8000-1345237cb3b2",
  "type": "User",
  "tmfId": {
    "type": "Property",
    "value": "8f9bfe9d-0000-4000-8000-1345237cb3b2"
  },
  "tmfType": {
    "type": "Property",
    "value": "User"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative User (synthetic example generated from the TMF914 schema)."
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF914 IoT Service Management Component Suite 4.0.0 Swagger schema (the specification has no example payload for User); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/User/context.jsonld"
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

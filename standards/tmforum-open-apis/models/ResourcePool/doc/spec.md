<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ResourcePool
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **manages resource capacity with the resource state (TM Forum TMF685 Resource Pool Management 1.0, Swagger definition ResourcePool; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ResourcePool:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ResourcePool'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). A string. Generic attribute indicating the base class type of the extension class of the current object. Useful only when the class type of the current object is unknown to the implementation. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/@baseType](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A string. Generic attribute containing the link to the schema that defines the structure of the class type of the current object. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/@schemaLocation](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ResourcePool' or a sub-class / extension name. A string. Generic attribute containing the name of the resource class type. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/@type](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/@type)
- `description[string]`: A string. free-text description of the Resource Pool. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/description](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/description)
- `href[string]`: A string. Hyperlink to access the Resource Pool. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/href](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourcePool:&lt;tmfId&gt;. A string. Identifier of an instance of the Resource Pool. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/id](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/id)
- `relatedParty[string]`: A related party defines party or party role linked to a specific entity, who uses the resource of Resource Pool. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/relatedParty](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/relatedParty)
- `resourceCollection[array]`: an aggregate entity consisting of ResourceElement. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/resourceCollection](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/resourceCollection)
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
ResourcePool:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ResourcePool:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ResourcePool
      description: NGSI-LD Entity type. It must be equal to 'ResourcePool'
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
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). A string. Generic attribute indicating the base class type of the extension class of the current object. Useful only when the class type of the current object is unknown to the implementation.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A string. Generic attribute containing the link to the schema that defines the structure of the class type of the current object.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ResourcePool'' or a sub-class / extension name. A string. Generic attribute containing the name of the resource class type.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/@type
    description:
      type: string
      description: A string. free-text description of the Resource Pool.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/description
    href:
      type: string
      description: A string. Hyperlink to access the Resource Pool.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourcePool:<tmfId>. A string. Identifier of an instance of the Resource Pool.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/id
    relatedParty:
      type: string
      description: A related party defines party or party role linked to a specific entity, who uses the resource of Resource Pool.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/relatedParty
    resourceCollection:
      type: array
      items:
        type: object
        description: an aggregate entity consisting of ResourceElement
        properties:
          '@referredType':
            type: string
            description: A string. Indicates the type of the referred object. This attribute is to be used when the object is representing a reference to an existing object instead of the of the object itself.
          href:
            type: string
            description: A string. Hyperlink to access the Resource collection.
          name:
            type: string
            description: Represents a user-friendly identifier of an object.
          objectId:
            type: string
            description: A list of consisted Resources.
      description: an aggregate entity consisting of ResourceElement
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/ResourcePool/properties/resourceCollection
  type: object
  description: manages resource capacity with the resource state (TM Forum TMF685 Resource Pool Management 1.0, Swagger definition ResourcePool; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourcePool/schema.json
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

#### ResourcePool NGSI-v2 key-values Example

Here is an example of a ResourcePool in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourcePool:3f0d3a2f-0000-4000-8000-2c81bc10e505",
  "type": "ResourcePool",
  "tmfId": "3f0d3a2f-0000-4000-8000-2c81bc10e505",
  "tmfType": "ResourcePool",
  "description": "Illustrative ResourcePool (synthetic example generated from the TMF685 schema).",
  "relatedParty": "example relatedParty",
  "source": "Synthetic example generated from the TMF685 Resource Pool Management 1.0 Swagger schema (the specification has no example payload for ResourcePool); values are placeholders, not real data."
}
```

</details>

#### ResourcePool NGSI-v2 normalized Example

Here is an example of a ResourcePool in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourcePool:3f0d3a2f-0000-4000-8000-2c81bc10e505",
  "type": "ResourcePool",
  "tmfId": {
    "type": "Text",
    "value": "3f0d3a2f-0000-4000-8000-2c81bc10e505"
  },
  "tmfType": {
    "type": "Text",
    "value": "ResourcePool"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative ResourcePool (synthetic example generated from the TMF685 schema)."
  },
  "relatedParty": {
    "type": "Text",
    "value": "example relatedParty"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF685 Resource Pool Management 1.0 Swagger schema (the specification has no example payload for ResourcePool); values are placeholders, not real data."
  }
}
```

</details>

#### ResourcePool NGSI-LD key-values Example

Here is an example of a ResourcePool in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourcePool:3f0d3a2f-0000-4000-8000-2c81bc10e505",
  "type": "ResourcePool",
  "tmfId": "3f0d3a2f-0000-4000-8000-2c81bc10e505",
  "tmfType": "ResourcePool",
  "description": "Illustrative ResourcePool (synthetic example generated from the TMF685 schema).",
  "relatedParty": "example relatedParty",
  "source": "Synthetic example generated from the TMF685 Resource Pool Management 1.0 Swagger schema (the specification has no example payload for ResourcePool); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourcePool/context.jsonld"
  ]
}
```

</details>

#### ResourcePool NGSI-LD normalized Example

Here is an example of a ResourcePool in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourcePool:3f0d3a2f-0000-4000-8000-2c81bc10e505",
  "type": "ResourcePool",
  "tmfId": {
    "type": "Property",
    "value": "3f0d3a2f-0000-4000-8000-2c81bc10e505"
  },
  "tmfType": {
    "type": "Property",
    "value": "ResourcePool"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative ResourcePool (synthetic example generated from the TMF685 schema)."
  },
  "relatedParty": {
    "type": "Property",
    "value": "example relatedParty"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF685 Resource Pool Management 1.0 Swagger schema (the specification has no example payload for ResourcePool); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourcePool/context.jsonld"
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

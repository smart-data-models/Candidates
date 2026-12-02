<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Topic
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Is a event channel provided by the Event Streaming API (TM Forum TMF688 Event Streaming API 4.0.0, Swagger definition Topic; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Topic:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Topic'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Topic:&lt;tmfId&gt;. The identifier of the notification. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/id](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/id)
- `href[string]`: Reference of the related entity. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/href](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/href)
- `contentQuery[string]`: is the filter that will be applied on the content of the Event. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/contentQuery](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/contentQuery)
- `headerQuery[string]`: is the filter that will be applied on the Event header properties. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/headerQuery](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/headerQuery)
- `name[string]`: use to identify grouping of events, per domain, per event types, per access control-right and so on. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/name](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/name)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/@baseType](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/@schemaLocation](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Topic' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/@type](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/@type)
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
Topic:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Topic:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Topic
      description: NGSI-LD Entity type. It must be equal to 'Topic'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Topic:<tmfId>. The identifier of the notification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/id
    href:
      type: string
      description: Reference of the related entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/href
    contentQuery:
      type: string
      description: is the filter that will be applied on the content of the Event.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/contentQuery
    headerQuery:
      type: string
      description: is the filter that will be applied on the Event header properties.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/headerQuery
    name:
      type: string
      description: use to identify grouping of events, per domain, per event types, per access control-right and so on.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/name
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Topic'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Topic/properties/@type
  type: object
  description: Is a event channel provided by the Event Streaming API (TM Forum TMF688 Event Streaming API 4.0.0, Swagger definition Topic; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Topic/schema.json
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

#### Topic NGSI-v2 key-values Example

Here is an example of a Topic in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Topic:25812bf4-0000-4000-8000-56959aa5f28d",
  "type": "Topic",
  "tmfId": "25812bf4-0000-4000-8000-56959aa5f28d",
  "tmfType": "Topic",
  "contentQuery": "example contentQuery",
  "headerQuery": "example headerQuery",
  "name": "Example Topic",
  "source": "Synthetic example generated from the TMF688 Event Streaming API 4.0.0 Swagger schema (the specification has no example payload for Topic); values are placeholders, not real data."
}
```

</details>

#### Topic NGSI-v2 normalized Example

Here is an example of a Topic in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Topic:25812bf4-0000-4000-8000-56959aa5f28d",
  "type": "Topic",
  "tmfId": {
    "type": "Text",
    "value": "25812bf4-0000-4000-8000-56959aa5f28d"
  },
  "tmfType": {
    "type": "Text",
    "value": "Topic"
  },
  "contentQuery": {
    "type": "Text",
    "value": "example contentQuery"
  },
  "headerQuery": {
    "type": "Text",
    "value": "example headerQuery"
  },
  "name": {
    "type": "Text",
    "value": "Example Topic"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF688 Event Streaming API 4.0.0 Swagger schema (the specification has no example payload for Topic); values are placeholders, not real data."
  }
}
```

</details>

#### Topic NGSI-LD key-values Example

Here is an example of a Topic in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Topic:25812bf4-0000-4000-8000-56959aa5f28d",
  "type": "Topic",
  "tmfId": "25812bf4-0000-4000-8000-56959aa5f28d",
  "tmfType": "Topic",
  "contentQuery": "example contentQuery",
  "headerQuery": "example headerQuery",
  "name": "Example Topic",
  "source": "Synthetic example generated from the TMF688 Event Streaming API 4.0.0 Swagger schema (the specification has no example payload for Topic); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Topic/context.jsonld"
  ]
}
```

</details>

#### Topic NGSI-LD normalized Example

Here is an example of a Topic in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Topic:25812bf4-0000-4000-8000-56959aa5f28d",
  "type": "Topic",
  "tmfId": {
    "type": "Property",
    "value": "25812bf4-0000-4000-8000-56959aa5f28d"
  },
  "tmfType": {
    "type": "Property",
    "value": "Topic"
  },
  "contentQuery": {
    "type": "Property",
    "value": "example contentQuery"
  },
  "headerQuery": {
    "type": "Property",
    "value": "example headerQuery"
  },
  "name": {
    "type": "Property",
    "value": "Example Topic"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF688 Event Streaming API 4.0.0 Swagger schema (the specification has no example payload for Topic); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Topic/context.jsonld"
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

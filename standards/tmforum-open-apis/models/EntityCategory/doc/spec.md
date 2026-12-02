<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: EntityCategory
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The (entity) category resource is used to group entity catalog items in logical containers. Categories can contain other categories. Resource IDs for categories are strings and are defined by the catalog application. (TM Forum TMF662 Entity Catalog Management 4.0.0, Swagger definition EntityCategory; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:EntityCategory:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'EntityCategory'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:EntityCategory:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/id](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/href](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/href)
- `description[string]`: Description of the category. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/description](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/description)
- `isRoot[boolean]`: If true, this Boolean indicates that the category is a root of categories. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/isRoot](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/isRoot)
- `lastUpdate[date-time]`: Date and time of the last update. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/lastUpdate](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/lifecycleStatus)
- `name[string]`: Name of the category. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/name](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/name)
- `parentId[string]`: Unique identifier of the parent category. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/parentId](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/parentId)
- `version[string]`: Category version. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/version](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/version)
- `childCategory[array]`: The child category(ies) if any, contained in this category. In TMF this is an array of EntityCategoryRef objects; here the NGSI-LD ids of the referenced EntityCategory entities (urn:ngsi-ld:EntityCategory:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/childCategory](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/childCategory)
- `entityCatalogItem[array]`: The catalog items referred to by this category. In TMF this is an array of EntityCatalogItemRef objects; here the NGSI-LD ids of the referenced EntityCatalogItem entities (urn:ngsi-ld:EntityCatalogItem:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/entityCatalogItem](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/entityCatalogItem)
- `validFor[object]`: The period for which the category is valid. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/validFor](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/@baseType](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/@schemaLocation](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'EntityCategory' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/@type](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/@type)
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
EntityCategory:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:EntityCategory:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - EntityCategory
      description: NGSI-LD Entity type. It must be equal to 'EntityCategory'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:EntityCategory:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/href
    description:
      type: string
      description: Description of the category
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/description
    isRoot:
      type: boolean
      description: If true, this Boolean indicates that the category is a root of categories
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/isRoot
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/lifecycleStatus
    name:
      type: string
      description: Name of the category
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/name
    parentId:
      type: string
      description: Unique identifier of the parent category
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/parentId
    version:
      type: string
      description: Category version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/version
    childCategory:
      type: array
      items:
        type: string
        format: uri
      description: The child category(ies) if any, contained in this category. In TMF this is an array of EntityCategoryRef objects; here the NGSI-LD ids of the referenced EntityCategory entities (urn:ngsi-ld:EntityCategory:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/childCategory
    entityCatalogItem:
      type: array
      items:
        type: string
        format: uri
      description: The catalog items referred to by this category. In TMF this is an array of EntityCatalogItemRef objects; here the NGSI-LD ids of the referenced EntityCatalogItem entities (urn:ngsi-ld:EntityCatalogItem:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/entityCatalogItem
    validFor:
      type: object
      description: The period for which the category is valid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/validFor
      properties:
        endDateTime:
          examples:
          - '1985-04-12T23:20:50.52Z'
          type: string
          format: date-time
          description: End of the time period, using IETC-RFC-3339 format
        startDateTime:
          examples:
          - '1985-04-12T23:20:50.52Z'
          type: string
          format: date-time
          description: Start of the time period, using IETC-RFC-3339 format
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''EntityCategory'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCategory/properties/@type
  type: object
  description: The (entity) category resource is used to group entity catalog items in logical containers. Categories can contain other categories. Resource IDs for categories are strings and are defined by the catalog application. (TM Forum TMF662 Entity Catalog Management 4.0.0, Swagger definition EntityCategory; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/EntityCategory/schema.json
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

#### EntityCategory NGSI-v2 key-values Example

Here is an example of a EntityCategory in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EntityCategory:89e9b28e-0000-4000-8000-6e7a6f7396bf",
  "type": "EntityCategory",
  "tmfId": "89e9b28e-0000-4000-8000-6e7a6f7396bf",
  "tmfType": "EntityCategory",
  "description": "Illustrative EntityCategory (synthetic example generated from the TMF662 schema).",
  "isRoot": true,
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example EntityCategory",
  "parentId": "example parentId",
  "version": "example version",
  "childCategory": [
    "urn:ngsi-ld:EntityCategory:89e9b28e-0000-4000-8000-6e7a6f7396bf"
  ],
  "entityCatalogItem": [
    "urn:ngsi-ld:EntityCatalogItem:d8fadffd-0000-4000-8000-e4803b3598af"
  ],
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF662 Entity Catalog Management 4.0.0 Swagger schema (the specification has no example payload for EntityCategory); values are placeholders, not real data."
}
```

</details>

#### EntityCategory NGSI-v2 normalized Example

Here is an example of a EntityCategory in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EntityCategory:89e9b28e-0000-4000-8000-6e7a6f7396bf",
  "type": "EntityCategory",
  "tmfId": {
    "type": "Text",
    "value": "89e9b28e-0000-4000-8000-6e7a6f7396bf"
  },
  "tmfType": {
    "type": "Text",
    "value": "EntityCategory"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative EntityCategory (synthetic example generated from the TMF662 schema)."
  },
  "isRoot": {
    "type": "Boolean",
    "value": true
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "example lifecycleStatus"
  },
  "name": {
    "type": "Text",
    "value": "Example EntityCategory"
  },
  "parentId": {
    "type": "Text",
    "value": "example parentId"
  },
  "version": {
    "type": "Text",
    "value": "example version"
  },
  "childCategory": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:EntityCategory:89e9b28e-0000-4000-8000-6e7a6f7396bf"
    ]
  },
  "entityCatalogItem": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:EntityCatalogItem:d8fadffd-0000-4000-8000-e4803b3598af"
    ]
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF662 Entity Catalog Management 4.0.0 Swagger schema (the specification has no example payload for EntityCategory); values are placeholders, not real data."
  }
}
```

</details>

#### EntityCategory NGSI-LD key-values Example

Here is an example of a EntityCategory in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EntityCategory:89e9b28e-0000-4000-8000-6e7a6f7396bf",
  "type": "EntityCategory",
  "tmfId": "89e9b28e-0000-4000-8000-6e7a6f7396bf",
  "tmfType": "EntityCategory",
  "description": "Illustrative EntityCategory (synthetic example generated from the TMF662 schema).",
  "isRoot": true,
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example EntityCategory",
  "parentId": "example parentId",
  "version": "example version",
  "childCategory": [
    "urn:ngsi-ld:EntityCategory:89e9b28e-0000-4000-8000-6e7a6f7396bf"
  ],
  "entityCatalogItem": [
    "urn:ngsi-ld:EntityCatalogItem:d8fadffd-0000-4000-8000-e4803b3598af"
  ],
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF662 Entity Catalog Management 4.0.0 Swagger schema (the specification has no example payload for EntityCategory); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/EntityCategory/context.jsonld"
  ]
}
```

</details>

#### EntityCategory NGSI-LD normalized Example

Here is an example of a EntityCategory in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EntityCategory:89e9b28e-0000-4000-8000-6e7a6f7396bf",
  "type": "EntityCategory",
  "tmfId": {
    "type": "Property",
    "value": "89e9b28e-0000-4000-8000-6e7a6f7396bf"
  },
  "tmfType": {
    "type": "Property",
    "value": "EntityCategory"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative EntityCategory (synthetic example generated from the TMF662 schema)."
  },
  "isRoot": {
    "type": "Property",
    "value": true
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "example lifecycleStatus"
  },
  "name": {
    "type": "Property",
    "value": "Example EntityCategory"
  },
  "parentId": {
    "type": "Property",
    "value": "example parentId"
  },
  "version": {
    "type": "Property",
    "value": "example version"
  },
  "childCategory": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:EntityCategory:89e9b28e-0000-4000-8000-6e7a6f7396bf"
    ]
  },
  "entityCatalogItem": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:EntityCatalogItem:d8fadffd-0000-4000-8000-e4803b3598af"
    ]
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF662 Entity Catalog Management 4.0.0 Swagger schema (the specification has no example payload for EntityCategory); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/EntityCategory/context.jsonld"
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

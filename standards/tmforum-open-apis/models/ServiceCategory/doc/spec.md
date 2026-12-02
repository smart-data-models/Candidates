<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ServiceCategory
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The (service) category resource is used to group service candidates in logical containers. Categories can contain other categories. (TM Forum TMF633 Service Catalog Management 4.0.0, Swagger definition ServiceCategory; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ServiceCategory:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ServiceCategory'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceCategory:&lt;tmfId&gt;. Unique identifier of the category. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/id](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/id)
- `href[string]`: Reference of the category. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/href](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/href)
- `description[string]`: Description of the category. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/description](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/description)
- `isRoot[boolean]`: If true, this Boolean indicates that the category is a root of categories. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/isRoot](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/isRoot)
- `lastUpdate[date-time]`: Date and time of the last update. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/lastUpdate](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/lifecycleStatus)
- `name[string]`: Name of the category. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/name](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/name)
- `parentId[string]`: Unique identifier of the parent category. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/parentId](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/parentId)
- `version[string]`: ServiceCategory version. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/version](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/version)
- `category[array]`: List of child categories in the tree for in this category. In TMF this is an array of ServiceCategoryRef objects; here the NGSI-LD ids of the referenced ServiceCategory entities (urn:ngsi-ld:ServiceCategory:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/category](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/category)
- `serviceCandidate[array]`: List of service candidates associated with this category. In TMF this is an array of ServiceCandidateRef objects; here the NGSI-LD ids of the referenced ServiceCandidate entities (urn:ngsi-ld:ServiceCandidate:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/serviceCandidate](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/serviceCandidate)
- `validFor[object]`: The period for which the category is valid. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/validFor](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/@baseType](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/@schemaLocation](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ServiceCategory' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/@type](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/@type)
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
ServiceCategory:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ServiceCategory:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ServiceCategory
      description: NGSI-LD Entity type. It must be equal to 'ServiceCategory'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceCategory:<tmfId>. Unique identifier of the category
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/id
    href:
      type: string
      description: Reference of the category
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/href
    description:
      type: string
      description: Description of the category
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/description
    isRoot:
      type: boolean
      description: If true, this Boolean indicates that the category is a root of categories
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/isRoot
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/lifecycleStatus
    name:
      type: string
      description: Name of the category
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/name
    parentId:
      type: string
      description: Unique identifier of the parent category
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/parentId
    version:
      type: string
      description: ServiceCategory version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/version
    category:
      type: array
      items:
        type: string
        format: uri
      description: List of child categories in the tree for in this category. In TMF this is an array of ServiceCategoryRef objects; here the NGSI-LD ids of the referenced ServiceCategory entities (urn:ngsi-ld:ServiceCategory:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/category
    serviceCandidate:
      type: array
      items:
        type: string
        format: uri
      description: List of service candidates associated with this category. In TMF this is an array of ServiceCandidateRef objects; here the NGSI-LD ids of the referenced ServiceCandidate entities (urn:ngsi-ld:ServiceCandidate:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/serviceCandidate
    validFor:
      type: object
      description: The period for which the category is valid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/validFor
      properties:
        endDateTime:
          type: string
          format: date-time
          description: End of the time period, using IETC-RFC-3339 format
        startDateTime:
          type: string
          format: date-time
          description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ServiceCategory'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCategory/properties/@type
  type: object
  description: The (service) category resource is used to group service candidates in logical containers. Categories can contain other categories. (TM Forum TMF633 Service Catalog Management 4.0.0, Swagger definition ServiceCategory; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceCategory/schema.json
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

#### ServiceCategory NGSI-v2 key-values Example

Here is an example of a ServiceCategory in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceCategory:12535d29-0000-4000-8000-310fc217f4d9",
  "type": "ServiceCategory",
  "tmfId": "12535d29-0000-4000-8000-310fc217f4d9",
  "tmfType": "ServiceCategory",
  "description": "Illustrative ServiceCategory (synthetic example generated from the TMF633 schema).",
  "isRoot": true,
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example ServiceCategory",
  "parentId": "example parentId",
  "version": "example version",
  "category": [
    "urn:ngsi-ld:ServiceCategory:12535d29-0000-4000-8000-310fc217f4d9"
  ],
  "serviceCandidate": [
    "urn:ngsi-ld:ServiceCandidate:68ed5550-0000-4000-8000-1fa15341bf21"
  ],
  "validFor": {
    "endDateTime": "2026-01-15T10:00:00Z",
    "startDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF633 Service Catalog Management 4.0.0 Swagger schema (the specification has no example payload for ServiceCategory); values are placeholders, not real data."
}
```

</details>

#### ServiceCategory NGSI-v2 normalized Example

Here is an example of a ServiceCategory in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceCategory:12535d29-0000-4000-8000-310fc217f4d9",
  "type": "ServiceCategory",
  "tmfId": {
    "type": "Text",
    "value": "12535d29-0000-4000-8000-310fc217f4d9"
  },
  "tmfType": {
    "type": "Text",
    "value": "ServiceCategory"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative ServiceCategory (synthetic example generated from the TMF633 schema)."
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
    "value": "Example ServiceCategory"
  },
  "parentId": {
    "type": "Text",
    "value": "example parentId"
  },
  "version": {
    "type": "Text",
    "value": "example version"
  },
  "category": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ServiceCategory:12535d29-0000-4000-8000-310fc217f4d9"
    ]
  },
  "serviceCandidate": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ServiceCandidate:68ed5550-0000-4000-8000-1fa15341bf21"
    ]
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "2026-01-15T10:00:00Z",
      "startDateTime": "2026-01-15T10:00:00Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF633 Service Catalog Management 4.0.0 Swagger schema (the specification has no example payload for ServiceCategory); values are placeholders, not real data."
  }
}
```

</details>

#### ServiceCategory NGSI-LD key-values Example

Here is an example of a ServiceCategory in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceCategory:12535d29-0000-4000-8000-310fc217f4d9",
  "type": "ServiceCategory",
  "tmfId": "12535d29-0000-4000-8000-310fc217f4d9",
  "tmfType": "ServiceCategory",
  "description": "Illustrative ServiceCategory (synthetic example generated from the TMF633 schema).",
  "isRoot": true,
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example ServiceCategory",
  "parentId": "example parentId",
  "version": "example version",
  "category": [
    "urn:ngsi-ld:ServiceCategory:12535d29-0000-4000-8000-310fc217f4d9"
  ],
  "serviceCandidate": [
    "urn:ngsi-ld:ServiceCandidate:68ed5550-0000-4000-8000-1fa15341bf21"
  ],
  "validFor": {
    "endDateTime": "2026-01-15T10:00:00Z",
    "startDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF633 Service Catalog Management 4.0.0 Swagger schema (the specification has no example payload for ServiceCategory); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceCategory/context.jsonld"
  ]
}
```

</details>

#### ServiceCategory NGSI-LD normalized Example

Here is an example of a ServiceCategory in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceCategory:12535d29-0000-4000-8000-310fc217f4d9",
  "type": "ServiceCategory",
  "tmfId": {
    "type": "Property",
    "value": "12535d29-0000-4000-8000-310fc217f4d9"
  },
  "tmfType": {
    "type": "Property",
    "value": "ServiceCategory"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative ServiceCategory (synthetic example generated from the TMF633 schema)."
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
    "value": "Example ServiceCategory"
  },
  "parentId": {
    "type": "Property",
    "value": "example parentId"
  },
  "version": {
    "type": "Property",
    "value": "example version"
  },
  "category": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ServiceCategory:12535d29-0000-4000-8000-310fc217f4d9"
    ]
  },
  "serviceCandidate": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ServiceCandidate:68ed5550-0000-4000-8000-1fa15341bf21"
    ]
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "2026-01-15T10:00:00Z",
      "startDateTime": "2026-01-15T10:00:00Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF633 Service Catalog Management 4.0.0 Swagger schema (the specification has no example payload for ServiceCategory); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceCategory/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: EntityCatalog
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The root entity for entity catalog management. An entity catalog can be defined as a collection of entity catalog items and arranging them in a particular manner based on the need. In comparison to Product, Service and Resource catalogs, the entity catalog is intended for the purpose of providing any SID entity to consumers via a catalog, with its specification and policy providing governance over its content. Even Entity catalog may have an overlap with Product, Service or Resource catalog, it does not replace them. It is primarily intended to address those SID entities which may not be addressed by any of Product, Service or Resource catalog. An entity catalog comprises of a list of RootEntities made available through EntityCatalogItems. This API addresses only RootEntity extended items as EntitySpecification. An entity catalog typically includes name, description and time period that it is valid for. (TM Forum TMF662 Entity Catalog Management 4.0.0, Swagger definition EntityCatalog; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:EntityCatalog:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'EntityCatalog'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:EntityCatalog:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/id](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/href](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/href)
- `description[string]`: Description of this catalog. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/description](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/description)
- `lastUpdate[date-time]`: Date and time of the last update. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/lastUpdate](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/lifecycleStatus)
- `name[string]`: Name of the catalog. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/name](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/name)
- `version[string]`: Catalog version. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/version](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/version)
- `category[array]`: The categories used in this catalog. In TMF this is an array of EntityCategoryRef objects; here the NGSI-LD ids of the referenced EntityCategory entities (urn:ngsi-ld:EntityCategory:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/category](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/category)
- `relatedParty[array]`: The parties who are involved or have an interest in this catalog. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/relatedParty](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/relatedParty)
- `validFor[object]`: The period for which the catalog is valid. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/validFor](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/@baseType](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/@schemaLocation](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'EntityCatalog' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/@type](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/@type)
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
EntityCatalog:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:EntityCatalog:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - EntityCatalog
      description: NGSI-LD Entity type. It must be equal to 'EntityCatalog'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:EntityCatalog:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/href
    description:
      type: string
      description: Description of this catalog
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/description
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/lifecycleStatus
    name:
      type: string
      description: Name of the catalog
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/name
    version:
      type: string
      description: Catalog version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/version
    category:
      type: array
      items:
        type: string
        format: uri
      description: The categories used in this catalog. In TMF this is an array of EntityCategoryRef objects; here the NGSI-LD ids of the referenced EntityCategory entities (urn:ngsi-ld:EntityCategory:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/category
    relatedParty:
      type: array
      items:
        type: object
        description: Related Entity reference. A related party defines party or party role linked to a specific entity.
        required:
        - '@referredType'
        - id
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          name:
            type: string
            description: Name of the related entity.
          role:
            type: string
            description: Role played by the related party
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: The parties who are involved or have an interest in this catalog
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/relatedParty
    validFor:
      type: object
      description: The period for which the catalog is valid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/validFor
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
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''EntityCatalog'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/EntityCatalog/properties/@type
  type: object
  description: The root entity for entity catalog management. An entity catalog can be defined as a collection of entity catalog items and arranging them in a particular manner based on the need. In comparison to Product, Service and Resource catalogs, the entity catalog is intended for the purpose of providing any SID entity to consumers via a catalog, with its specification and policy providing governance over its content. Even Entity catalog may have an overlap with Product, Service or Resource catalog, it does not replace them. It is primarily intended to address those SID entities which may not be addressed by any of Product, Service or Resource catalog. An entity catalog comprises of a list of RootEntities made available through EntityCatalogItems. This API addresses only RootEntity extended items as EntitySpecification. An entity catalog typically includes name, description and time period that it is valid for. (TM Forum TMF662 Entity Catalog Management 4.0.0, Swagger definition EntityCatalog; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/EntityCatalog/schema.json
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

#### EntityCatalog NGSI-v2 key-values Example

Here is an example of a EntityCatalog in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EntityCatalog:491206b5-0000-4000-8000-35b511b4bf56",
  "type": "EntityCatalog",
  "tmfId": "491206b5-0000-4000-8000-35b511b4bf56",
  "tmfType": "EntityCatalog",
  "description": "Illustrative EntityCatalog (synthetic example generated from the TMF662 schema).",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example EntityCatalog",
  "version": "example version",
  "category": [
    "urn:ngsi-ld:EntityCategory:89e9b28e-0000-4000-8000-6e7a6f7396bf"
  ],
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF662 Entity Catalog Management 4.0.0 Swagger schema (the specification has no example payload for EntityCatalog); values are placeholders, not real data."
}
```

</details>

#### EntityCatalog NGSI-v2 normalized Example

Here is an example of a EntityCatalog in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EntityCatalog:491206b5-0000-4000-8000-35b511b4bf56",
  "type": "EntityCatalog",
  "tmfId": {
    "type": "Text",
    "value": "491206b5-0000-4000-8000-35b511b4bf56"
  },
  "tmfType": {
    "type": "Text",
    "value": "EntityCatalog"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative EntityCatalog (synthetic example generated from the TMF662 schema)."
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
    "value": "Example EntityCatalog"
  },
  "version": {
    "type": "Text",
    "value": "example version"
  },
  "category": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:EntityCategory:89e9b28e-0000-4000-8000-6e7a6f7396bf"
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
    "value": "Synthetic example generated from the TMF662 Entity Catalog Management 4.0.0 Swagger schema (the specification has no example payload for EntityCatalog); values are placeholders, not real data."
  }
}
```

</details>

#### EntityCatalog NGSI-LD key-values Example

Here is an example of a EntityCatalog in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EntityCatalog:491206b5-0000-4000-8000-35b511b4bf56",
  "type": "EntityCatalog",
  "tmfId": "491206b5-0000-4000-8000-35b511b4bf56",
  "tmfType": "EntityCatalog",
  "description": "Illustrative EntityCatalog (synthetic example generated from the TMF662 schema).",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example EntityCatalog",
  "version": "example version",
  "category": [
    "urn:ngsi-ld:EntityCategory:89e9b28e-0000-4000-8000-6e7a6f7396bf"
  ],
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF662 Entity Catalog Management 4.0.0 Swagger schema (the specification has no example payload for EntityCatalog); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/EntityCatalog/context.jsonld"
  ]
}
```

</details>

#### EntityCatalog NGSI-LD normalized Example

Here is an example of a EntityCatalog in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EntityCatalog:491206b5-0000-4000-8000-35b511b4bf56",
  "type": "EntityCatalog",
  "tmfId": {
    "type": "Property",
    "value": "491206b5-0000-4000-8000-35b511b4bf56"
  },
  "tmfType": {
    "type": "Property",
    "value": "EntityCatalog"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative EntityCatalog (synthetic example generated from the TMF662 schema)."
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
    "value": "Example EntityCatalog"
  },
  "version": {
    "type": "Property",
    "value": "example version"
  },
  "category": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:EntityCategory:89e9b28e-0000-4000-8000-6e7a6f7396bf"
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
    "value": "Synthetic example generated from the TMF662 Entity Catalog Management 4.0.0 Swagger schema (the specification has no example payload for EntityCatalog); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/EntityCatalog/context.jsonld"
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

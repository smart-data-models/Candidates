<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ServiceCandidate
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **ServiceCandidate is an entity that makes a service specification available to a catalog. A ServiceCandidate and its associated service specification may be published - made visible - in any number of service catalogs, or in none. One service specification can be composed of other service specifications. (TM Forum TMF633 Service Catalog Management 4.0.0, Swagger definition ServiceCandidate; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ServiceCandidate:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ServiceCandidate'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceCandidate:&lt;tmfId&gt;. Unique identifier of this REST resource. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/id](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/id)
- `href[string]`: Hyperlink reference to this REST resource. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/href](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/href)
- `description[string]`: Description of this REST resource. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/description](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/description)
- `lastUpdate[date-time]`: Date and time of the last update of this REST resource. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/lastUpdate](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status of the service candidate. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/lifecycleStatus)
- `name[string]`: Name given to this REST resource. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/name](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/name)
- `version[string]`: the version of service candidate. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/version](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/version)
- `category[array]`: List of categories for this candidate. In TMF this is an array of ServiceCategoryRef objects; here the NGSI-LD ids of the referenced ServiceCategory entities (urn:ngsi-ld:ServiceCategory:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/category](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/category)
- `serviceSpecification[uri]`: The service specification implied by this candidate. In TMF this is a ServiceSpecificationRef object; here the NGSI-LD id of the referenced ServiceSpecification entity (urn:ngsi-ld:ServiceSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/serviceSpecification](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/serviceSpecification)
- `validFor[object]`: The period for which this REST resource is valid. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/validFor](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/@baseType](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/@schemaLocation](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ServiceCandidate' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/@type](https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/@type)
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
ServiceCandidate:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ServiceCandidate:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ServiceCandidate
      description: NGSI-LD Entity type. It must be equal to 'ServiceCandidate'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceCandidate:<tmfId>. Unique identifier of this REST resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/id
    href:
      type: string
      description: Hyperlink reference to this REST resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/href
    description:
      type: string
      description: Description of this REST resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/description
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update of this REST resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status of the service candidate.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/lifecycleStatus
    name:
      type: string
      description: Name given to this REST resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/name
    version:
      type: string
      description: the version of service candidate
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/version
    category:
      type: array
      items:
        type: string
        format: uri
      description: List of categories for this candidate. In TMF this is an array of ServiceCategoryRef objects; here the NGSI-LD ids of the referenced ServiceCategory entities (urn:ngsi-ld:ServiceCategory:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/category
    serviceSpecification:
      type: string
      format: uri
      description: The service specification implied by this candidate. In TMF this is a ServiceSpecificationRef object; here the NGSI-LD id of the referenced ServiceSpecification entity (urn:ngsi-ld:ServiceSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/serviceSpecification
    validFor:
      type: object
      description: The period for which this REST resource is valid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/validFor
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
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ServiceCandidate'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF633_ServiceCatalog/blob/v4.0.0/TMF633-ServiceCatalog-4.0.0.swagger.json#/definitions/ServiceCandidate/properties/@type
  type: object
  description: ServiceCandidate is an entity that makes a service specification available to a catalog. A ServiceCandidate and its associated service specification may be published - made visible - in any number of service catalogs, or in none. One service specification can be composed of other service specifications. (TM Forum TMF633 Service Catalog Management 4.0.0, Swagger definition ServiceCandidate; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceCandidate/schema.json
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

#### ServiceCandidate NGSI-v2 key-values Example

Here is an example of a ServiceCandidate in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceCandidate:68ed5550-0000-4000-8000-1fa15341bf21",
  "type": "ServiceCandidate",
  "tmfId": "68ed5550-0000-4000-8000-1fa15341bf21",
  "tmfType": "ServiceCandidate",
  "description": "Illustrative ServiceCandidate (synthetic example generated from the TMF633 schema).",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example ServiceCandidate",
  "version": "example version",
  "category": [
    "urn:ngsi-ld:ServiceCategory:12535d29-0000-4000-8000-310fc217f4d9"
  ],
  "serviceSpecification": "urn:ngsi-ld:ServiceSpecification:8e49d8a5-0000-4000-8000-3286d8fc4e72",
  "validFor": {
    "endDateTime": "2026-01-15T10:00:00Z",
    "startDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF633 Service Catalog Management 4.0.0 Swagger schema (the specification has no example payload for ServiceCandidate); values are placeholders, not real data."
}
```

</details>

#### ServiceCandidate NGSI-v2 normalized Example

Here is an example of a ServiceCandidate in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceCandidate:68ed5550-0000-4000-8000-1fa15341bf21",
  "type": "ServiceCandidate",
  "tmfId": {
    "type": "Text",
    "value": "68ed5550-0000-4000-8000-1fa15341bf21"
  },
  "tmfType": {
    "type": "Text",
    "value": "ServiceCandidate"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative ServiceCandidate (synthetic example generated from the TMF633 schema)."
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
    "value": "Example ServiceCandidate"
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
  "serviceSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:ServiceSpecification:8e49d8a5-0000-4000-8000-3286d8fc4e72"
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
    "value": "Synthetic example generated from the TMF633 Service Catalog Management 4.0.0 Swagger schema (the specification has no example payload for ServiceCandidate); values are placeholders, not real data."
  }
}
```

</details>

#### ServiceCandidate NGSI-LD key-values Example

Here is an example of a ServiceCandidate in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceCandidate:68ed5550-0000-4000-8000-1fa15341bf21",
  "type": "ServiceCandidate",
  "tmfId": "68ed5550-0000-4000-8000-1fa15341bf21",
  "tmfType": "ServiceCandidate",
  "description": "Illustrative ServiceCandidate (synthetic example generated from the TMF633 schema).",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example ServiceCandidate",
  "version": "example version",
  "category": [
    "urn:ngsi-ld:ServiceCategory:12535d29-0000-4000-8000-310fc217f4d9"
  ],
  "serviceSpecification": "urn:ngsi-ld:ServiceSpecification:8e49d8a5-0000-4000-8000-3286d8fc4e72",
  "validFor": {
    "endDateTime": "2026-01-15T10:00:00Z",
    "startDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF633 Service Catalog Management 4.0.0 Swagger schema (the specification has no example payload for ServiceCandidate); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceCandidate/context.jsonld"
  ]
}
```

</details>

#### ServiceCandidate NGSI-LD normalized Example

Here is an example of a ServiceCandidate in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceCandidate:68ed5550-0000-4000-8000-1fa15341bf21",
  "type": "ServiceCandidate",
  "tmfId": {
    "type": "Property",
    "value": "68ed5550-0000-4000-8000-1fa15341bf21"
  },
  "tmfType": {
    "type": "Property",
    "value": "ServiceCandidate"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative ServiceCandidate (synthetic example generated from the TMF633 schema)."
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
    "value": "Example ServiceCandidate"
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
  "serviceSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ServiceSpecification:8e49d8a5-0000-4000-8000-3286d8fc4e72"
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
    "value": "Synthetic example generated from the TMF633 Service Catalog Management 4.0.0 Swagger schema (the specification has no example payload for ServiceCandidate); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceCandidate/context.jsonld"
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

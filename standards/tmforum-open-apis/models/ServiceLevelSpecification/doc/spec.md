<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ServiceLevelSpecification
=================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A Service Level Specification represents a pre-defined or negotiated set of Service Level Objectives. In addition, certain consequences are associated with not meeting the Service Level Objectives. Service Level Agreements are expressed in terms of Service Level Specifications. (TM Forum TMF657 Service Quality Management 4.0.0, Swagger definition ServiceLevelSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ServiceLevelSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ServiceLevelSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceLevelSpecification:&lt;tmfId&gt;. The identifier to a service level specification. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/id](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/id)
- `href[string]`: The hyperlink to access a service level specification. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/href](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/href)
- `description[string]`: A brief introduction of a service level specification. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/description](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/description)
- `name[string]`: The name of Service Level Specification. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/name](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/name)
- `relatedServiceLevelObjective[array]`: A list of objectives related to this service level specification. In TMF this is an array of ServiceLevelObjectiveRef objects; here the NGSI-LD ids of the referenced ServiceLevelObjective entities (urn:ngsi-ld:ServiceLevelObjective:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/relatedServiceLevelObjective](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/relatedServiceLevelObjective)
- `validFor[object]`: A valid duration of a thing. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/validFor](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/@baseType](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/@schemaLocation](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ServiceLevelSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/@type](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/@type)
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
ServiceLevelSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ServiceLevelSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ServiceLevelSpecification
      description: NGSI-LD Entity type. It must be equal to 'ServiceLevelSpecification'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceLevelSpecification:<tmfId>. The identifier to a service level specification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/id
    href:
      type: string
      description: The hyperlink to access a service level specification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/href
    description:
      type: string
      description: A brief introduction of a service level specification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/description
    name:
      type: string
      description: The name of Service Level Specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/name
    relatedServiceLevelObjective:
      type: array
      items:
        type: string
        format: uri
      description: A list of objectives related to this service level specification. In TMF this is an array of ServiceLevelObjectiveRef objects; here the NGSI-LD ids of the referenced ServiceLevelObjective entities (urn:ngsi-ld:ServiceLevelObjective:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/relatedServiceLevelObjective
    validFor:
      type: object
      description: A valid duration of a thing.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/validFor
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
          description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ServiceLevelSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelSpecification/properties/@type
  type: object
  description: A Service Level Specification represents a pre-defined or negotiated set of Service Level Objectives. In addition, certain consequences are associated with not meeting the Service Level Objectives. Service Level Agreements are expressed in terms of Service Level Specifications. (TM Forum TMF657 Service Quality Management 4.0.0, Swagger definition ServiceLevelSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceLevelSpecification/schema.json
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

#### ServiceLevelSpecification NGSI-v2 key-values Example

Here is an example of a ServiceLevelSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceLevelSpecification:adfa42e7-0000-4000-8000-c4399c180231",
  "type": "ServiceLevelSpecification",
  "tmfId": "adfa42e7-0000-4000-8000-c4399c180231",
  "tmfType": "ServiceLevelSpecification",
  "description": "Illustrative ServiceLevelSpecification (synthetic example generated from the TMF657 schema).",
  "name": "Example ServiceLevelSpecification",
  "relatedServiceLevelObjective": [
    "urn:ngsi-ld:ServiceLevelObjective:bde2882c-0000-4000-8000-f7b52e0d5a64"
  ],
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF657 Service Quality Management 4.0.0 Swagger schema (the specification has no example payload for ServiceLevelSpecification); values are placeholders, not real data."
}
```

</details>

#### ServiceLevelSpecification NGSI-v2 normalized Example

Here is an example of a ServiceLevelSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceLevelSpecification:adfa42e7-0000-4000-8000-c4399c180231",
  "type": "ServiceLevelSpecification",
  "tmfId": {
    "type": "Text",
    "value": "adfa42e7-0000-4000-8000-c4399c180231"
  },
  "tmfType": {
    "type": "Text",
    "value": "ServiceLevelSpecification"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative ServiceLevelSpecification (synthetic example generated from the TMF657 schema)."
  },
  "name": {
    "type": "Text",
    "value": "Example ServiceLevelSpecification"
  },
  "relatedServiceLevelObjective": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ServiceLevelObjective:bde2882c-0000-4000-8000-f7b52e0d5a64"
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
    "value": "Synthetic example generated from the TMF657 Service Quality Management 4.0.0 Swagger schema (the specification has no example payload for ServiceLevelSpecification); values are placeholders, not real data."
  }
}
```

</details>

#### ServiceLevelSpecification NGSI-LD key-values Example

Here is an example of a ServiceLevelSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceLevelSpecification:adfa42e7-0000-4000-8000-c4399c180231",
  "type": "ServiceLevelSpecification",
  "tmfId": "adfa42e7-0000-4000-8000-c4399c180231",
  "tmfType": "ServiceLevelSpecification",
  "description": "Illustrative ServiceLevelSpecification (synthetic example generated from the TMF657 schema).",
  "name": "Example ServiceLevelSpecification",
  "relatedServiceLevelObjective": [
    "urn:ngsi-ld:ServiceLevelObjective:bde2882c-0000-4000-8000-f7b52e0d5a64"
  ],
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF657 Service Quality Management 4.0.0 Swagger schema (the specification has no example payload for ServiceLevelSpecification); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceLevelSpecification/context.jsonld"
  ]
}
```

</details>

#### ServiceLevelSpecification NGSI-LD normalized Example

Here is an example of a ServiceLevelSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceLevelSpecification:adfa42e7-0000-4000-8000-c4399c180231",
  "type": "ServiceLevelSpecification",
  "tmfId": {
    "type": "Property",
    "value": "adfa42e7-0000-4000-8000-c4399c180231"
  },
  "tmfType": {
    "type": "Property",
    "value": "ServiceLevelSpecification"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative ServiceLevelSpecification (synthetic example generated from the TMF657 schema)."
  },
  "name": {
    "type": "Property",
    "value": "Example ServiceLevelSpecification"
  },
  "relatedServiceLevelObjective": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ServiceLevelObjective:bde2882c-0000-4000-8000-f7b52e0d5a64"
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
    "value": "Synthetic example generated from the TMF657 Service Quality Management 4.0.0 Swagger schema (the specification has no example payload for ServiceLevelSpecification); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceLevelSpecification/context.jsonld"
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

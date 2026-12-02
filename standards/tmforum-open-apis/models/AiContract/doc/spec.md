<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AiContract
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An Ai Contract represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications. (TM Forum TMF915 Ai Management 4.0.0, Swagger definition AiContract; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:AiContract:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AiContract'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AiContract:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/id](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/href](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/href)
- `approvalDate[date-time]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/approvalDate.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/approvalDate.)
- `approved[boolean]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/approved.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/approved.)
- `description[string]`: Description of the Service Level Agreement (SLA). Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/description](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/description)
- `name[string]`: Name of the Service Level Agreement (SLA). Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/name](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/name)
- `state[string]`: State of the Service Level Agreement (SLA). Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/state](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/state)
- `version[string]`: Version of the Service Level Agreement (SLA). Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/version](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/version)
- `aiContractSpecification[object]`: Reference to the AI Model Specification. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/aiContractSpecification](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/aiContractSpecification)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `name[string]`: Name of the related entity.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `aiModel[object]`: Reference to the AI Model. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/aiModel](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/aiModel)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `name[string]`: Name of the related entity.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `characteristic[array]`: Describes a given characteristic of an object or entity through a name/value pair. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/characteristic](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/characteristic)
- `relatedParty[array]`: Related Entity reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/relatedParty](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/relatedParty)
- `rule[array]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/rule.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/rule.)
- `template[object]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/template.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/template.)
  - `id[string]`
  - `href[string]`
  - `description[string]`
  - `name[string]`
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `validFor[object]`: Period where the clauses of the SLA are applicable. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/validFor](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/@baseType](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/@schemaLocation](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'AiContract' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/@type](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/@type)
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
AiContract:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:AiContract:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - AiContract
      description: NGSI-LD Entity type. It must be equal to 'AiContract'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AiContract:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/href
    approvalDate:
      type: string
      format: date-time
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/approvalDate.
    approved:
      type: boolean
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/approved.
    description:
      type: string
      description: Description of the Service Level Agreement (SLA)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/description
    name:
      type: string
      description: Name of the Service Level Agreement (SLA)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/name
    state:
      type: string
      description: State of the Service Level Agreement (SLA)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/state
    version:
      type: string
      description: Version of the Service Level Agreement (SLA)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/version
    aiContractSpecification:
      type: object
      description: Reference to the AI Model Specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/aiContractSpecification
      required:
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
    aiModel:
      type: object
      description: Reference to the AI Model
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/aiModel
      required:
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
    characteristic:
      type: array
      items:
        type: object
        description: Describes a given characteristic of an object or entity through a name/value pair.
        required:
        - name
        - value
        properties:
          id:
            type: string
            description: Unique identifier of the characteristic
          name:
            type: string
            description: Name of the characteristic
          valueType:
            type: string
            description: Data type of the value of the characteristic
          characteristicRelationship:
            type: array
            items:
              type: object
              description: Another Characteristic that is related to the current Characteristic;
              properties:
                id:
                  type: string
                  description: Unique identifier of the characteristic
                href:
                  type: string
                  format: uri
                  description: Hyperlink reference
                relationshipType:
                  type: string
                  description: The type of relationship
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
          value:
            description: The value of the characteristic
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
      description: Describes a given characteristic of an object or entity through a name/value pair.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/characteristic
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
      description: Related Entity reference. A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/relatedParty
    rule:
      type: array
      items:
        type: object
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
            description: The name of the rule.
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
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/rule.
    template:
      type: object
      properties:
        id:
          type: string
        href:
          type: string
        description:
          type: string
        name:
          type: string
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
      required:
      - id
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/template.
    validFor:
      type: object
      description: Period where the clauses of the SLA are applicable
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/validFor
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
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''AiContract'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContract/properties/@type
  type: object
  description: An Ai Contract represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications. (TM Forum TMF915 Ai Management 4.0.0, Swagger definition AiContract; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AiContract/schema.json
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

#### AiContract NGSI-v2 key-values Example

Here is an example of a AiContract in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiContract:9dafb37d-0000-4000-8000-42c5c716dae3",
  "type": "AiContract",
  "tmfId": "9dafb37d-0000-4000-8000-42c5c716dae3",
  "tmfType": "AiContract",
  "approvalDate": "2026-01-15T10:00:00Z",
  "approved": true,
  "description": "Illustrative AiContract (synthetic example generated from the TMF915 schema).",
  "name": "Example AiContract",
  "state": "example state",
  "version": "example version",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiContract); values are placeholders, not real data."
}
```

</details>

#### AiContract NGSI-v2 normalized Example

Here is an example of a AiContract in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiContract:9dafb37d-0000-4000-8000-42c5c716dae3",
  "type": "AiContract",
  "tmfId": {
    "type": "Text",
    "value": "9dafb37d-0000-4000-8000-42c5c716dae3"
  },
  "tmfType": {
    "type": "Text",
    "value": "AiContract"
  },
  "approvalDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "approved": {
    "type": "Boolean",
    "value": true
  },
  "description": {
    "type": "Text",
    "value": "Illustrative AiContract (synthetic example generated from the TMF915 schema)."
  },
  "name": {
    "type": "Text",
    "value": "Example AiContract"
  },
  "state": {
    "type": "Text",
    "value": "example state"
  },
  "version": {
    "type": "Text",
    "value": "example version"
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
    "value": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiContract); values are placeholders, not real data."
  }
}
```

</details>

#### AiContract NGSI-LD key-values Example

Here is an example of a AiContract in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiContract:9dafb37d-0000-4000-8000-42c5c716dae3",
  "type": "AiContract",
  "tmfId": "9dafb37d-0000-4000-8000-42c5c716dae3",
  "tmfType": "AiContract",
  "approvalDate": "2026-01-15T10:00:00Z",
  "approved": true,
  "description": "Illustrative AiContract (synthetic example generated from the TMF915 schema).",
  "name": "Example AiContract",
  "state": "example state",
  "version": "example version",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiContract); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AiContract/context.jsonld"
  ]
}
```

</details>

#### AiContract NGSI-LD normalized Example

Here is an example of a AiContract in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiContract:9dafb37d-0000-4000-8000-42c5c716dae3",
  "type": "AiContract",
  "tmfId": {
    "type": "Property",
    "value": "9dafb37d-0000-4000-8000-42c5c716dae3"
  },
  "tmfType": {
    "type": "Property",
    "value": "AiContract"
  },
  "approvalDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "approved": {
    "type": "Property",
    "value": true
  },
  "description": {
    "type": "Property",
    "value": "Illustrative AiContract (synthetic example generated from the TMF915 schema)."
  },
  "name": {
    "type": "Property",
    "value": "Example AiContract"
  },
  "state": {
    "type": "Property",
    "value": "example state"
  },
  "version": {
    "type": "Property",
    "value": "example version"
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
    "value": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiContract); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AiContract/context.jsonld"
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

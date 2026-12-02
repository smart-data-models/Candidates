<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: OpenGatewayProductSpecification
=======================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The specialized ProductSpecification for GSMA Open Gateway Operate API. (TM Forum TMF936 Open Gateway Operate API - Product Catalog 5.0.0, OpenAPI component OpenGatewayProductSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:OpenGatewayProductSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'OpenGatewayProductSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'OpenGatewayProductSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:OpenGatewayProductSpecification:&lt;tmfId&gt;. unique identifier. Recommended UUID format. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/id](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/id)
- `name[string]`: Name of the productSpecification. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/name](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/name)
- `description[string]`: Description of the productSpecification. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/description](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/description)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductSpecification/properties/validFor](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductSpecification/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `lastUpdate[date-time]`: Date and time of the last update. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductSpecification/properties/lastUpdate](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductSpecification/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current ProductSpecification lifecycleStatus with limited enum values for Open Gateway context. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/lifecycleStatus)
- `category[array]`: NOT USED YET IN OPEN GATEWAY CONTEXT. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/category](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/category)
- `productSpecificationRelationship[array]`: A migration, substitution, dependency or exclusivity relationship between/among product specifications. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/productSpecificationRelationship](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/productSpecificationRelationship)
- `allowedAction[array]`: List of actions that can be executed (in context of a product order) on products instantiated from this productSpecification. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductSpecification/properties/allowedAction](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductSpecification/properties/allowedAction)
- `targetProductSchema[object]`: The reference object to the schema and type of target product which is described by product specification. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductSpecification/properties/targetProductSchema](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductSpecification/properties/targetProductSchema)
  - `@type[string]`: Class type of the target product
  - `@schemaLocation[uri]`: This field provides a link to the schema describing the target product
- `version[string]`: Version of the ProductSpecification. Version SHOULD use the semantic versioning X.Y.Z version format where X identifies a major version, Y is the minor version and Z a fix. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/version](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/version)
- `attachment[array]`: This attribute can be used to attach additional documentation for the productSpecification, like technical documentation, frequently asked questions, getting started,. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/attachment](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/attachment)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `tmfType`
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
OpenGatewayProductSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:OpenGatewayProductSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - OpenGatewayProductSpecification
      description: NGSI-LD Entity type. It must be equal to 'OpenGatewayProductSpecification'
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
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''OpenGatewayProductSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      maxLength: 200
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:OpenGatewayProductSpecification:<tmfId>. unique identifier. Recommended UUID format
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/id
    name:
      type: string
      maxLength: 200
      description: Name of the productSpecification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/name
    description:
      type: string
      maxLength: 5000
      description: Description of the productSpecification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/description
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductSpecification/properties/validFor
      properties:
        startDateTime:
          description: Start of the time period, using IETC-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
        endDateTime:
          description: End of the time period, using IETC-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductSpecification/properties/lastUpdate
    lifecycleStatus:
      enum:
      - inTest
      - active
      - retired
      - obsolete
      type: string
      description: Used to indicate the current ProductSpecification lifecycleStatus with limited enum values for Open Gateway context.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/lifecycleStatus
    category:
      type: array
      items:
        type: object
        description: Reference to a category in the catalog. This DCS schema is a subset of the standard CategoryRef schema, that can be extended for specific contexts. This must be done reusing existing attributes in the standard CategoryRef schema or adding specific attributes.
        allOf:
        - allOf:
          - '@type':
              type: string
              description: When sub-classing, this defines the sub-class Extensible name
            '@baseType':
              type: string
              description: When sub-classing, this defines the super-class
            '@schemaLocation':
              type: string
              description: A URI to a JSON-Schema file that defines additional attributes and relationships
          - href:
              type: string
              description: Hyperlink reference
            id:
              type: string
              description: unique identifier
          - id:
              type: string
              description: The identifier of the referred entity.
            href:
              type: string
              description: The URI of the referred entity.
            name:
              type: string
              description: Name of the referred entity.
            '@referredType':
              type: string
              description: The actual type of the target instance when needed for disambiguation.
      description: NOT USED YET IN OPEN GATEWAY CONTEXT.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/category
    productSpecificationRelationship:
      type: array
      items:
        allOf:
        - allOf:
          - allOf:
            - $ref: '#/$defs/Extensible'
            - $ref: '#/$defs/Addressable'
            - id:
                type: string
                description: The identifier of the referred entity.
              href:
                type: string
                description: The URI of the referred entity.
              name:
                type: string
                description: Name of the referred entity.
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
          - relationshipType:
              type: string
              description: 'type of the relationship. Values must be taken from this list (or extended it adding more values for a specific context) : requires, appliesOn'
        - relationshipType:
            description: Indicates the possible values of relationshipType between ProductSpecification. requires means that the related productSpecification is required to be ordered before; appliesOne means that the related productSpecification describes the product to which the productspecification will apply (for example a UsageVolume product applies on an Api product).
            type: string
            enum:
            - requires
            - appliesOn
      description: A migration, substitution, dependency or exclusivity relationship between/among product specifications.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/productSpecificationRelationship
    allowedAction:
      type: array
      items:
        allOf:
        - '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
        - id:
            type: string
            description: Unique identifier of the AllowedProductAction within the array.
          action:
            type: string
            description: 'The name of the action. Values must be taken from this list (or extended it adding more values) : add, modify, delete.'
          '@targetProductOrderItemSchema':
            type: object
            description: The reference object to the schema and type of target product order item which is described by product allowed action
            properties:
              '@type':
                type: string
                description: Class type of the target product order item
              '@schemaLocation':
                type: string
                format: uri
                description: This field provides a link to the schema describing the target product order item
      description: List of actions that can be executed (in context of a product order) on products instantiated from this productSpecification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductSpecification/properties/allowedAction
    targetProductSchema:
      type: object
      description: The reference object to the schema and type of target product which is described by product specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductSpecification/properties/targetProductSchema
      properties:
        '@type':
          type: string
          description: Class type of the target product
        '@schemaLocation':
          type: string
          format: uri
          description: This field provides a link to the schema describing the target product
    version:
      type: string
      description: Version of the ProductSpecification. Version SHOULD use the semantic versioning X.Y.Z version format where X identifies a major version, Y is the minor version and Z a fix.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/version
    attachment:
      type: array
      items:
        allOf:
        - '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
        - attachmentType:
            enum:
            - termsAndConditions
            - developerDocumentation
            type: string
            description: Used to indicate the Attachment attachmentType with limited enum values for Open Gateway context.
          mimeType:
            type: string
            description: a technical characterization of the attachment content format using IETF Mime Types
      description: This attribute can be used to attach additional documentation for the productSpecification, like technical documentation, frequently asked questions, getting started, ...
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductSpecification/properties/attachment
  type: object
  description: The specialized ProductSpecification for GSMA Open Gateway Operate API. (TM Forum TMF936 Open Gateway Operate API - Product Catalog 5.0.0, OpenAPI component OpenGatewayProductSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/OpenGatewayProductSpecification/schema.json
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

#### OpenGatewayProductSpecification NGSI-v2 key-values Example

Here is an example of a OpenGatewayProductSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OpenGatewayProductSpecification:4b6591ef-5ede-4885-9543-0c5e9070ade9",
  "type": "OpenGatewayProductSpecification",
  "tmfType": "ApiProductSpecification",
  "tmfBaseType": "OpenGatewayProductSpecification",
  "tmfId": "4b6591ef-5ede-4885-9543-0c5e9070ade9",
  "name": "Location Verification Antifraud CAMARA API",
  "version": "1.0.0",
  "lifecycleStatus": "active",
  "description": "Location Verification product specification, for antifraud purpose, accessible with CAMARA API.",
  "lastUpdate": "2023-09-23T16:42:23Z",
  "targetProductSchema": {
    "@type": "ApiProductLocationVerificationAntifraud",
    "@schemaLocation": "https://mycsp.com/tmf-api/schemas/Tmf/Product/DCS/GSMAOperateAPI/LocationVerificationAntifraud.schema.json#/definitions/ApiProductLocationVerificationAntifraud"
  },
  "attachment": [
    {
      "@type": "OpenGatewayURLAttachment",
      "url": "https://mycsp.com/OpenGateway/documentation/LocationVerificationDeveloperGuide.html",
      "attachmentType": "developerDocumentation",
      "mimeType": "text/html"
    }
  ],
  "source": "Adapted from the example payload 'Retrieve_a_productSpecification_by_id_response' of the TMF936 Open Gateway Operate API - Product Catalog 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### OpenGatewayProductSpecification NGSI-v2 normalized Example

Here is an example of a OpenGatewayProductSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OpenGatewayProductSpecification:4b6591ef-5ede-4885-9543-0c5e9070ade9",
  "type": "OpenGatewayProductSpecification",
  "tmfType": {
    "type": "Text",
    "value": "ApiProductSpecification"
  },
  "tmfBaseType": {
    "type": "Text",
    "value": "OpenGatewayProductSpecification"
  },
  "tmfId": {
    "type": "Text",
    "value": "4b6591ef-5ede-4885-9543-0c5e9070ade9"
  },
  "name": {
    "type": "Text",
    "value": "Location Verification Antifraud CAMARA API"
  },
  "version": {
    "type": "Text",
    "value": "1.0.0"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "active"
  },
  "description": {
    "type": "Text",
    "value": "Location Verification product specification, for antifraud purpose, accessible with CAMARA API."
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2023-09-23T16:42:23Z"
  },
  "targetProductSchema": {
    "type": "StructuredValue",
    "value": {
      "@type": "ApiProductLocationVerificationAntifraud",
      "@schemaLocation": "https://mycsp.com/tmf-api/schemas/Tmf/Product/DCS/GSMAOperateAPI/LocationVerificationAntifraud.schema.json#/definitions/ApiProductLocationVerificationAntifraud"
    }
  },
  "attachment": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "OpenGatewayURLAttachment",
        "url": "https://mycsp.com/OpenGateway/documentation/LocationVerificationDeveloperGuide.html",
        "attachmentType": "developerDocumentation",
        "mimeType": "text/html"
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Retrieve_a_productSpecification_by_id_response' of the TMF936 Open Gateway Operate API - Product Catalog 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### OpenGatewayProductSpecification NGSI-LD key-values Example

Here is an example of a OpenGatewayProductSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OpenGatewayProductSpecification:4b6591ef-5ede-4885-9543-0c5e9070ade9",
  "type": "OpenGatewayProductSpecification",
  "tmfType": "ApiProductSpecification",
  "tmfBaseType": "OpenGatewayProductSpecification",
  "tmfId": "4b6591ef-5ede-4885-9543-0c5e9070ade9",
  "name": "Location Verification Antifraud CAMARA API",
  "version": "1.0.0",
  "lifecycleStatus": "active",
  "description": "Location Verification product specification, for antifraud purpose, accessible with CAMARA API.",
  "lastUpdate": "2023-09-23T16:42:23Z",
  "targetProductSchema": {
    "@type": "ApiProductLocationVerificationAntifraud",
    "@schemaLocation": "https://mycsp.com/tmf-api/schemas/Tmf/Product/DCS/GSMAOperateAPI/LocationVerificationAntifraud.schema.json#/definitions/ApiProductLocationVerificationAntifraud"
  },
  "attachment": [
    {
      "@type": "OpenGatewayURLAttachment",
      "url": "https://mycsp.com/OpenGateway/documentation/LocationVerificationDeveloperGuide.html",
      "attachmentType": "developerDocumentation",
      "mimeType": "text/html"
    }
  ],
  "source": "Adapted from the example payload 'Retrieve_a_productSpecification_by_id_response' of the TMF936 Open Gateway Operate API - Product Catalog 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/OpenGatewayProductSpecification/context.jsonld"
  ]
}
```

</details>

#### OpenGatewayProductSpecification NGSI-LD normalized Example

Here is an example of a OpenGatewayProductSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OpenGatewayProductSpecification:4b6591ef-5ede-4885-9543-0c5e9070ade9",
  "type": "OpenGatewayProductSpecification",
  "tmfType": {
    "type": "Property",
    "value": "ApiProductSpecification"
  },
  "tmfBaseType": {
    "type": "Property",
    "value": "OpenGatewayProductSpecification"
  },
  "tmfId": {
    "type": "Property",
    "value": "4b6591ef-5ede-4885-9543-0c5e9070ade9"
  },
  "name": {
    "type": "Property",
    "value": "Location Verification Antifraud CAMARA API"
  },
  "version": {
    "type": "Property",
    "value": "1.0.0"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "active"
  },
  "description": {
    "type": "Property",
    "value": "Location Verification product specification, for antifraud purpose, accessible with CAMARA API."
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2023-09-23T16:42:23Z"
  },
  "targetProductSchema": {
    "type": "Property",
    "value": {
      "@type": "ApiProductLocationVerificationAntifraud",
      "@schemaLocation": "https://mycsp.com/tmf-api/schemas/Tmf/Product/DCS/GSMAOperateAPI/LocationVerificationAntifraud.schema.json#/definitions/ApiProductLocationVerificationAntifraud"
    }
  },
  "attachment": {
    "type": "Property",
    "value": [
      {
        "@type": "OpenGatewayURLAttachment",
        "url": "https://mycsp.com/OpenGateway/documentation/LocationVerificationDeveloperGuide.html",
        "attachmentType": "developerDocumentation",
        "mimeType": "text/html"
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Retrieve_a_productSpecification_by_id_response' of the TMF936 Open Gateway Operate API - Product Catalog 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/OpenGatewayProductSpecification/context.jsonld"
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

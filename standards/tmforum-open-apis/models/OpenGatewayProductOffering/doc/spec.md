<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: OpenGatewayProductOffering
==================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The specialized ProductOffering for GSMA Open Gateway Operate API. (TM Forum TMF936 Open Gateway Operate API - Product Catalog 5.0.0, OpenAPI component OpenGatewayProductOffering; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:OpenGatewayProductOffering:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'OpenGatewayProductOffering'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'OpenGatewayProductOffering' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:OpenGatewayProductOffering:&lt;tmfId&gt;. unique identifier. Recommended UUID format. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/id](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/id)
- `name[string]`: Name of the productOffering. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/name](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/name)
- `description[string]`: Description of the productOffering. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/description](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/description)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductOffering/properties/validFor](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductOffering/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `lastUpdate[date-time]`: Date and time of the last update. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductOffering/properties/lastUpdate](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductOffering/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the ProductOffering lifecycleStatus with limited enum values for Open Gateway context. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/lifecycleStatus)
- `category[array]`: NOT USED YET IN OPEN GATEWAY CONTEXT. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/category](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/category)
- `productOfferingPrice[array]`: An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased. The price is valid for a defined period of time and may not represent the actual price paid by a customer. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/productOfferingPrice](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/productOfferingPrice)
- `allowedAction[array]`: List of actions that can be executed (in context of a product order) on products instantiated from this offering. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/allowedAction](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/allowedAction)
- `productSpecification[uri]`: The specialized ProductSpecification for GSMA Open Gateway Operate API. In TMF this is a OpenGatewayProductSpecificationRef object; here the NGSI-LD id of the referenced OpenGatewayProductSpecification entity (urn:ngsi-ld:OpenGatewayProductSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/productSpecification](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/productSpecification)
- `version[string]`: Version of the ProductOffering. Version SHOULD use the semantic versioning X.Y.Z version format where X identifies a major version, Y is the minor version and Z a fix. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/version](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/version)
- `productOfferingTermOrConditionSpecification[array]`: List of ProductOfferingTermOrConditionSpecification applicable for the ProductOffering. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/productOfferingTermOrConditionSpecification](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/productOfferingTermOrConditionSpecification)
- `bundledProductOffering[array]`: A type of ProductOffering that belongs to a grouping of ProductOfferings made available to the market. It inherits of all attributes of ProductOffering. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/bundledProductOffering](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/bundledProductOffering)
- `attachment[array]`: This attribute can be used to attach additional documentation for the productOffering, like marketing documentation. Model: [https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/attachment](https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/attachment)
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
OpenGatewayProductOffering:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:OpenGatewayProductOffering:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - OpenGatewayProductOffering
      description: NGSI-LD Entity type. It must be equal to 'OpenGatewayProductOffering'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''OpenGatewayProductOffering'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:OpenGatewayProductOffering:<tmfId>. unique identifier. Recommended UUID format
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/id
    name:
      type: string
      maxLength: 200
      description: Name of the productOffering
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/name
    description:
      type: string
      maxLength: 5000
      description: Description of the productOffering
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/description
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductOffering/properties/validFor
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
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/DcsProductOffering/properties/lastUpdate
    lifecycleStatus:
      enum:
      - inTest
      - active
      - launched
      - retired
      - obsolete
      type: string
      description: Used to indicate the ProductOffering lifecycleStatus with limited enum values for Open Gateway context.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/lifecycleStatus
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
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/category
    productOfferingPrice:
      type: array
      items:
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
          - id:
              type: string
              description: Unique identifier of the ProductOfferingPrice within the array.
            name:
              type: string
              description: Name of the productOfferingPrice
            description:
              type: string
              description: Description of the productOfferingPrice
            validFor:
              type: object
              description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
              properties:
                startDateTime: {}
                endDateTime: {}
            lastUpdate:
              type: string
              format: date-time
              description: the last update time of this ProductOfferingPrice
            lifecycleStatus:
              type: string
              description: 'Used to indicate the current lifecycle status. Values must be taken from this list (or extended it adding more values for a specific context) : inStudy, inDesign, inTest, active, launched, retired, obsolete, rejected.'
            priceType:
              type: string
              description: 'Used to indicate the current price type. Values must be taken from this list (or extended it adding more values for a specific context) : usage, oneTime, recurring, discountFee, discountPercentage, taxFee, taxPercentage, taxRule, replacementUsage, remplacementOneTime, replacementRecurring.'
        - name:
            type: string
            description: Name of the productOfferingPrice
            maxLength: 200
          description:
            type: string
            description: Description of the productOfferingPrice
            maxLength: 5000
          lifecycleStatus:
            enum:
            - inTest
            - active
            - retired
            - obsolete
            type: string
            description: Used to indicate the current ProductOfferingPrice lifecyclestatus with limited enum values for Open Gateway context.
          priceType:
            enum:
            - composite
            type: string
            description: Used to indicate the ProductOfferingPrice priceType with limited enum values for Open Gateway context. Kept for base schema ProductOfferingPrice backward compatibility reason.
      description: An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased. The price is valid for a defined period of time and may not represent the actual price paid by a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/productOfferingPrice
    allowedAction:
      type: array
      items:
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
                '@type': {}
                '@schemaLocation': {}
        - action:
            enum:
            - add
            - delete
            type: string
            description: Used to indicate the AllowedProductAction action with limited enum values for Open Gateway context.
      description: List of actions that can be executed (in context of a product order) on products instantiated from this offering
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/allowedAction
    productSpecification:
      type: string
      format: uri
      description: The specialized ProductSpecification for GSMA Open Gateway Operate API. In TMF this is a OpenGatewayProductSpecificationRef object; here the NGSI-LD id of the referenced OpenGatewayProductSpecification entity (urn:ngsi-ld:OpenGatewayProductSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/productSpecification
    version:
      type: string
      description: Version of the ProductOffering. Version SHOULD use the semantic versioning X.Y.Z version format where X identifies a major version, Y is the minor version and Z a fix.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/version
    productOfferingTermOrConditionSpecification:
      type: array
      items:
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
          - id:
              type: string
              description: Locally unique identifier of the productOfferingTermOrConditionSpecification within its product offering
            name:
              type: string
              description: Name of the productOfferingTermOrConditionSpecification
            description:
              type: string
              description: A narrative that explains in detail what the productOfferingTermOrConditionSpecification is
        - attachment:
            allOf:
            - allOf:
              - $ref: '#/$defs/Extensible'
              - attachmentType:
                  $ref: '#/$defs/OpenGatewayAttachmentType'
                mimeType:
                  type: string
                  description: a technical characterization of the attachment content format using IETF Mime Types
            - type: object
              description: Binary file attachment.
              properties:
                content:
                  type: string
                  format: base64
                  description: The actual contents of the attachment object, if embedded, encoded as base64
                mimeType:
                  type: string
                  description: Describes the possible values for the mimeType of the attachment. A media type (also known as a Multipurpose Internet Mail Extensions or MIME type) indicates the nature and format of a document, file, or assortment of bytes. MIME types are defined and standardized in IETF's RFC 6838.
                  enum:
                  - application/pdf
      description: List of ProductOfferingTermOrConditionSpecification applicable for the ProductOffering.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/productOfferingTermOrConditionSpecification
    bundledProductOffering:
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
          - version:
              type: string
              description: Version of the product offering
        - bundledProductOfferingOption:
            allOf:
            - type: object
              description: Base Extensible schema for use in TMForum Open-APIs - When used for in a schema it means that the Entity described by the schema MUST be extended with the @type
              properties:
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class Extensible name
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
              required:
              - '@type'
            - type: object
              description: A set of numbers that specifies the lower and upper limits for a ProductOffering that can be procured as part of the related BundledProductOffering. Values can range from 0 to unbounded
              properties:
                numberRelOfferDefault:
                  type: integer
                  description: Default number of produc offereings that should be procured as part of the related BundledProductOffering
                numberRelOfferLowerLimit:
                  type: integer
                  description: lower limit for a product offering that can be procured as part of the related BundledProductOffering
                numberRelOfferUpperLimit:
                  type: integer
                  description: upper limit for a product offering that can be procured as part of the related BundledProductOffering
      description: A type of ProductOffering that belongs to a grouping of ProductOfferings made available to the market. It inherits of all attributes of ProductOffering.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/bundledProductOffering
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
      description: This attribute can be used to attach additional documentation for the productOffering, like marketing documentation ...
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF936_OperateProductCatalog/blob/v5.0.0/TMF936-Open_Gateway_Operate_API_-_Product_Catalog-v5.0.0.oas.yaml#/components/schemas/OpenGatewayProductOffering/properties/attachment
  type: object
  description: The specialized ProductOffering for GSMA Open Gateway Operate API. (TM Forum TMF936 Open Gateway Operate API - Product Catalog 5.0.0, OpenAPI component OpenGatewayProductOffering; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/OpenGatewayProductOffering/schema.json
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

#### OpenGatewayProductOffering NGSI-v2 key-values Example

Here is an example of a OpenGatewayProductOffering in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OpenGatewayProductOffering:2d4ef4d3-08ce-441d-ac76-133b6dad0ccb",
  "type": "OpenGatewayProductOffering",
  "tmfId": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb",
  "tmfType": "OpenGatewayProductOffering",
  "tmfBaseType": "DcsProductOffering",
  "lifecycleStatus": "launched",
  "version": "1.0.0",
  "name": "Location Verification Antifraud CAMARA API Standalone",
  "description": "Location Verification product offering standalone, for antifraud purpose, accessible with CAMARA API.",
  "lastUpdate": "2023-07-01T00:00:00Z",
  "allowedAction": [
    {
      "@type": "OpenGatewayAllowedProductAction",
      "id": "1",
      "action": "add",
      "@targetProductOrderItemSchema": {
        "@type": "ProductOrderItemAddLocationVerificationAntifraudStandalone",
        "@schemaLocation": "https://mycsp.com/tmf-api/schemas/Tmf/Product/DCS/GSMAOperateAPI/LocationVerificationAntifraudStandalone.schema.json#/definitions/ProductOrderItemAddLocationVerificationAntifraudStandalone"
      }
    },
    {
      "@type": "OpenGatewayAllowedProductAction",
      "id": "2",
      "action": "delete",
      "@targetProductOrderItemSchema": {
        "@type": "DcsProductOrderItemDelete",
        "@schemaLocation": "https://mycsp.com/tmf-api/schemas/Tmf/Product/DCS/DcsProductOrderItemDelete.schema.json#/definitions/DcsProductOrderItemDelete"
      }
    }
  ],
  "productSpecification": "urn:ngsi-ld:OpenGatewayProductSpecification:4b6591ef-5ede-4885-9543-0c5e9070ade9",
  "productOfferingTermOrConditionSpecification": [
    {
      "@type": "OpenGatewayProductOfferingTermOrConditionSpecification",
      "id": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb_terms_1",
      "name": "Location Verification Antifraud CAMARA API Standalone Product Offering Terms and Conditions for ApplicationOwner",
      "description": "Terms and conditions to be approved by ApplicationOwner at the order.",
      "attachment": {
        "@type": "OpenGatewayFileAttachment",
        "content": "JVBERi0xL...DQolJUVPRg==",
        "mimeType": "application/pdf",
        "attachmentType": "termsAndConditions"
      }
    }
  ],
  "productOfferingPrice": [
    {
      "id": "1",
      "@type": "OpenGatewayProductOfferingPrice",
      "lifecycleStatus": "active",
      "name": "Location Verification Antifraud CAMARA API Standalone Usage Price",
      "description": "Location Verification for Antifraud standalone product offering price. 8 EUR per API call for usage verify location for FR, ES and GB. 8 USD per API call for usage verify location for US.",
      "lastUpdate": "2023-09-01T00:00:00Z",
      "priceType": "composite"
    }
  ],
  "source": "Adapted from the example payload 'Retrieve_a_bundle_productOffering_response' of the TMF936 Open Gateway Operate API - Product Catalog 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### OpenGatewayProductOffering NGSI-v2 normalized Example

Here is an example of a OpenGatewayProductOffering in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OpenGatewayProductOffering:2d4ef4d3-08ce-441d-ac76-133b6dad0ccb",
  "type": "OpenGatewayProductOffering",
  "tmfId": {
    "type": "Text",
    "value": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb"
  },
  "tmfType": {
    "type": "Text",
    "value": "OpenGatewayProductOffering"
  },
  "tmfBaseType": {
    "type": "Text",
    "value": "DcsProductOffering"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "launched"
  },
  "version": {
    "type": "Text",
    "value": "1.0.0"
  },
  "name": {
    "type": "Text",
    "value": "Location Verification Antifraud CAMARA API Standalone"
  },
  "description": {
    "type": "Text",
    "value": "Location Verification product offering standalone, for antifraud purpose, accessible with CAMARA API."
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2023-07-01T00:00:00Z"
  },
  "allowedAction": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "OpenGatewayAllowedProductAction",
        "id": "1",
        "action": "add",
        "@targetProductOrderItemSchema": {
          "@type": "ProductOrderItemAddLocationVerificationAntifraudStandalone",
          "@schemaLocation": "https://mycsp.com/tmf-api/schemas/Tmf/Product/DCS/GSMAOperateAPI/LocationVerificationAntifraudStandalone.schema.json#/definitions/ProductOrderItemAddLocationVerificationAntifraudStandalone"
        }
      },
      {
        "@type": "OpenGatewayAllowedProductAction",
        "id": "2",
        "action": "delete",
        "@targetProductOrderItemSchema": {
          "@type": "DcsProductOrderItemDelete",
          "@schemaLocation": "https://mycsp.com/tmf-api/schemas/Tmf/Product/DCS/DcsProductOrderItemDelete.schema.json#/definitions/DcsProductOrderItemDelete"
        }
      }
    ]
  },
  "productSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:OpenGatewayProductSpecification:4b6591ef-5ede-4885-9543-0c5e9070ade9"
  },
  "productOfferingTermOrConditionSpecification": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "OpenGatewayProductOfferingTermOrConditionSpecification",
        "id": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb_terms_1",
        "name": "Location Verification Antifraud CAMARA API Standalone Product Offering Terms and Conditions for ApplicationOwner",
        "description": "Terms and conditions to be approved by ApplicationOwner at the order.",
        "attachment": {
          "@type": "OpenGatewayFileAttachment",
          "content": "JVBERi0xL...DQolJUVPRg==",
          "mimeType": "application/pdf",
          "attachmentType": "termsAndConditions"
        }
      }
    ]
  },
  "productOfferingPrice": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1",
        "@type": "OpenGatewayProductOfferingPrice",
        "lifecycleStatus": "active",
        "name": "Location Verification Antifraud CAMARA API Standalone Usage Price",
        "description": "Location Verification for Antifraud standalone product offering price. 8 EUR per API call for usage verify location for FR, ES and GB. 8 USD per API call for usage verify location for US.",
        "lastUpdate": "2023-09-01T00:00:00Z",
        "priceType": "composite"
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Retrieve_a_bundle_productOffering_response' of the TMF936 Open Gateway Operate API - Product Catalog 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### OpenGatewayProductOffering NGSI-LD key-values Example

Here is an example of a OpenGatewayProductOffering in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OpenGatewayProductOffering:2d4ef4d3-08ce-441d-ac76-133b6dad0ccb",
  "type": "OpenGatewayProductOffering",
  "tmfId": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb",
  "tmfType": "OpenGatewayProductOffering",
  "tmfBaseType": "DcsProductOffering",
  "lifecycleStatus": "launched",
  "version": "1.0.0",
  "name": "Location Verification Antifraud CAMARA API Standalone",
  "description": "Location Verification product offering standalone, for antifraud purpose, accessible with CAMARA API.",
  "lastUpdate": "2023-07-01T00:00:00Z",
  "allowedAction": [
    {
      "@type": "OpenGatewayAllowedProductAction",
      "id": "1",
      "action": "add",
      "@targetProductOrderItemSchema": {
        "@type": "ProductOrderItemAddLocationVerificationAntifraudStandalone",
        "@schemaLocation": "https://mycsp.com/tmf-api/schemas/Tmf/Product/DCS/GSMAOperateAPI/LocationVerificationAntifraudStandalone.schema.json#/definitions/ProductOrderItemAddLocationVerificationAntifraudStandalone"
      }
    },
    {
      "@type": "OpenGatewayAllowedProductAction",
      "id": "2",
      "action": "delete",
      "@targetProductOrderItemSchema": {
        "@type": "DcsProductOrderItemDelete",
        "@schemaLocation": "https://mycsp.com/tmf-api/schemas/Tmf/Product/DCS/DcsProductOrderItemDelete.schema.json#/definitions/DcsProductOrderItemDelete"
      }
    }
  ],
  "productSpecification": "urn:ngsi-ld:OpenGatewayProductSpecification:4b6591ef-5ede-4885-9543-0c5e9070ade9",
  "productOfferingTermOrConditionSpecification": [
    {
      "@type": "OpenGatewayProductOfferingTermOrConditionSpecification",
      "id": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb_terms_1",
      "name": "Location Verification Antifraud CAMARA API Standalone Product Offering Terms and Conditions for ApplicationOwner",
      "description": "Terms and conditions to be approved by ApplicationOwner at the order.",
      "attachment": {
        "@type": "OpenGatewayFileAttachment",
        "content": "JVBERi0xL...DQolJUVPRg==",
        "mimeType": "application/pdf",
        "attachmentType": "termsAndConditions"
      }
    }
  ],
  "productOfferingPrice": [
    {
      "id": "1",
      "@type": "OpenGatewayProductOfferingPrice",
      "lifecycleStatus": "active",
      "name": "Location Verification Antifraud CAMARA API Standalone Usage Price",
      "description": "Location Verification for Antifraud standalone product offering price. 8 EUR per API call for usage verify location for FR, ES and GB. 8 USD per API call for usage verify location for US.",
      "lastUpdate": "2023-09-01T00:00:00Z",
      "priceType": "composite"
    }
  ],
  "source": "Adapted from the example payload 'Retrieve_a_bundle_productOffering_response' of the TMF936 Open Gateway Operate API - Product Catalog 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/OpenGatewayProductOffering/context.jsonld"
  ]
}
```

</details>

#### OpenGatewayProductOffering NGSI-LD normalized Example

Here is an example of a OpenGatewayProductOffering in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OpenGatewayProductOffering:2d4ef4d3-08ce-441d-ac76-133b6dad0ccb",
  "type": "OpenGatewayProductOffering",
  "tmfId": {
    "type": "Property",
    "value": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb"
  },
  "tmfType": {
    "type": "Property",
    "value": "OpenGatewayProductOffering"
  },
  "tmfBaseType": {
    "type": "Property",
    "value": "DcsProductOffering"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "launched"
  },
  "version": {
    "type": "Property",
    "value": "1.0.0"
  },
  "name": {
    "type": "Property",
    "value": "Location Verification Antifraud CAMARA API Standalone"
  },
  "description": {
    "type": "Property",
    "value": "Location Verification product offering standalone, for antifraud purpose, accessible with CAMARA API."
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2023-07-01T00:00:00Z"
  },
  "allowedAction": {
    "type": "Property",
    "value": [
      {
        "@type": "OpenGatewayAllowedProductAction",
        "id": "1",
        "action": "add",
        "@targetProductOrderItemSchema": {
          "@type": "ProductOrderItemAddLocationVerificationAntifraudStandalone",
          "@schemaLocation": "https://mycsp.com/tmf-api/schemas/Tmf/Product/DCS/GSMAOperateAPI/LocationVerificationAntifraudStandalone.schema.json#/definitions/ProductOrderItemAddLocationVerificationAntifraudStandalone"
        }
      },
      {
        "@type": "OpenGatewayAllowedProductAction",
        "id": "2",
        "action": "delete",
        "@targetProductOrderItemSchema": {
          "@type": "DcsProductOrderItemDelete",
          "@schemaLocation": "https://mycsp.com/tmf-api/schemas/Tmf/Product/DCS/DcsProductOrderItemDelete.schema.json#/definitions/DcsProductOrderItemDelete"
        }
      }
    ]
  },
  "productSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OpenGatewayProductSpecification:4b6591ef-5ede-4885-9543-0c5e9070ade9"
  },
  "productOfferingTermOrConditionSpecification": {
    "type": "Property",
    "value": [
      {
        "@type": "OpenGatewayProductOfferingTermOrConditionSpecification",
        "id": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb_terms_1",
        "name": "Location Verification Antifraud CAMARA API Standalone Product Offering Terms and Conditions for ApplicationOwner",
        "description": "Terms and conditions to be approved by ApplicationOwner at the order.",
        "attachment": {
          "@type": "OpenGatewayFileAttachment",
          "content": "JVBERi0xL...DQolJUVPRg==",
          "mimeType": "application/pdf",
          "attachmentType": "termsAndConditions"
        }
      }
    ]
  },
  "productOfferingPrice": {
    "type": "Property",
    "value": [
      {
        "id": "1",
        "@type": "OpenGatewayProductOfferingPrice",
        "lifecycleStatus": "active",
        "name": "Location Verification Antifraud CAMARA API Standalone Usage Price",
        "description": "Location Verification for Antifraud standalone product offering price. 8 EUR per API call for usage verify location for FR, ES and GB. 8 USD per API call for usage verify location for US.",
        "lastUpdate": "2023-09-01T00:00:00Z",
        "priceType": "composite"
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Retrieve_a_bundle_productOffering_response' of the TMF936 Open Gateway Operate API - Product Catalog 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/OpenGatewayProductOffering/context.jsonld"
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

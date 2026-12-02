<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ProductStock
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **ProductStock is a base class for defining a product (or configured product with values characteristic) stock level. (TM Forum TMF687 Stock Management 4.0.0, Swagger definition ProductStock; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ProductStock:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ProductStock'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductStock:&lt;tmfId&gt;. Unique identifier of the ProductStock. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/id](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/id)
- `href[string]`: Reference of the ProductStock. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/href](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/href)
- `creationDate[date-time]`: Date when the ProductStock was created (whatever its status). Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/creationDate](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/creationDate)
- `description[string]`: Free-text description of the ProductStock. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/description](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/description)
- `lastInventoryDate[date-time]`: Last inventory count date for this ProductStock. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/lastInventoryDate](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/lastInventoryDate)
- `lastUpdate[date-time]`: Last date when the ProductStock record was updated. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/lastUpdate](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/lastUpdate)
- `name[string]`: Name of the ProductStock. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/name](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/name)
- `replenishmentDate[date-time]`: Planned date for future replenishment for this ProductStock. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/replenishmentDate](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/replenishmentDate)
- `stockLevelCategory[string]`: Category of the ProductStock. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/stockLevelCategory](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/stockLevelCategory)
- `channel[array]`: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/channel](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/channel)
- `marketSegment[array]`: provides references to the corresponding market segment as target of a product stock. A market segment is grouping of Parties, GeographicAreas, SalesChannels, and so forth. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/marketSegment](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/marketSegment)
- `maxStockLevel[object]`: An amount in a given unit. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/maxStockLevel](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/maxStockLevel)
  - `amount[float]`: Numeric value in a given unit
  - `units[string]`: Unit
- `minStockLevel[object]`: An amount in a given unit. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/minStockLevel](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/minStockLevel)
  - `amount[float]`: Numeric value in a given unit
  - `units[string]`: Unit
- `place[object]`: Used to define a place useful for the ProductStock for example a geographical place where the Product Stock is located. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/place](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/place)
  - `id[string]`: Unique identifier of the place
  - `href[string]`: Unique reference of the place
  - `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
  - `role[string]`
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `productStockLevel[object]`: An amount in a given unit. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/productStockLevel](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/productStockLevel)
  - `amount[float]`: Numeric value in a given unit
  - `units[string]`: Unit
- `productStockRelationship[array]`: relationship to other product stock. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/productStockRelationship](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/productStockRelationship)
- `productStockStatusType[string]`: The status of the ProductStock, such as available, unavailable, reserved, unknown. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/productStockStatusType](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/productStockStatusType)
- `productStockUsageType[string]`: The usage type of the ProductStock, such as inTransit, damaged, onDisplay, etc. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/productStockUsageType](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/productStockUsageType)
- `relatedParty[array]`: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/relatedParty](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/relatedParty)
- `reorderQuantity[object]`: An amount in a given unit. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/reorderQuantity](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/reorderQuantity)
  - `amount[float]`: Numeric value in a given unit
  - `units[string]`: Unit
- `resource[array]`: The Resource managed through this ProductStock is used. In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/resource](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/resource)
- `stockLevelAlert[object]`: An amount in a given unit. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/stockLevelAlert](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/stockLevelAlert)
  - `amount[float]`: Numeric value in a given unit
  - `units[string]`: Unit
- `stockedProduct[uri]`: Product stocked in this product stock - could be via a productSpecification, a ProductSpecification + valued characteristic, etc. In TMF this is a ProductRefOrValue object; here the NGSI-LD id of the referenced Product entity (urn:ngsi-ld:Product:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/stockedProduct](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/stockedProduct)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/@baseType](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/@schemaLocation](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ProductStock' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/@type](https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `productStockLevel`
- `stockedProduct`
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
ProductStock:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ProductStock:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ProductStock
      description: NGSI-LD Entity type. It must be equal to 'ProductStock'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductStock:<tmfId>. Unique identifier of the ProductStock
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/id
    href:
      type: string
      description: Reference of the ProductStock
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/href
    creationDate:
      type: string
      format: date-time
      description: Date when the ProductStock was created (whatever its status).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/creationDate
    description:
      type: string
      description: Free-text description of the ProductStock
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/description
    lastInventoryDate:
      type: string
      format: date-time
      description: Last inventory count date for this ProductStock.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/lastInventoryDate
    lastUpdate:
      type: string
      format: date-time
      description: Last date when the ProductStock record was updated.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/lastUpdate
    name:
      type: string
      description: Name of the ProductStock
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/name
    replenishmentDate:
      type: string
      format: date-time
      description: Planned date for future replenishment for this ProductStock.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/replenishmentDate
    stockLevelCategory:
      type: string
      description: Category of the ProductStock
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/stockLevelCategory
    channel:
      type: array
      items:
        type: object
        description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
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
            description: Name of the channel.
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
      description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/channel
    marketSegment:
      type: array
      items:
        type: object
        description: provides references to the corresponding market segment as target of product offerings. A market segment is grouping of Parties, GeographicAreas, SalesChannels, and so forth.
        properties:
          id:
            type: string
            description: Unique identifier of the market segment
          href:
            type: string
            description: Reference of the market segment
          name:
            type: string
            description: Name of the market segment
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
            description: (Class) type of the referred market segment
        required:
        - id
      description: provides references to the corresponding market segment as target of a product stock. A market segment is grouping of Parties, GeographicAreas, SalesChannels, and so forth.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/marketSegment
    maxStockLevel:
      type: object
      description: An amount in a given unit
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/maxStockLevel
      properties:
        amount:
          default: 1
          type: number
          format: float
          description: Numeric value in a given unit
        units:
          type: string
          description: Unit
    minStockLevel:
      type: object
      description: An amount in a given unit
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/minStockLevel
      properties:
        amount:
          default: 1
          type: number
          format: float
          description: Numeric value in a given unit
        units:
          type: string
          description: Unit
    place:
      type: object
      description: Used to define a place useful for the ProductStock for example a geographical place where the Product Stock is located
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/place
      required:
      - role
      properties:
        id:
          type: string
          description: Unique identifier of the place
        href:
          type: string
          description: Unique reference of the place
        name:
          type: string
          description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
        role:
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
    productStockLevel:
      type: object
      description: An amount in a given unit
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/productStockLevel
      properties:
        amount:
          default: 1
          type: number
          format: float
          description: Numeric value in a given unit
        units:
          type: string
          description: Unit
    productStockRelationship:
      type: array
      items:
        type: object
        description: Linked product stock with a type relationship.
        required:
        - relationshipType
        properties:
          relationshipType:
            type: string
            description: The type of relationship between product stock
          stockLevel:
            type: object
            description: A product stock in relationship with this product stock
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
                description: Name of the ProductStockRef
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
      description: relationship to other product stock
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/productStockRelationship
    productStockStatusType:
      type: string
      enum:
      - reserved
      - available
      - unavailable
      - unknown
      description: The status of the ProductStock, such as available, unavailable, reserved, unknown
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/productStockStatusType
    productStockUsageType:
      type: string
      enum:
      - inTransit
      - onDisplay
      - damaged
      - returned
      - replenishmentInProgress
      - inShop
      description: The usage type of the ProductStock, such as inTransit, damaged, onDisplay, etc..
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/productStockUsageType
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
      description: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/relatedParty
    reorderQuantity:
      type: object
      description: An amount in a given unit
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/reorderQuantity
      properties:
        amount:
          default: 1
          type: number
          format: float
          description: Numeric value in a given unit
        units:
          type: string
          description: Unit
    resource:
      type: array
      items:
        type: string
        format: uri
      description: The Resource managed through this ProductStock is used. In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/resource
    stockLevelAlert:
      type: object
      description: An amount in a given unit
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/stockLevelAlert
      properties:
        amount:
          default: 1
          type: number
          format: float
          description: Numeric value in a given unit
        units:
          type: string
          description: Unit
    stockedProduct:
      type: string
      format: uri
      description: Product stocked in this product stock - could be via a productSpecification, a ProductSpecification + valued characteristic, etc. In TMF this is a ProductRefOrValue object; here the NGSI-LD id of the referenced Product entity (urn:ngsi-ld:Product:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/stockedProduct
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ProductStock'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF687_StockManagement/blob/v4.0.0/TMF687-Stock-v4.0.0.swagger.json#/definitions/ProductStock/properties/@type
  type: object
  description: ProductStock is a base class for defining a product (or configured product with values characteristic) stock level. (TM Forum TMF687 Stock Management 4.0.0, Swagger definition ProductStock; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - productStockLevel
  - stockedProduct
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductStock/schema.json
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

#### ProductStock NGSI-v2 key-values Example

Here is an example of a ProductStock in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductStock:83b7d24f-0000-4000-8000-e62ddff067b0",
  "type": "ProductStock",
  "tmfId": "83b7d24f-0000-4000-8000-e62ddff067b0",
  "tmfType": "ProductStock",
  "creationDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative ProductStock (synthetic example generated from the TMF687 schema).",
  "lastInventoryDate": "2026-01-15T10:00:00Z",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "name": "Example ProductStock",
  "replenishmentDate": "2026-01-15T10:00:00Z",
  "stockLevelCategory": "example stockLevelCategory",
  "productStockLevel": {
    "amount": 1.0
  },
  "productStockStatusType": "reserved",
  "productStockUsageType": "inTransit",
  "resource": [
    "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  ],
  "stockedProduct": "urn:ngsi-ld:Product:g265-tf85",
  "source": "Synthetic example generated from the TMF687 Stock Management 4.0.0 Swagger schema (the specification has no example payload for ProductStock); values are placeholders, not real data."
}
```

</details>

#### ProductStock NGSI-v2 normalized Example

Here is an example of a ProductStock in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductStock:83b7d24f-0000-4000-8000-e62ddff067b0",
  "type": "ProductStock",
  "tmfId": {
    "type": "Text",
    "value": "83b7d24f-0000-4000-8000-e62ddff067b0"
  },
  "tmfType": {
    "type": "Text",
    "value": "ProductStock"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative ProductStock (synthetic example generated from the TMF687 schema)."
  },
  "lastInventoryDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "name": {
    "type": "Text",
    "value": "Example ProductStock"
  },
  "replenishmentDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "stockLevelCategory": {
    "type": "Text",
    "value": "example stockLevelCategory"
  },
  "productStockLevel": {
    "type": "StructuredValue",
    "value": {
      "amount": 1.0
    }
  },
  "productStockStatusType": {
    "type": "Text",
    "value": "reserved"
  },
  "productStockUsageType": {
    "type": "Text",
    "value": "inTransit"
  },
  "resource": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
    ]
  },
  "stockedProduct": {
    "type": "URL",
    "value": "urn:ngsi-ld:Product:g265-tf85"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF687 Stock Management 4.0.0 Swagger schema (the specification has no example payload for ProductStock); values are placeholders, not real data."
  }
}
```

</details>

#### ProductStock NGSI-LD key-values Example

Here is an example of a ProductStock in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductStock:83b7d24f-0000-4000-8000-e62ddff067b0",
  "type": "ProductStock",
  "tmfId": "83b7d24f-0000-4000-8000-e62ddff067b0",
  "tmfType": "ProductStock",
  "creationDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative ProductStock (synthetic example generated from the TMF687 schema).",
  "lastInventoryDate": "2026-01-15T10:00:00Z",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "name": "Example ProductStock",
  "replenishmentDate": "2026-01-15T10:00:00Z",
  "stockLevelCategory": "example stockLevelCategory",
  "productStockLevel": {
    "amount": 1.0
  },
  "productStockStatusType": "reserved",
  "productStockUsageType": "inTransit",
  "resource": [
    "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  ],
  "stockedProduct": "urn:ngsi-ld:Product:g265-tf85",
  "source": "Synthetic example generated from the TMF687 Stock Management 4.0.0 Swagger schema (the specification has no example payload for ProductStock); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductStock/context.jsonld"
  ]
}
```

</details>

#### ProductStock NGSI-LD normalized Example

Here is an example of a ProductStock in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductStock:83b7d24f-0000-4000-8000-e62ddff067b0",
  "type": "ProductStock",
  "tmfId": {
    "type": "Property",
    "value": "83b7d24f-0000-4000-8000-e62ddff067b0"
  },
  "tmfType": {
    "type": "Property",
    "value": "ProductStock"
  },
  "creationDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative ProductStock (synthetic example generated from the TMF687 schema)."
  },
  "lastInventoryDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "name": {
    "type": "Property",
    "value": "Example ProductStock"
  },
  "replenishmentDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "stockLevelCategory": {
    "type": "Property",
    "value": "example stockLevelCategory"
  },
  "productStockLevel": {
    "type": "Property",
    "value": {
      "amount": 1.0
    }
  },
  "productStockStatusType": {
    "type": "Property",
    "value": "reserved"
  },
  "productStockUsageType": {
    "type": "Property",
    "value": "inTransit"
  },
  "resource": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
    ]
  },
  "stockedProduct": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Product:g265-tf85"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF687 Stock Management 4.0.0 Swagger schema (the specification has no example payload for ProductStock); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductStock/context.jsonld"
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

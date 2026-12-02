<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: QueryProductRecommendation
==================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Recommendation API is used to recommend offering quickly based on the history and real-time context of customer. It is a real-time and personalized recommendation API. It is usually provided by e-commerce or BSS, CRM system in omni-channel. (TM Forum TMF680 Recommendation 4.0.0, Swagger definition QueryProductRecommendation; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:QueryProductRecommendation:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'QueryProductRecommendation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:QueryProductRecommendation:&lt;tmfId&gt;. Unique identifier of the queryProductRecommendation. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/id](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/id)
- `href[string]`: Hypertext Reference of the queryProductRecommendation. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/href](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/href)
- `description[string]`: . Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/description.](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/description.)
- `instantSyncRecommendation[boolean]`: An indicator which when the value is true means that requester expects to get recommendation result in the response. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/instantSyncRecommendation](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/instantSyncRecommendation)
- `name[string]`: Name of the queryProductRecommendation. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/name](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/name)
- `recommendationType[string]`: The type of the queryProductRecommendation. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/recommendationType](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/recommendationType)
- `category[array]`: The category for grouping recommendations. In TMF this is an array of CategoryRef objects; here the NGSI-LD ids of the referenced Category entities (urn:ngsi-ld:Category:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/category](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/category)
- `channel[array]`: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/channel](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/channel)
- `place[object]`: The place which the queryProductRecommendation is related to. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/place](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/place)
  - `id[string]`: Unique identifier of the place
  - `href[string]`: Unique reference of the place
  - `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
  - `role[string]`
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `productOrder[array]`: ProductOrder (ProductOrder) .The product order which the recommendation is related with. In TMF this is an array of ProductOrderRef objects; here the NGSI-LD ids of the referenced ProductOrder entities (urn:ngsi-ld:ProductOrder:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/productOrder](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/productOrder)
- `productOrderItem[array]`: Describes a specific item contained in a parent element. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/productOrderItem](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/productOrderItem)
- `recommendationItem[array]`: A list of recommendation items. Every item is a product offering and its rank. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/recommendationItem](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/recommendationItem)
- `relatedParty[object]`: Related Entity reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/relatedParty](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/relatedParty)
  - `id[string]`: Unique identifier of a related entity.
  - `href[string]`: Reference of the related entity.
  - `name[string]`: Name of the related entity.
  - `role[string]`: Role played by the related party
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `shoppingCart[array]`: ShoppingCart (ShoppingCartRef) . The shopping cart which the recommendation is related with. In TMF this is an array of ShoppingCartRef objects; here the NGSI-LD ids of the referenced ShoppingCart entities (urn:ngsi-ld:ShoppingCart:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/shoppingCart](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/shoppingCart)
- `shoppingCartItem[array]`: Describes a specific item contained in a parent element. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/shoppingCartItem](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/shoppingCartItem)
- `state[string]`: State of the queryProductRecommendation defined in the state engine. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/state](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/state)
- `validFor[object]`: The period in which the queryProductRecommendation is valid. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/validFor](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/@baseType](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/@schemaLocation](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'QueryProductRecommendation' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/@type](https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/@type)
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
QueryProductRecommendation:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:QueryProductRecommendation:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - QueryProductRecommendation
      description: NGSI-LD Entity type. It must be equal to 'QueryProductRecommendation'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:QueryProductRecommendation:<tmfId>. Unique identifier of the queryProductRecommendation
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/id
    href:
      type: string
      description: Hypertext Reference of the queryProductRecommendation
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/href
    description:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/description.
    instantSyncRecommendation:
      type: boolean
      description: An indicator which when the value is true means that requester expects to get recommendation result in the response
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/instantSyncRecommendation
    name:
      type: string
      description: Name of the queryProductRecommendation
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/name
    recommendationType:
      type: string
      description: The type of the queryProductRecommendation
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/recommendationType
    category:
      type: array
      items:
        type: string
        format: uri
      description: The category for grouping recommendations. In TMF this is an array of CategoryRef objects; here the NGSI-LD ids of the referenced Category entities (urn:ngsi-ld:Category:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/category
    channel:
      type: array
      items:
        type: object
        description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
        properties:
          id:
            type: string
            description: Unique identifier of a related entity.
          href:
            type: string
            description: Reference of the related entity.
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
            description: When sub-classing, this defines the sub-class entity name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
        required:
        - id
      description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/channel
    place:
      type: object
      description: The place which the queryProductRecommendation is related to
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/place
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
          description: When sub-classing, this defines the sub-class entity name
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
    productOrder:
      type: array
      items:
        type: string
        format: uri
      description: ProductOrder (ProductOrder) .The product order which the recommendation is related with. In TMF this is an array of ProductOrderRef objects; here the NGSI-LD ids of the referenced ProductOrder entities (urn:ngsi-ld:ProductOrder:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/productOrder
    productOrderItem:
      type: array
      items:
        type: object
        description: Describes a specific item contained in a parent element
        properties:
          entityHref:
            type: string
            description: Hypertext Reference of the parent element.
          entityId:
            type: string
            description: Unique identifier of the parent element.
          itemId:
            type: string
            description: Unique identifier of the considered item.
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
            description: When sub-classing, this defines the sub-class entity name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: Describes a specific item contained in a parent element
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/productOrderItem
    recommendationItem:
      type: array
      items:
        type: object
        description: A list of recommendation items. Every item is a product offering and its rank.
        required:
        - product
        properties:
          id:
            type: string
            description: Unique identifier of the product
          priority:
            type: integer
            description: The rank of the list of recommended offering.
          product:
            type: object
            description: A recommended product.
            properties:
              id:
                type: string
                description: Unique identifier of the product
              href:
                type: string
                description: Reference of the product
              description:
                type: string
                description: Is the description of the product. It could be copied from the description of the Product Offering.
              isBundle:
                type: boolean
                description: If true, the product is a ProductBundle which is an instantiation of a BundledProductOffering. If false, the product is a ProductComponent which is an instantiation of a SimpleProductOffering.
              isCustomerVisible:
                type: boolean
                description: If true, the product is visible by the customer.
              name:
                type: string
                description: Name of the product. It could be the same as the name of the product offering
              orderDate:
                type: string
                format: date-time
                description: Is the date when the product was ordered
              productSerialNumber:
                type: string
                description: Is the serial number for the product. This is typically applicable to tangible products e.g. Broadband Router.
              startDate:
                type: string
                format: date-time
                description: Is the date from which the product starts
              terminationDate:
                type: string
                format: date-time
                description: Is the date when the product was terminated
              agreement:
                type: array
                items:
                  type: object
                  description: Agreement reference. An agreement represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications.
                  properties:
                    id:
                      type: string
                      description: Unique identifier of a related entity.
                    href:
                      type: string
                      description: Reference of the related entity.
                    agreementItemId:
                      type: string
                      description: Identifier of the agreement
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
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
                  required:
                  - id
              billingAccount:
                type: object
                description: BillingAccount reference. A BillingAccount is a detailed description of a bill structure.
                properties:
                  id:
                    type: string
                    description: Unique identifier of the billing account
                  href:
                    type: string
                    description: Reference of the billing account
                  name:
                    type: string
                    description: Name of the billing account
                  '@baseType':
                    type: string
                    description: When sub-classing, this defines the super-class
                  '@schemaLocation':
                    type: string
                    format: uri
                    description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  '@type':
                    type: string
                    description: When sub-classing, this defines the sub-class entity name
                  '@referredType':
                    type: string
                    description: The actual type of the target instance when needed for disambiguation.
                required:
                - id
              place:
                type: array
                items:
                  type: object
                  description: Related Entity reference. A related place defines a place described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the place entity and not the RelatedPlaceRefOrValue class itself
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
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
              product:
                type: array
                items:
                  $ref: '#/$defs/ProductRefOrValue'
              productCharacteristic:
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
                      items: {}
                    value:
                      $ref: '#/$defs/Any'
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
                      description: When sub-classing, this defines the sub-class entity name
              productOffering:
                type: object
                description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information.
                properties:
                  id:
                    type: string
                    description: Unique identifier of a related entity.
                  href:
                    type: string
                    description: Reference of the related entity.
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
                    description: When sub-classing, this defines the sub-class entity name
                  '@referredType':
                    type: string
                    description: The actual type of the target instance when needed for disambiguation.
                required:
                - id
              productOrderItem:
                type: array
                items:
                  type: object
                  description: RelatedProductOrderItem (ProductOrder item) .The product order item which triggered product creation/change/termination.
                  required:
                  - orderItemId
                  - productOrderId
                  properties:
                    orderItemAction:
                      type: string
                      description: Action of the order item for this product
                    orderItemId:
                      type: string
                      description: Identifier of the order item where the product was managed
                    productOrderHref:
                      type: string
                      description: Reference of the related entity.
                    productOrderId:
                      type: string
                      description: Unique identifier of a related entity.
                    role:
                      type: string
                      description: role of the product order item for this product
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
              productPrice:
                type: array
                items:
                  type: object
                  description: An amount, usually of money, that represents the actual price paid by a Customer for a purchase, a rent or a lease of a Product. The price is valid for a defined period of time.
                  required:
                  - price
                  - priceType
                  properties:
                    description:
                      type: string
                      description: A narrative that explains in detail the semantics of this product price.
                    name:
                      type: string
                      description: A short descriptive name such as Subscription price.
                    priceType:
                      type: string
                      description: A category that describes the price, such as recurring, discount, allowance, penalty, and so forth.
                    recurringChargePeriod:
                      type: string
                      description: Could be month, week...
                    unitOfMeasure:
                      type: string
                      description: Could be minutes, GB...
                    billingAccount:
                      $ref: '#/$defs/BillingAccountRef'
                    price:
                      $ref: '#/$defs/Price'
                    productOfferingPrice:
                      $ref: '#/$defs/ProductOfferingPriceRef'
                    productPriceAlteration:
                      type: array
                      items: {}
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
              productRelationship:
                type: array
                items:
                  type: object
                  description: Linked products to the one instantiate, such as [bundled] if the product is a bundle and you want to describe the bundled products inside this bundle; [reliesOn] if the product needs another already owned product to rely on (e.g. an option on an already owned mobile access product) [targets] or [isTargeted] (depending on the way of expressing the link) for any other kind of links that may be useful
                  required:
                  - product
                  - relationshipType
                  properties:
                    relationshipType:
                      type: string
                      description: Type of the product relationship, such as [bundled] if the product is a bundle and you want to describe the bundled products inside this bundle; [reliesOn] if the product needs another already owned product to rely on (e.g. an option on an already owned mobile access product) [targets] or [isTargeted] (depending on the way of expressing the link) for any other kind of links that may be useful
                    product:
                      $ref: '#/$defs/ProductRefOrValue'
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
              productSpecification:
                type: object
                description: 'Product specification reference: A ProductSpecification is a detailed description of a tangible or intangible object made available externally in the form of a ProductOffering to customers or other parties playing a party role.'
                properties:
                  id:
                    type: string
                    description: Unique identifier of a related entity.
                  href:
                    type: string
                    description: Reference of the related entity.
                  name:
                    type: string
                    description: Name of the related entity.
                  version:
                    type: string
                    description: Version of the product specification
                  targetProductSchema:
                    $ref: '#/$defs/TargetProductSchema'
                    description: A target product schema reference. The reference object to the schema and type of target product which is described by product specification.
                  '@baseType':
                    type: string
                    description: When sub-classing, this defines the super-class
                  '@schemaLocation':
                    type: string
                    format: uri
                    description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  '@type':
                    type: string
                    description: When sub-classing, this defines the sub-class entity name
                  '@referredType':
                    type: string
                    description: The actual type of the target instance when needed for disambiguation.
                required:
                - id
              productTerm:
                type: array
                items:
                  type: object
                  description: Description of a productTerm linked to this product. This represent a commitment with a duration
                  properties:
                    description:
                      type: string
                      description: Description of the productTerm
                    name:
                      type: string
                      description: Name of the productTerm
                    duration:
                      $ref: '#/$defs/Quantity'
                      description: Duration of the productTerm
                    validFor:
                      $ref: '#/$defs/TimePeriod'
                      description: productTerm validity period
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
              realizingResource:
                type: array
                items:
                  type: object
                  properties:
                    id:
                      type: string
                    href:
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
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
                  required:
                  - id
              realizingService:
                type: array
                items:
                  type: object
                  description: Service reference, for when Service is used by other entities
                  properties:
                    id:
                      type: string
                      description: Unique identifier of a related entity.
                    href:
                      type: string
                      description: Reference of the related entity.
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
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
                  required:
                  - id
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
                      description: Unique identifier of a related entity.
                    href:
                      type: string
                      description: Reference of the related entity.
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
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
              status:
                type: string
                description: Is the lifecycle status of the product.
                enum:
                - created
                - pendingActive
                - cancelled
                - active
                - pendingTerminate
                - terminated
                - suspended
                - aborted
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                format: uri
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class entity name
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
          productOffering:
            type: object
            description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information.
            properties:
              id:
                type: string
                description: Unique identifier of a related entity.
              href:
                type: string
                description: Reference of the related entity.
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
                description: When sub-classing, this defines the sub-class entity name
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
            description: When sub-classing, this defines the sub-class entity name
      description: A list of recommendation items. Every item is a product offering and its rank.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/recommendationItem
    relatedParty:
      type: object
      description: Related Entity reference. A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/relatedParty
      required:
      - '@referredType'
      - id
      properties:
        id:
          type: string
          description: Unique identifier of a related entity.
        href:
          type: string
          description: Reference of the related entity.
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
          description: When sub-classing, this defines the sub-class entity name
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
    shoppingCart:
      type: array
      items:
        type: string
        format: uri
      description: ShoppingCart (ShoppingCartRef) . The shopping cart which the recommendation is related with. In TMF this is an array of ShoppingCartRef objects; here the NGSI-LD ids of the referenced ShoppingCart entities (urn:ngsi-ld:ShoppingCart:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/shoppingCart
    shoppingCartItem:
      type: array
      items:
        type: object
        description: Describes a specific item contained in a parent element
        properties:
          entityHref:
            type: string
            description: Hypertext Reference of the parent element.
          entityId:
            type: string
            description: Unique identifier of the parent element.
          itemId:
            type: string
            description: Unique identifier of the considered item.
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
            description: When sub-classing, this defines the sub-class entity name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: Describes a specific item contained in a parent element
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/shoppingCartItem
    state:
      type: string
      enum:
      - accepted
      - terminatedWithError
      - inProgress
      - done
      description: State of the queryProductRecommendation defined in the state engine
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/state
    validFor:
      type: object
      description: The period in which the queryProductRecommendation is valid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/validFor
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
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''QueryProductRecommendation'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF680_Recommendation/blob/v4.0.0/TMF680-Recommendation-v4.0.0.swagger.json#/definitions/QueryProductRecommendation/properties/@type
  type: object
  description: Recommendation API is used to recommend offering quickly based on the history and real-time context of customer. It is a real-time and personalized recommendation API. It is usually provided by e-commerce or BSS, CRM system in omni-channel. (TM Forum TMF680 Recommendation 4.0.0, Swagger definition QueryProductRecommendation; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/QueryProductRecommendation/schema.json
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

#### QueryProductRecommendation NGSI-v2 key-values Example

Here is an example of a QueryProductRecommendation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QueryProductRecommendation:d21237a7-0000-4000-8000-71e37b25d809",
  "type": "QueryProductRecommendation",
  "tmfId": "d21237a7-0000-4000-8000-71e37b25d809",
  "tmfType": "QueryProductRecommendation",
  "description": "Illustrative QueryProductRecommendation (synthetic example generated from the TMF680 schema).",
  "instantSyncRecommendation": true,
  "name": "Example QueryProductRecommendation",
  "recommendationType": "example recommendationType",
  "category": [
    "urn:ngsi-ld:Category:1708"
  ],
  "productOrder": [
    "urn:ngsi-ld:ProductOrder:30001"
  ],
  "shoppingCart": [
    "urn:ngsi-ld:ShoppingCart:1203"
  ],
  "state": "accepted",
  "validFor": {
    "endDateTime": "2026-01-15T10:00:00Z",
    "startDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF680 Recommendation 4.0.0 Swagger schema (the specification has no example payload for QueryProductRecommendation); values are placeholders, not real data."
}
```

</details>

#### QueryProductRecommendation NGSI-v2 normalized Example

Here is an example of a QueryProductRecommendation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QueryProductRecommendation:d21237a7-0000-4000-8000-71e37b25d809",
  "type": "QueryProductRecommendation",
  "tmfId": {
    "type": "Text",
    "value": "d21237a7-0000-4000-8000-71e37b25d809"
  },
  "tmfType": {
    "type": "Text",
    "value": "QueryProductRecommendation"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative QueryProductRecommendation (synthetic example generated from the TMF680 schema)."
  },
  "instantSyncRecommendation": {
    "type": "Boolean",
    "value": true
  },
  "name": {
    "type": "Text",
    "value": "Example QueryProductRecommendation"
  },
  "recommendationType": {
    "type": "Text",
    "value": "example recommendationType"
  },
  "category": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Category:1708"
    ]
  },
  "productOrder": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ProductOrder:30001"
    ]
  },
  "shoppingCart": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ShoppingCart:1203"
    ]
  },
  "state": {
    "type": "Text",
    "value": "accepted"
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
    "value": "Synthetic example generated from the TMF680 Recommendation 4.0.0 Swagger schema (the specification has no example payload for QueryProductRecommendation); values are placeholders, not real data."
  }
}
```

</details>

#### QueryProductRecommendation NGSI-LD key-values Example

Here is an example of a QueryProductRecommendation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QueryProductRecommendation:d21237a7-0000-4000-8000-71e37b25d809",
  "type": "QueryProductRecommendation",
  "tmfId": "d21237a7-0000-4000-8000-71e37b25d809",
  "tmfType": "QueryProductRecommendation",
  "description": "Illustrative QueryProductRecommendation (synthetic example generated from the TMF680 schema).",
  "instantSyncRecommendation": true,
  "name": "Example QueryProductRecommendation",
  "recommendationType": "example recommendationType",
  "category": [
    "urn:ngsi-ld:Category:1708"
  ],
  "productOrder": [
    "urn:ngsi-ld:ProductOrder:30001"
  ],
  "shoppingCart": [
    "urn:ngsi-ld:ShoppingCart:1203"
  ],
  "state": "accepted",
  "validFor": {
    "endDateTime": "2026-01-15T10:00:00Z",
    "startDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF680 Recommendation 4.0.0 Swagger schema (the specification has no example payload for QueryProductRecommendation); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/QueryProductRecommendation/context.jsonld"
  ]
}
```

</details>

#### QueryProductRecommendation NGSI-LD normalized Example

Here is an example of a QueryProductRecommendation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QueryProductRecommendation:d21237a7-0000-4000-8000-71e37b25d809",
  "type": "QueryProductRecommendation",
  "tmfId": {
    "type": "Property",
    "value": "d21237a7-0000-4000-8000-71e37b25d809"
  },
  "tmfType": {
    "type": "Property",
    "value": "QueryProductRecommendation"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative QueryProductRecommendation (synthetic example generated from the TMF680 schema)."
  },
  "instantSyncRecommendation": {
    "type": "Property",
    "value": true
  },
  "name": {
    "type": "Property",
    "value": "Example QueryProductRecommendation"
  },
  "recommendationType": {
    "type": "Property",
    "value": "example recommendationType"
  },
  "category": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Category:1708"
    ]
  },
  "productOrder": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ProductOrder:30001"
    ]
  },
  "shoppingCart": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ShoppingCart:1203"
    ]
  },
  "state": {
    "type": "Property",
    "value": "accepted"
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
    "value": "Synthetic example generated from the TMF680 Recommendation 4.0.0 Swagger schema (the specification has no example payload for QueryProductRecommendation); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/QueryProductRecommendation/context.jsonld"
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

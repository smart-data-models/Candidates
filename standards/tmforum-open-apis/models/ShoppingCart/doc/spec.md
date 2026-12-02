<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ShoppingCart
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Shopping Cart resource is used for the temporarily selection and reservation of product offerings in e-commerce, call center and retail purchase. Shopping cart supports purchase of both physical and digital goods and service (e.g. handset, telecom network service). Shopping Cart contain list of cart items, a reference to customer (partyRole) or contact medium in case customer not exist, and the total items price including promotions (TM Forum TMF663 Shopping Cart 5.0.0, OpenAPI component ShoppingCart; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ShoppingCart:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ShoppingCart'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ShoppingCart' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ShoppingCart:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/validFor](https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `contactMedium[array]`: Indicates the contact medium that could be used to contact the party. Model: [https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/contactMedium](https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/contactMedium)
- `cartTotalPrice[array]`: Total amount of the shopping cart, usually of money, that represents the actual price paid by the Customer for cart (considering only Active cart items). Model: [https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/cartTotalPrice](https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/cartTotalPrice)
- `cartItem[array]`: An identified part of the shopping cart. A shopping cart is decomposed into one or more shopping cart item. Cart item represents a product offering or bundled product offering that user wish to purchase, as well as the pricing of the product offering, reference to product in case of configured characteristic or installation address. Cart items can be related to other cart item to related bundled offerings or reference cart Items to a shipping options. Model: [https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/cartItem](https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/cartItem)
- `relatedParty[array]`: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/relatedParty](https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/relatedParty)
- `creationDate[date-time]`: The date on which the shopping cart was created. Model: [https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/creationDate](https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/creationDate)
- `lastUpdate[date-time]`: The date and time that the shopping cart was last updated. Model: [https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/lastUpdate](https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/lastUpdate)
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
ShoppingCart:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ShoppingCart:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ShoppingCart
      description: NGSI-LD Entity type. It must be equal to 'ShoppingCart'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ShoppingCart'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ShoppingCart:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/validFor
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
    contactMedium:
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
            description: Identifier for this contact medium.
          preferred:
            type: boolean
            description: If true, indicates that is the preferred contact medium
          contactType:
            type: string
            description: Type of the contact medium to qualifiy it like pro email / personal email. This is not used to define the contact medium used.
          validFor:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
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
      description: Indicates the contact medium that could be used to contact the party.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/contactMedium
    cartTotalPrice:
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
        - description:
            type: string
            description: A narrative that explains in detail the semantics of this cart or cart item price.
          name:
            type: string
            description: A short descriptive name such as Subscription price.
          priceType:
            type: string
            description: A category that describes the price, such as recurring, discount, allowance, penalty, and so forth
          productOfferingPrice:
            allOf:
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
            - type: object
              description: ProductPriceOffering reference. An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased
              properties:
                version:
                  type: string
                  description: Version of the product offering price
          recurringChargePeriod:
            type: string
            description: Could be month, week...
          unitOfMeasure:
            type: string
            description: Could be minutes, GB...
          price:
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
              description: Provides all amounts (tax included, duty free, tax rate), used currency and percentage to apply for Price and Price Alteration.
              properties:
                dutyFreeAmount:
                  type: object
                  description: A base / value business entity used to represent money
                  properties:
                    unit: {}
                    value: {}
                percentage:
                  type: number
                  format: float
                  description: Percentage to apply for ProdOfferPriceAlteration
                taxIncludedAmount:
                  type: object
                  description: A base / value business entity used to represent money
                  properties:
                    unit: {}
                    value: {}
                taxRate:
                  type: number
                  format: float
                  description: Tax rate
          priceAlteration:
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
              - applicationDuration:
                  type: integer
                  description: Duration during which the alteration applies on the order item price (for instance 2 months free of charge for the recurring charge)
                description:
                  type: string
                  description: A narrative that explains in detail the semantics of this order item price alteration
                name:
                  type: string
                  description: Name of the order item price alteration
                productOfferingPrice:
                  allOf:
                  - {}
                  - {}
                priceType:
                  type: string
                  description: A category that describes the price such as recurring, one time and usage.
                priority:
                  type: integer
                  description: Priority level for applying this alteration among all the defined alterations on the order item price
                recurringChargePeriod:
                  type: string
                  description: Could be month, week...
                unitOfMeasure:
                  type: string
                  description: Could be minutes, GB...
                price:
                  allOf:
                  - {}
                  - {}
      description: Total amount of the shopping cart, usually of money, that represents the actual price paid by the Customer for cart (considering only Active cart items)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/cartTotalPrice
    cartItem:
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
        - action:
            enum:
            - add
            - modify
            - delete
            - noChange
            type: string
            description: action to be performed on the product
          id:
            type: string
            description: Identifier of the cart item (generally it is a sequence number 01, 02, 03, ...) in the shopping cart
          quantity:
            type: integer
            description: Quantity of cart items
          status:
            enum:
            - active
            - saveForLater
            type: string
            description: Possible values for the status of the cart item, saveForLater items are not calculated in the cart prices
          itemTerm:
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
              - description:
                  type: string
                  description: Description of the product term
                duration:
                  type: object
                  description: A time interval in a given unit of time
                  properties: {}
                name:
                  type: string
                  description: Name of product term
          cartItem:
            type: array
            items:
              $ref: '#/$defs/CartItem'
          note:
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
                  description: Identifier of the note within its containing entity
                  examples:
                  - afa9-3d90aaa8da0f
                author:
                  type: string
                  description: Author of the note
                  examples:
                  - Mr. N. Bene
                date:
                  type: string
                  format: date-time
                  description: Date of the note
                  examples:
                  - '2020-11-20T08:00:00Z'
                text:
                  type: string
                  description: Text of the note
                  examples:
                  - This is important
          itemTotalPrice:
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
              - description:
                  type: string
                  description: A narrative that explains in detail the semantics of this cart or cart item price.
                name:
                  type: string
                  description: A short descriptive name such as Subscription price.
                priceType:
                  type: string
                  description: A category that describes the price, such as recurring, discount, allowance, penalty, and so forth
                productOfferingPrice:
                  allOf:
                  - {}
                  - {}
                recurringChargePeriod:
                  type: string
                  description: Could be month, week...
                unitOfMeasure:
                  type: string
                  description: Could be minutes, GB...
                price:
                  allOf:
                  - {}
                  - {}
                priceAlteration:
                  type: array
                  items: {}
          product:
            type: object
            description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Product entity and not the ProductRefOrValue class itself
            anyOf:
            - allOf:
              - $ref: '#/$defs/Entity'
              - agreementItem:
                  type: array
                  items: {}
                billingAccount:
                  $ref: '#/$defs/BillingAccountRef'
                creationDate:
                  type: string
                  format: date-time
                  description: Date and time when the product was created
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
                productCharacteristic:
                  type: array
                  items: {}
                productOffering:
                  $ref: '#/$defs/ProductOfferingRef'
                productOrderItem:
                  type: array
                  items: {}
                product:
                  type: array
                  items: {}
                productPrice:
                  type: array
                  items: {}
                productRelationship:
                  type: array
                  items: {}
                productSerialNumber:
                  type: string
                  description: Is the serial number for the product. This is typically applicable to tangible products e.g. Broadband Router.
                productSpecification:
                  $ref: '#/$defs/ProductSpecificationRef'
                productTerm:
                  type: array
                  items: {}
                realizingResource:
                  type: array
                  items: {}
                realizingService:
                  type: array
                  items: {}
                relatedParty:
                  type: array
                  items: {}
                place:
                  type: array
                  items: {}
                startDate:
                  type: string
                  format: date-time
                  description: Is the date from which the product starts
                status:
                  $ref: '#/$defs/ProductStatusType'
                terminationDate:
                  type: string
                  format: date-time
                  description: Is the date when the product was terminated
                intent:
                  $ref: '#/$defs/IntentRefOrValue'
            - type: object
              description: A Product reference
              allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/EntityRef'
          itemPrice:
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
              - description:
                  type: string
                  description: A narrative that explains in detail the semantics of this cart or cart item price.
                name:
                  type: string
                  description: A short descriptive name such as Subscription price.
                priceType:
                  type: string
                  description: A category that describes the price, such as recurring, discount, allowance, penalty, and so forth
                productOfferingPrice:
                  allOf:
                  - {}
                  - {}
                recurringChargePeriod:
                  type: string
                  description: Could be month, week...
                unitOfMeasure:
                  type: string
                  description: Could be minutes, GB...
                price:
                  allOf:
                  - {}
                  - {}
                priceAlteration:
                  type: array
                  items: {}
          productOffering:
            allOf:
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
            - type: object
              description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information.
              properties:
                version:
                  type: string
                  description: Version of the product offering
          cartItemRelationship:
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
                  description: Unique identifier of the referred cart item
                relationshipType:
                  type: string
                  description: Type of the cart item relationship
      description: An identified part of the shopping cart. A shopping cart is decomposed into one or more shopping cart item. Cart item represents a product offering or bundled product offering that user wish to purchase, as well as the pricing of the product offering, reference to product in case of configured characteristic or installation address. Cart items can be related to other cart item to related bundled offerings or reference cart Items to a shipping options
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/cartItem
    relatedParty:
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
        - role:
            description: Role played by the related party or party role in the context of the specific entity it is linked to. Such as 'initiator', 'customer', 'salesAgent', 'user'
            type: string
          partyOrPartyRole:
            type: object
            description: ''
            anyOf:
            - type: object
              description: A Party reference
              allOf:
              - $ref: '#/$defs/EntityRef'
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - partyId:
                  type: string
                  description: The identifier of the engaged party that is linked to the PartyRole object.
                partyName:
                  type: string
                  description: The name of the engaged party that is linked to the PartyRole object.
            - allOf:
              - $ref: '#/$defs/Party'
              - gender:
                  type: string
                  description: Gender
                placeOfBirth:
                  type: string
                  description: Reference to the place where the individual was born
                countryOfBirth:
                  type: string
                  description: Country where the individual was born
                nationality:
                  type: string
                  description: Nationality
                maritalStatus:
                  type: string
                  description: Marital status (married, divorced, widow ...)
                birthDate:
                  type: string
                  format: date-time
                  description: Birth date
                deathDate:
                  type: string
                  format: date-time
                  description: Date of death
                title:
                  type: string
                  description: Useful for titles (aristocratic, social,...) Pr, Dr, Sir, ...
                aristocraticTitle:
                  type: string
                  description: e.g. Baron, Graf, Earl
                generation:
                  type: string
                  description: e.g.. Sr, Jr, III (the third)
                preferredGivenName:
                  type: string
                  description: 'Contains the chosen name by which the individual prefers to be addressed. Note: This name may be a name other than a given name, such as a nickname'
                familyNamePrefix:
                  type: string
                  description: Family name prefix
                legalName:
                  type: string
                  description: Legal name or birth name (name one has for official purposes)
                middleName:
                  type: string
                  description: Middles name or initial
                name:
                  type: string
                  description: Full name flatten (first, middle, and last names) - this is the name that is expected to be presented in reference data types such as PartyRef, RelatedParty, etc. that refer to Individual
                formattedName:
                  type: string
                  description: A fully formatted name in one string with all of its pieces in their proper place and all of the necessary punctuation. Useful for specific contexts (Chinese, Japanese, Korean)
                location:
                  type: string
                  description: Temporary current location of the individual (may be used if the individual has approved its sharing)
                status:
                  $ref: '#/$defs/IndividualStateType'
                otherName:
                  type: array
                  items: {}
                  description: List of other names by which this individual is known
                individualIdentification:
                  type: array
                  items: {}
                  description: List of official identifications issued to the individual, such as passport, driving licence, social security number
                disability:
                  type: array
                  items: {}
                  description: List of disabilities suffered by the individual
                languageAbility:
                  type: array
                  items: {}
                  description: List of national languages known by the individual
                skill:
                  type: array
                  items: {}
                  description: List of skills exhibited by the individual
                familyName:
                  type: string
                  description: Contains the non-chosen or inherited name. Also known as last name in the Western context
                givenName:
                  type: string
                  description: First name of the individual
            - allOf:
              - $ref: '#/$defs/Party'
              - isLegalEntity:
                  type: boolean
                  description: If value is true, the organization is a legal entity known by a national referential.
                isHeadOffice:
                  type: boolean
                  description: If value is true, the organization is the head office
                organizationType:
                  type: string
                  description: Type of Organization (company, department...)
                existsDuring:
                  $ref: '#/$defs/TimePeriod'
                name:
                  type: string
                  description: Organization name (department name for example)
                nameType:
                  type: string
                  description: 'Type of the name : Co, Inc, Ltd, etc.'
                status:
                  $ref: '#/$defs/OrganizationStateType'
                otherName:
                  type: array
                  items: {}
                  description: List of additional names by which the organization is known
                organizationIdentification:
                  type: array
                  items: {}
                  description: List of official identifiers given to the organization, for example company number in the registry of companies
                organizationChildRelationship:
                  type: array
                  items: {}
                  description: List of organizations that are contained within this organization. For example if this organization is the Legal Department, the child organizations might include Claims, Courts, Contracts
                organizationParentRelationship:
                  $ref: '#/$defs/OrganizationParentRelationship'
                tradingName:
                  type: string
                  description: Name that the organization (unit) trades under
            - allOf:
              - $ref: '#/$defs/Entity'
              - name:
                  type: string
                  description: A word, term, or phrase by which the PartyRole is known and distinguished from other PartyRoles. It's the name of the PartyRole unique entity.
                description:
                  type: string
                  description: A description of the PartyRole.
                role:
                  type: string
                  description: Role played by the engagedParty in this context. As role is defined by partyRoleSpecification, this role attribute can be used to precise the role defined by partyRoleSpecification, or it can be used to define the role in case there is no partyRoleSpecification.
                engagedParty:
                  $ref: '#/$defs/PartyRef'
                partyRoleSpecification:
                  $ref: '#/$defs/PartyRoleSpecificationRef'
                characteristic:
                  type: array
                  items: {}
                  description: Describes the characteristic of a party role.
                account:
                  type: array
                  items: {}
                agreement:
                  type: array
                  items: {}
                contactMedium:
                  type: array
                  items: {}
                paymentMethod:
                  type: array
                  items: {}
                creditProfile:
                  type: array
                  items: {}
                relatedParty:
                  type: array
                  items: {}
                status:
                  type: string
                  description: Used to track the lifecycle status of the party role.
                statusReason:
                  type: string
                  description: A string providing an explanation on the value of the status lifecycle. For instance if the status is Rejected, statusReason will provide the reason for rejection.
                validFor:
                  $ref: '#/$defs/TimePeriod'
            - type: object
              description: When business partner is the Supplier
              allOf:
              - $ref: '#/$defs/PartyRole'
            - type: object
              description: When business partner is the BusinessPartner
              allOf:
              - $ref: '#/$defs/PartyRole'
            - type: object
              allOf:
              - $ref: '#/$defs/PartyRole'
            - type: object
              allOf:
              - $ref: '#/$defs/PartyRole'
      description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/relatedParty
    creationDate:
      type: string
      format: date-time
      description: The date on which the shopping cart was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/creationDate
    lastUpdate:
      type: string
      format: date-time
      description: The date and time that the shopping cart was last updated
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF663_ShoppingCart/blob/v5.0.0/TMF663-Shopping_Cart-v5.0.0.oas.yaml#/components/schemas/ShoppingCart/properties/lastUpdate
  type: object
  description: Shopping Cart resource is used for the temporarily selection and reservation of product offerings in e-commerce, call center and retail purchase. Shopping cart supports purchase of both physical and digital goods and service (e.g. handset, telecom network service). Shopping Cart contain list of cart items, a reference to customer (partyRole) or contact medium in case customer not exist, and the total items price including promotions (TM Forum TMF663 Shopping Cart 5.0.0, OpenAPI component ShoppingCart; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ShoppingCart/schema.json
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

#### ShoppingCart NGSI-v2 key-values Example

Here is an example of a ShoppingCart in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShoppingCart:1203",
  "type": "ShoppingCart",
  "tmfId": "1203",
  "tmfType": "ShoppingCart",
  "cartItem": [
    {
      "id": "1203-100",
      "action": "add",
      "quantity": 1,
      "status": "active",
      "@type": "CartItem",
      "itemTotalPrice": [
        {
          "description": "Total Recurring Price.",
          "name": "Monthly Price",
          "priceType": "recurring",
          "recurringChargePeriod": "month",
          "@type": "CartPrice",
          "price": {
            "taxRate": 10,
            "dutyFreeAmount": {
              "unit": "EUR",
              "value": 29
            },
            "taxIncludedAmount": {
              "unit": "EUR",
              "value": 31.9
            },
            "@type": "Price"
          },
          "priceAlteration": [
            {
              "@type": "PriceAlteration",
              "applicationDuration": 3,
              "description": "First 3 month get 50% off",
              "name": "WelcomeDiscount",
              "priceType": "recurring",
              "priority": 1,
              "recurringChargePeriod": "month",
              "price": {
                "percentage": 50,
                "@type": "Price"
              }
            }
          ]
        }
      ],
      "itemPrice": [
        {
          "description": "Total Recurring Price.",
          "name": "Monthly Price",
          "priceType": "recurring",
          "recurringChargePeriod": "month",
          "@type": "CartPrice",
          "price": {
            "taxRate": 10,
            "dutyFreeAmount": {
              "unit": "EUR",
              "value": 29
            },
            "taxIncludedAmount": {
              "unit": "EUR",
              "value": 31.9
            },
            "@type": "Price"
          },
          "priceAlteration": [
            {
              "@type": "PriceAlteration",
              "applicationDuration": 3,
              "description": "First 3 month get 50% off",
              "name": "WelcomeDiscount",
              "priceType": "recurring",
              "priority": 1,
              "recurringChargePeriod": "month",
              "price": {
                "percentage": 50,
                "@type": "Price"
              }
            }
          ],
          "productOfferingPrice": {
            "id": "1788",
            "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOfferingPrice/1788",
            "name": "Recurring Monthly Price for Talk Simple 25",
            "@type": "ProductOfferingPriceRef",
            "@referredType": "ProductOfferingPrice"
          }
        }
      ],
      "itemTerm": [
        {
          "description": "Tariff plan 12 Months commitment",
          "name": "12Months",
          "@type": "CartTerm",
          "duration": {
            "amount": 12,
            "units": "month"
          }
        }
      ],
      "note": [
        {
          "id": "88",
          "@type": "Note",
          "author": "customer care agent",
          "date": "2019-05-28T12:02:41.791Z",
          "text": "Please wrap with double bag"
        }
      ],
      "product": {
        "name": "Talk Simple 25",
        "@type": "Product",
        "productCharacteristic": [
          {
            "name": "TEL_MSISDN",
            "valueType": "string",
            "value": "415 555 0139",
            "@type": "StringCharacteristic"
          }
        ],
        "relatedParty": [
          {
            "role": "member",
            "@type": "RelatedPartyOrPartyRole",
            "partyOrPartyRole": {
              "id": "9866",
              "href": "https://mycsp.com:8080/tmf-api/partyManagement/v4/individual/9866",
              "@type": "PartyRef",
              "@referredType": "Individual"
            }
          }
        ]
      },
      "productOffering": {
        "id": "142456",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOffering/142456",
        "name": "Talk Simple 25",
        "@referredType": "ProductOffering",
        "@type": "ProductOfferingRef"
      }
    }
  ],
  "cartTotalPrice": [
    {
      "description": "Total Recurring Price.",
      "name": "Monthly Price",
      "priceType": "recurring",
      "recurringChargePeriod": "month",
      "@type": "CartPrice",
      "price": {
        "taxRate": 10,
        "dutyFreeAmount": {
          "unit": "EUR",
          "value": 29
        },
        "taxIncludedAmount": {
          "unit": "EUR",
          "value": 31.9
        },
        "@type": "Price"
      },
      "priceAlteration": [
        {
          "@type": "PriceAlteration",
          "applicationDuration": 3,
          "description": "Total Discount",
          "name": "WelcomeDiscount",
          "priceType": "recurring",
          "priority": 1,
          "recurringChargePeriod": "month",
          "price": {
            "percentage": 50,
            "@type": "Price"
          }
        }
      ]
    }
  ],
  "relatedParty": [
    {
      "role": "customer",
      "@type": "RelatedPartyOrPartyRole",
      "partyOrPartyRole": {
        "id": "9176",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v4/customer/9176",
        "@type": "PartyRoleRef",
        "@referredType": "Customer"
      }
    }
  ],
  "creationDate": "2021-08-28T12:02:41.791Z",
  "validFor": {
    "endDateTime": "2022-05-28T12:02:41.791Z",
    "startDateTime": "2021-08-28T12:02:41.791Z"
  },
  "source": "Adapted from the example payload 'ShoppingCart_retrieve_example_response' of the TMF663 Shopping Cart 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ShoppingCart NGSI-v2 normalized Example

Here is an example of a ShoppingCart in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShoppingCart:1203",
  "type": "ShoppingCart",
  "tmfId": {
    "type": "Text",
    "value": "1203"
  },
  "tmfType": {
    "type": "Text",
    "value": "ShoppingCart"
  },
  "cartItem": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1203-100",
        "action": "add",
        "quantity": 1,
        "status": "active",
        "@type": "CartItem",
        "itemTotalPrice": [
          {
            "description": "Total Recurring Price.",
            "name": "Monthly Price",
            "priceType": "recurring",
            "recurringChargePeriod": "month",
            "@type": "CartPrice",
            "price": {
              "taxRate": 10,
              "dutyFreeAmount": {
                "unit": "EUR",
                "value": 29
              },
              "taxIncludedAmount": {
                "unit": "EUR",
                "value": 31.9
              },
              "@type": "Price"
            },
            "priceAlteration": [
              {
                "@type": "PriceAlteration",
                "applicationDuration": 3,
                "description": "First 3 month get 50% off",
                "name": "WelcomeDiscount",
                "priceType": "recurring",
                "priority": 1,
                "recurringChargePeriod": "month",
                "price": {
                  "percentage": 50,
                  "@type": "Price"
                }
              }
            ]
          }
        ],
        "itemPrice": [
          {
            "description": "Total Recurring Price.",
            "name": "Monthly Price",
            "priceType": "recurring",
            "recurringChargePeriod": "month",
            "@type": "CartPrice",
            "price": {
              "taxRate": 10,
              "dutyFreeAmount": {
                "unit": "EUR",
                "value": 29
              },
              "taxIncludedAmount": {
                "unit": "EUR",
                "value": 31.9
              },
              "@type": "Price"
            },
            "priceAlteration": [
              {
                "@type": "PriceAlteration",
                "applicationDuration": 3,
                "description": "First 3 month get 50% off",
                "name": "WelcomeDiscount",
                "priceType": "recurring",
                "priority": 1,
                "recurringChargePeriod": "month",
                "price": {
                  "percentage": 50,
                  "@type": "Price"
                }
              }
            ],
            "productOfferingPrice": {
              "id": "1788",
              "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOfferingPrice/1788",
              "name": "Recurring Monthly Price for Talk Simple 25",
              "@type": "ProductOfferingPriceRef",
              "@referredType": "ProductOfferingPrice"
            }
          }
        ],
        "itemTerm": [
          {
            "description": "Tariff plan 12 Months commitment",
            "name": "12Months",
            "@type": "CartTerm",
            "duration": {
              "amount": 12,
              "units": "month"
            }
          }
        ],
        "note": [
          {
            "id": "88",
            "@type": "Note",
            "author": "customer care agent",
            "date": "2019-05-28T12:02:41.791Z",
            "text": "Please wrap with double bag"
          }
        ],
        "product": {
          "name": "Talk Simple 25",
          "@type": "Product",
          "productCharacteristic": [
            {
              "name": "TEL_MSISDN",
              "valueType": "string",
              "value": "415 555 0139",
              "@type": "StringCharacteristic"
            }
          ],
          "relatedParty": [
            {
              "role": "member",
              "@type": "RelatedPartyOrPartyRole",
              "partyOrPartyRole": {
                "id": "9866",
                "href": "https://mycsp.com:8080/tmf-api/partyManagement/v4/individual/9866",
                "@type": "PartyRef",
                "@referredType": "Individual"
              }
            }
          ]
        },
        "productOffering": {
          "id": "142456",
          "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOffering/142456",
          "name": "Talk Simple 25",
          "@referredType": "ProductOffering",
          "@type": "ProductOfferingRef"
        }
      }
    ]
  },
  "cartTotalPrice": {
    "type": "StructuredValue",
    "value": [
      {
        "description": "Total Recurring Price.",
        "name": "Monthly Price",
        "priceType": "recurring",
        "recurringChargePeriod": "month",
        "@type": "CartPrice",
        "price": {
          "taxRate": 10,
          "dutyFreeAmount": {
            "unit": "EUR",
            "value": 29
          },
          "taxIncludedAmount": {
            "unit": "EUR",
            "value": 31.9
          },
          "@type": "Price"
        },
        "priceAlteration": [
          {
            "@type": "PriceAlteration",
            "applicationDuration": 3,
            "description": "Total Discount",
            "name": "WelcomeDiscount",
            "priceType": "recurring",
            "priority": 1,
            "recurringChargePeriod": "month",
            "price": {
              "percentage": 50,
              "@type": "Price"
            }
          }
        ]
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "customer",
        "@type": "RelatedPartyOrPartyRole",
        "partyOrPartyRole": {
          "id": "9176",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v4/customer/9176",
          "@type": "PartyRoleRef",
          "@referredType": "Customer"
        }
      }
    ]
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2021-08-28T12:02:41.791Z"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "2022-05-28T12:02:41.791Z",
      "startDateTime": "2021-08-28T12:02:41.791Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'ShoppingCart_retrieve_example_response' of the TMF663 Shopping Cart 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ShoppingCart NGSI-LD key-values Example

Here is an example of a ShoppingCart in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShoppingCart:1203",
  "type": "ShoppingCart",
  "tmfId": "1203",
  "tmfType": "ShoppingCart",
  "cartItem": [
    {
      "id": "1203-100",
      "action": "add",
      "quantity": 1,
      "status": "active",
      "@type": "CartItem",
      "itemTotalPrice": [
        {
          "description": "Total Recurring Price.",
          "name": "Monthly Price",
          "priceType": "recurring",
          "recurringChargePeriod": "month",
          "@type": "CartPrice",
          "price": {
            "taxRate": 10,
            "dutyFreeAmount": {
              "unit": "EUR",
              "value": 29
            },
            "taxIncludedAmount": {
              "unit": "EUR",
              "value": 31.9
            },
            "@type": "Price"
          },
          "priceAlteration": [
            {
              "@type": "PriceAlteration",
              "applicationDuration": 3,
              "description": "First 3 month get 50% off",
              "name": "WelcomeDiscount",
              "priceType": "recurring",
              "priority": 1,
              "recurringChargePeriod": "month",
              "price": {
                "percentage": 50,
                "@type": "Price"
              }
            }
          ]
        }
      ],
      "itemPrice": [
        {
          "description": "Total Recurring Price.",
          "name": "Monthly Price",
          "priceType": "recurring",
          "recurringChargePeriod": "month",
          "@type": "CartPrice",
          "price": {
            "taxRate": 10,
            "dutyFreeAmount": {
              "unit": "EUR",
              "value": 29
            },
            "taxIncludedAmount": {
              "unit": "EUR",
              "value": 31.9
            },
            "@type": "Price"
          },
          "priceAlteration": [
            {
              "@type": "PriceAlteration",
              "applicationDuration": 3,
              "description": "First 3 month get 50% off",
              "name": "WelcomeDiscount",
              "priceType": "recurring",
              "priority": 1,
              "recurringChargePeriod": "month",
              "price": {
                "percentage": 50,
                "@type": "Price"
              }
            }
          ],
          "productOfferingPrice": {
            "id": "1788",
            "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOfferingPrice/1788",
            "name": "Recurring Monthly Price for Talk Simple 25",
            "@type": "ProductOfferingPriceRef",
            "@referredType": "ProductOfferingPrice"
          }
        }
      ],
      "itemTerm": [
        {
          "description": "Tariff plan 12 Months commitment",
          "name": "12Months",
          "@type": "CartTerm",
          "duration": {
            "amount": 12,
            "units": "month"
          }
        }
      ],
      "note": [
        {
          "id": "88",
          "@type": "Note",
          "author": "customer care agent",
          "date": "2019-05-28T12:02:41.791Z",
          "text": "Please wrap with double bag"
        }
      ],
      "product": {
        "name": "Talk Simple 25",
        "@type": "Product",
        "productCharacteristic": [
          {
            "name": "TEL_MSISDN",
            "valueType": "string",
            "value": "415 555 0139",
            "@type": "StringCharacteristic"
          }
        ],
        "relatedParty": [
          {
            "role": "member",
            "@type": "RelatedPartyOrPartyRole",
            "partyOrPartyRole": {
              "id": "9866",
              "href": "https://mycsp.com:8080/tmf-api/partyManagement/v4/individual/9866",
              "@type": "PartyRef",
              "@referredType": "Individual"
            }
          }
        ]
      },
      "productOffering": {
        "id": "142456",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOffering/142456",
        "name": "Talk Simple 25",
        "@referredType": "ProductOffering",
        "@type": "ProductOfferingRef"
      }
    }
  ],
  "cartTotalPrice": [
    {
      "description": "Total Recurring Price.",
      "name": "Monthly Price",
      "priceType": "recurring",
      "recurringChargePeriod": "month",
      "@type": "CartPrice",
      "price": {
        "taxRate": 10,
        "dutyFreeAmount": {
          "unit": "EUR",
          "value": 29
        },
        "taxIncludedAmount": {
          "unit": "EUR",
          "value": 31.9
        },
        "@type": "Price"
      },
      "priceAlteration": [
        {
          "@type": "PriceAlteration",
          "applicationDuration": 3,
          "description": "Total Discount",
          "name": "WelcomeDiscount",
          "priceType": "recurring",
          "priority": 1,
          "recurringChargePeriod": "month",
          "price": {
            "percentage": 50,
            "@type": "Price"
          }
        }
      ]
    }
  ],
  "relatedParty": [
    {
      "role": "customer",
      "@type": "RelatedPartyOrPartyRole",
      "partyOrPartyRole": {
        "id": "9176",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v4/customer/9176",
        "@type": "PartyRoleRef",
        "@referredType": "Customer"
      }
    }
  ],
  "creationDate": "2021-08-28T12:02:41.791Z",
  "validFor": {
    "endDateTime": "2022-05-28T12:02:41.791Z",
    "startDateTime": "2021-08-28T12:02:41.791Z"
  },
  "source": "Adapted from the example payload 'ShoppingCart_retrieve_example_response' of the TMF663 Shopping Cart 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ShoppingCart/context.jsonld"
  ]
}
```

</details>

#### ShoppingCart NGSI-LD normalized Example

Here is an example of a ShoppingCart in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShoppingCart:1203",
  "type": "ShoppingCart",
  "tmfId": {
    "type": "Property",
    "value": "1203"
  },
  "tmfType": {
    "type": "Property",
    "value": "ShoppingCart"
  },
  "cartItem": {
    "type": "Property",
    "value": [
      {
        "id": "1203-100",
        "action": "add",
        "quantity": 1,
        "status": "active",
        "@type": "CartItem",
        "itemTotalPrice": [
          {
            "description": "Total Recurring Price.",
            "name": "Monthly Price",
            "priceType": "recurring",
            "recurringChargePeriod": "month",
            "@type": "CartPrice",
            "price": {
              "taxRate": 10,
              "dutyFreeAmount": {
                "unit": "EUR",
                "value": 29
              },
              "taxIncludedAmount": {
                "unit": "EUR",
                "value": 31.9
              },
              "@type": "Price"
            },
            "priceAlteration": [
              {
                "@type": "PriceAlteration",
                "applicationDuration": 3,
                "description": "First 3 month get 50% off",
                "name": "WelcomeDiscount",
                "priceType": "recurring",
                "priority": 1,
                "recurringChargePeriod": "month",
                "price": {
                  "percentage": 50,
                  "@type": "Price"
                }
              }
            ]
          }
        ],
        "itemPrice": [
          {
            "description": "Total Recurring Price.",
            "name": "Monthly Price",
            "priceType": "recurring",
            "recurringChargePeriod": "month",
            "@type": "CartPrice",
            "price": {
              "taxRate": 10,
              "dutyFreeAmount": {
                "unit": "EUR",
                "value": 29
              },
              "taxIncludedAmount": {
                "unit": "EUR",
                "value": 31.9
              },
              "@type": "Price"
            },
            "priceAlteration": [
              {
                "@type": "PriceAlteration",
                "applicationDuration": 3,
                "description": "First 3 month get 50% off",
                "name": "WelcomeDiscount",
                "priceType": "recurring",
                "priority": 1,
                "recurringChargePeriod": "month",
                "price": {
                  "percentage": 50,
                  "@type": "Price"
                }
              }
            ],
            "productOfferingPrice": {
              "id": "1788",
              "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOfferingPrice/1788",
              "name": "Recurring Monthly Price for Talk Simple 25",
              "@type": "ProductOfferingPriceRef",
              "@referredType": "ProductOfferingPrice"
            }
          }
        ],
        "itemTerm": [
          {
            "description": "Tariff plan 12 Months commitment",
            "name": "12Months",
            "@type": "CartTerm",
            "duration": {
              "amount": 12,
              "units": "month"
            }
          }
        ],
        "note": [
          {
            "id": "88",
            "@type": "Note",
            "author": "customer care agent",
            "date": "2019-05-28T12:02:41.791Z",
            "text": "Please wrap with double bag"
          }
        ],
        "product": {
          "name": "Talk Simple 25",
          "@type": "Product",
          "productCharacteristic": [
            {
              "name": "TEL_MSISDN",
              "valueType": "string",
              "value": "415 555 0139",
              "@type": "StringCharacteristic"
            }
          ],
          "relatedParty": [
            {
              "role": "member",
              "@type": "RelatedPartyOrPartyRole",
              "partyOrPartyRole": {
                "id": "9866",
                "href": "https://mycsp.com:8080/tmf-api/partyManagement/v4/individual/9866",
                "@type": "PartyRef",
                "@referredType": "Individual"
              }
            }
          ]
        },
        "productOffering": {
          "id": "142456",
          "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOffering/142456",
          "name": "Talk Simple 25",
          "@referredType": "ProductOffering",
          "@type": "ProductOfferingRef"
        }
      }
    ]
  },
  "cartTotalPrice": {
    "type": "Property",
    "value": [
      {
        "description": "Total Recurring Price.",
        "name": "Monthly Price",
        "priceType": "recurring",
        "recurringChargePeriod": "month",
        "@type": "CartPrice",
        "price": {
          "taxRate": 10,
          "dutyFreeAmount": {
            "unit": "EUR",
            "value": 29
          },
          "taxIncludedAmount": {
            "unit": "EUR",
            "value": 31.9
          },
          "@type": "Price"
        },
        "priceAlteration": [
          {
            "@type": "PriceAlteration",
            "applicationDuration": 3,
            "description": "Total Discount",
            "name": "WelcomeDiscount",
            "priceType": "recurring",
            "priority": 1,
            "recurringChargePeriod": "month",
            "price": {
              "percentage": 50,
              "@type": "Price"
            }
          }
        ]
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "customer",
        "@type": "RelatedPartyOrPartyRole",
        "partyOrPartyRole": {
          "id": "9176",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v4/customer/9176",
          "@type": "PartyRoleRef",
          "@referredType": "Customer"
        }
      }
    ]
  },
  "creationDate": {
    "type": "Property",
    "value": "2021-08-28T12:02:41.791Z"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "2022-05-28T12:02:41.791Z",
      "startDateTime": "2021-08-28T12:02:41.791Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'ShoppingCart_retrieve_example_response' of the TMF663 Shopping Cart 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ShoppingCart/context.jsonld"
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

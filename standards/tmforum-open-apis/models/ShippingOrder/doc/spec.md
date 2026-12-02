<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ShippingOrder
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A Shipping Order is a document used by a business to specify what items are to be transferred from a storage location or warehouse to which person and to which new location. A Shipping Order can typically be sent along with a shipment of goods so that the person receiving them can verify that the document correctly reflects the items that they actually received. (TM Forum TMF700 API ShippingOrder 4.0.0, Swagger definition ShippingOrder; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ShippingOrder:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ShippingOrder'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ShippingOrder:&lt;tmfId&gt;. Identifier of the Shipping Order. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/id](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/id)
- `href[string]`: Shipping Order unique reference. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/href](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/href)
- `creationDate[date-time]`: Date of the Shipping Order. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/creationDate](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/creationDate)
- `lastUpdateDate[date-time]`: Date of the Shipping Order. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/lastUpdateDate](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/lastUpdateDate)
- `status[string]`: status of shipping order e.g active , savedForLater. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/status](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/status)
- `note[array]`: A list of notes made on this shipping shipment. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/note](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/note)
- `placeFrom[object]`: Source location of the item. E.g. warehouse or shop location. The location can be specified at the shipping order level or at the shipping order item level if multiple sources are specified part of the same shipping order. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/placeFrom](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/placeFrom)
  - `id[string]`: Unique identifier of the place
  - `href[string]`: Unique reference of the place
  - `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
  - `role[string]`
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `placeTo[object]`: Destination of the item. E.g. customer home address. The location can be specified at the shipping order level or at the shipping order item level if multiple destinations are specified part of the same shipping order. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/placeTo](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/placeTo)
  - `id[string]`: Unique identifier of the place
  - `href[string]`: Unique reference of the place
  - `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
  - `role[string]`
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `productOrder[uri]`: The product order for which the shipping order is created, if supplied as input the attribute id must be populated. In TMF this is a ProductOrderRef object; here the NGSI-LD id of the referenced ProductOrder entity (urn:ngsi-ld:ProductOrder:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/productOrder](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/productOrder)
- `relatedParty[array]`: An existing related party that has some form of correlation with the given shipping order. It can be recipient, payer, etc. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/relatedParty](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/relatedParty)
- `relatedShippingOrder[object]`: An existing shipping order that has some form of correlation with the given shipping order. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/relatedShippingOrder](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/relatedShippingOrder)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `name[string]`: Name of the related entity.
  - `role[string]`: The role of an entity.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `shippingInstruction[object]`: The product order for which the shipping order is created, if supplied as input the attribute id must be populated. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingInstruction](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingInstruction)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `carrierId[string]`: The carrier identifier
  - `carrierName[string]`: The carrier name
  - `carrierServiceCode[string]`: The service code used by the carrier to ship the package, royal mail ground, royal mail first class, etc
  - `deliveryAttempts[integer]`: Shipping delivery attempts that should be performed
  - `deliverySpeed[string]`: Shipping delivery speed, same day, next day, next business day, etc
  - `labelMessage[string]`: Shipping delivery message label
  - `packageType[string]`: The type of packaging
  - `receiptConfirmation[string]`: Delivery confirmation required for the shipment (none, signature, over18Signature)
  - `shippingType[string]`: The shipping type, e.g. thick_envelope, small_flat_rate_box, large_package, etc.
  - `signatureRequired[boolean]`
  - `warehouseId[string]`: The identification of the warehouse that the shipment is being shipped from.
  - `deliveryTimeSlot[object]`: Shipping delivery time slot
  - `instructionCharacteristic[array]`: Additional shipping characteristics that maybe specific to one or another carrier
  - `insuredValue[object]`: Shipping delivery value
  - `note[array]`: A list of notes made on this shipment item
  - `signatureRequiredBy[string]`: Possible values for the signature requirement upon receiving the shipment
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
- `shippingOrderCharacteristic[array]`: List of characteristics with values. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingOrderCharacteristic](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingOrderCharacteristic)
- `shippingOrderItem[array]`: A list of shipping order items. Each shipping order item has a corresponding Shipment(e.g. parcel) which has one or multiple products in it. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingOrderItem](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingOrderItem)
- `shippingOrderOffering[uri]`: Shipping order can have a corresponding entry in the product catalog (product offering). In TMF this is a ProductOfferingRef object; here the NGSI-LD id of the referenced ProductOffering entity (urn:ngsi-ld:ProductOffering:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingOrderOffering](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingOrderOffering)
- `shippingOrderPrice[object]`: Shipping Order price. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingOrderPrice](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingOrderPrice)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `description[string]`: A narrative that explains in detail the semantics of this product price.
  - `name[string]`: A short descriptive name such as Subscription price.
  - `priceType[string]`: A category that describes the price, such as recurring, discount, allowance, penalty, and so forth.
  - `recurringChargePeriod[string]`: Could be month, week...
  - `unitOfMeasure[string]`: Could be minutes, GB...
  - `billingAccount[object]`: BillingAccount reference. A BillingAccount is a detailed description of a bill structure.
  - `price[object]`: Provides all amounts (tax included, duty free, tax rate), used currency and percentage to apply for Price Alteration.
  - `productOfferingPrice[object]`: ProductPriceOffering reference. An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased
  - `productPriceAlteration[array]`
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/@baseType](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/@schemaLocation](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ShippingOrder' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/@type](https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/@type)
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
ShippingOrder:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ShippingOrder:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ShippingOrder
      description: NGSI-LD Entity type. It must be equal to 'ShippingOrder'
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
      examples:
      - 4aafacbd-11ff-4dc8-b445-305f2215715f123
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ShippingOrder:<tmfId>. Identifier of the Shipping Order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/id
    href:
      examples:
      - http://host/Attachment/4aafacbd-11ff-4dc8-b445-305f2215715f
      type: string
      description: Shipping Order unique reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/href
    creationDate:
      examples:
      - '2020-11-10T08:00:00Z'
      type: string
      format: date-time
      description: Date of the Shipping Order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/creationDate
    lastUpdateDate:
      examples:
      - '2020-11-10T08:00:00Z'
      type: string
      format: date-time
      description: Date of the Shipping Order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/lastUpdateDate
    status:
      examples:
      - active
      type: string
      description: status of shipping order e.g active , savedForLater
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/status
    note:
      type: array
      items:
        type: object
        description: Extra information about a given entity
        properties:
          id:
            examples:
            - - afa9-3d90aaa8da0f
            type: string
            description: Identifier of the note within its containing entity
          author:
            examples:
            - - Mr. N. Bene
            type: string
            description: Author of the note
          date:
            examples:
            - - '2020-11-20T08:00:00Z'
            type: string
            format: date-time
            description: Date of the note
          text:
            examples:
            - - This is important
            type: string
            description: Text of the note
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
      description: A list of notes made on this shipping shipment
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/note
    placeFrom:
      type: object
      description: Source location of the item. E.g. warehouse or shop location. The location can be specified at the shipping order level or at the shipping order item level if multiple sources are specified part of the same shipping order.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/placeFrom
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
    placeTo:
      type: object
      description: Destination of the item. E.g. customer home address. The location can be specified at the shipping order level or at the shipping order item level if multiple destinations are specified part of the same shipping order.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/placeTo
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
    productOrder:
      type: string
      format: uri
      description: The product order for which the shipping order is created, if supplied as input the attribute id must be populated. In TMF this is a ProductOrderRef object; here the NGSI-LD id of the referenced ProductOrder entity (urn:ngsi-ld:ProductOrder:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/productOrder
    relatedParty:
      type: array
      items:
        type: object
        description: Related party specialization that includes contact information
        required:
        - '@referredType'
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
          contactMedium:
            type: array
            items:
              type: object
              description: Indicates the contact medium that could be used to contact the party.
              properties:
                id:
                  type: string
                  description: unique identifier
                href:
                  type: string
                  format: uri
                  description: Hyperlink reference
                mediumType:
                  type: string
                  description: 'Type of the contact medium, such as: email address, telephone number, postal address'
                preferred:
                  type: boolean
                  description: If true, indicates that is the preferred contact medium
                characteristic:
                  type: object
                  description: Any additional characteristic(s) of this contact medium
                  properties:
                    id:
                      type: string
                      description: unique identifier
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    city:
                      type: string
                      description: The city
                    contactType:
                      type: string
                      description: 'The type of contact, for example: phone number such as mobile, fixed home, fixed office. postal address such as shipping instalation…'
                    country:
                      type: string
                      description: The country
                    emailAddress:
                      type: string
                      description: Full email address in standard format
                    faxNumber:
                      type: string
                      description: The fax number of the contact
                    phoneNumber:
                      type: string
                      description: The primary phone number of the contact
                    postCode:
                      type: string
                      description: Postcode
                    socialNetworkId:
                      type: string
                      description: Identifier as a member of a social network
                    stateOrProvince:
                      type: string
                      description: State or province
                    street1:
                      type: string
                      description: Describes the street
                    street2:
                      type: string
                      description: Complementary street description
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
                validFor:
                  type: object
                  description: The time period that the contact medium is valid for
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
      description: An existing related party that has some form of correlation with the given shipping order. It can be recipient, payer, etc.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/relatedParty
    relatedShippingOrder:
      type: object
      description: An existing shipping order that has some form of correlation with the given shipping order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/relatedShippingOrder
      required:
      - role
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
          description: The role of an entity.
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
    shippingInstruction:
      type: object
      description: The product order for which the shipping order is created, if supplied as input the attribute id must be populated
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingInstruction
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          format: uri
          description: Hyperlink reference
        carrierId:
          examples:
          - '1010123'
          type: string
          description: The carrier identifier
        carrierName:
          examples:
          - On Time Deliveries Ltd
          type: string
          description: The carrier name
        carrierServiceCode:
          examples:
          - XH545554533GB
          type: string
          description: The service code used by the carrier to ship the package, royal mail ground, royal mail first class, etc
        deliveryAttempts:
          examples:
          - 3
          type: integer
          description: Shipping delivery attempts that should be performed
        deliverySpeed:
          examples:
          - SameDay
          type: string
          description: Shipping delivery speed, same day, next day, next business day, etc
        labelMessage:
          examples:
          - FAO Ink Industries
          type: string
          description: Shipping delivery message label
        packageType:
          examples:
          - Bottle, gas
          type: string
          description: The type of packaging
        receiptConfirmation:
          examples:
          - signature
          type: string
          description: Delivery confirmation required for the shipment (none, signature, over18Signature)
        shippingType:
          examples:
          - large_package
          type: string
          description: The shipping type, e.g. thick_envelope, small_flat_rate_box, large_package, etc.
        signatureRequired:
          examples:
          - 'true'
          type: boolean
        warehouseId:
          examples:
          - wh12345
          type: string
          description: The identification of the warehouse that the shipment is being shipped from.
        deliveryTimeSlot:
          type: object
          description: Shipping delivery time slot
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
          examples:
          - 12-4pm
        instructionCharacteristic:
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
          description: Additional shipping characteristics that maybe specific to one or another carrier
        insuredValue:
          type: object
          description: Shipping delivery value
          properties:
            unit:
              type: string
              description: Currency (ISO4217 norm uses 3 letters to define the currency)
            value:
              type: number
              format: float
              description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
        note:
          type: array
          items:
            type: object
            description: Extra information about a given entity
            properties:
              id:
                examples:
                - - afa9-3d90aaa8da0f
                type: string
                description: Identifier of the note within its containing entity
              author:
                examples:
                - - Mr. N. Bene
                type: string
                description: Author of the note
              date:
                examples:
                - - '2020-11-20T08:00:00Z'
                type: string
                format: date-time
                description: Date of the note
              text:
                examples:
                - - This is important
                type: string
                description: Text of the note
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
          description: A list of notes made on this shipment item
        signatureRequiredBy:
          type: string
          description: Possible values for the signature requirement upon receiving the shipment
          enum:
          - adult
          - receiver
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
    shippingOrderCharacteristic:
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
      description: List of characteristics with values
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingOrderCharacteristic
    shippingOrderItem:
      type: array
      items:
        type: object
        description: A list of shipping order items
        required:
        - id
        - action
        properties:
          id:
            examples:
            - 4aafacbd-11ff-4dc8-b445-305f2215715f
            type: string
            description: Identifier of the Shipping Order Item
          href:
            type: string
            format: uri
            description: Hyperlink reference
          quantity:
            examples:
            - 10 units
            type: string
            description: Quantity the individual shipment line item
          status:
            examples:
            - active
            type: string
            description: status of shipping order item. e.g active , savedForLater
          action:
            type: string
            description: 'The action to be carried out on the Product. Can be: add, modify, delete, noChange'
            enum:
            - add
            - modify
            - delete
            - noChange
          placeFrom:
            type: object
            description: Source location of the item. E.g. warehouse or shop location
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
          placeTo:
            type: object
            description: Destination of the item. E.g. customer home address.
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
          product:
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
            required:
            - id
            description: The product for which the shipping order is created, if supplied as input the attribute id must be populated
          productOffering:
            type: object
            description: Item has a corresponding offering in the product catalog.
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
            required:
            - id
          productOrderItem:
            type: object
            description: The product order item for which the shipping order is created, if supplied as input the attribute id must be populated
            required:
            - productOrderId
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
              productOrderId:
                type: string
                description: Identifier of the order of which the item is a part of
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
          relatedParty:
            type: array
            items:
              type: object
              description: Related party specialization that includes contact information
              required:
              - '@referredType'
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
                contactMedium:
                  type: array
                  items:
                    type: object
                    description: Indicates the contact medium that could be used to contact the party.
                    properties:
                      id:
                        type: string
                        description: unique identifier
                      href:
                        type: string
                        format: uri
                        description: Hyperlink reference
                      mediumType:
                        type: string
                        description: 'Type of the contact medium, such as: email address, telephone number, postal address'
                      preferred:
                        type: boolean
                        description: If true, indicates that is the preferred contact medium
                      characteristic:
                        $ref: '#/$defs/MediumCharacteristic'
                        description: Any additional characteristic(s) of this contact medium
                      validFor:
                        $ref: '#/$defs/TimePeriod'
                        description: The time period that the contact medium is valid for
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
            description: A party which is involved in this shipment and the role they are playing and address. In case of shipping to addresses where a geo location is needed than then PlaceTo,PlaceFrom can be used.
          shipment:
            type: object
            description: A set of goods to be shipped
            properties:
              id:
                type: string
                description: unique identifier
              href:
                type: string
                format: uri
                description: Hyperlink reference
              collectionDate:
                examples:
                - '2020-11-18T08:00:00Z'
                type: string
                format: date-time
                description: The date the package was collected from the carrier (Collection scenario)
              completionDate:
                examples:
                - '2020-11-20T08:00:00Z'
                type: string
                format: date-time
                description: Effective delivery date amended by the provider
              deliveryDate:
                examples:
                - '2020-11-20T08:00:00Z'
                type: string
                format: date-time
                description: Is the date at which the shipment was completed (customer has taken ownership of the package)
              description:
                examples:
                - Cartridges for Ink Ltd
                type: string
                description: Description of the shipment. It could be the same as the description of the shipment specification.
              expectedDeliveryDate:
                examples:
                - '2020-11-20T08:00:00Z'
                type: string
                format: date-time
                description: The date that the shipment will be delivered
              name:
                type: string
                description: Name of the related entity.
              requestedDeliveryDate:
                examples:
                - '2020-11-20T08:00:00Z'
                type: string
                format: date-time
                description: The date requester by the sender for shipment delivery
              state:
                examples:
                - labelPrinted
                type: string
                description: The current status of the shipment.
              attachment:
                type: array
                items:
                  type: object
                  description: An attachment by value or by reference. An attachment complements the description of an element, for example through a document, a video, a picture.
                  properties:
                    id:
                      examples:
                      - 4aafacbd-11ff-4dc8-b445-305f2215715f
                      type: string
                      description: Unique identifier for this particular attachment
                    href:
                      examples:
                      - http://host/Attachment/4aafacbd-11ff-4dc8-b445-305f2215715f
                      type: string
                      format: uri
                      description: URI for this Attachment
                    attachmentType:
                      examples:
                      - video
                      type: string
                      description: Attachment type such as video, picture
                    content:
                      type: string
                      format: base64
                      description: The actual contents of the attachment object, if embedded, encoded as base64
                    description:
                      examples:
                      - Photograph of the Product
                      type: string
                      description: A narrative text describing the content of the attachment
                    mimeType:
                      type: string
                      description: Attachment mime type such as extension file for video, picture and document
                    name:
                      type: string
                      description: The name of the attachment
                    url:
                      examples:
                      - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
                      type: string
                      format: uri
                      description: Uniform Resource Locator, is a web page address (a subset of URI)
                    size:
                      $ref: '#/$defs/Quantity'
                      description: The size of the attachment.
                    validFor:
                      $ref: '#/$defs/TimePeriod'
                      description: The period of time for which the attachment is valid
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
                description: Attachments that may be of relevance to this shipment, such as shippingLabels, Signature or photos of the delivery
              externalIdentifier:
                type: array
                items:
                  type: object
                  description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
                  required:
                  - id
                  properties:
                    id:
                      examples:
                      - MC2255771199555
                      type: string
                      description: identification of the entity within the external system.
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    externalIdentifierType:
                      examples:
                      - ProductOrder
                      type: string
                      description: Type of the identification, typically would be the type of the entity within the external system
                    owner:
                      examples:
                      - MagentoCommerce
                      type: string
                      description: Name of the external system that owns the entity.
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
                description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
              note:
                type: array
                items:
                  type: object
                  description: Extra information about a given entity
                  properties:
                    id:
                      examples:
                      - - afa9-3d90aaa8da0f
                      type: string
                      description: Identifier of the note within its containing entity
                    author:
                      examples:
                      - - Mr. N. Bene
                      type: string
                      description: Author of the note
                    date:
                      examples:
                      - - '2020-11-20T08:00:00Z'
                      type: string
                      format: date-time
                      description: Date of the note
                    text:
                      examples:
                      - - This is important
                      type: string
                      description: Text of the note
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
                description: A list of notes made on this shipment
              paymentMethod:
                type: object
                description: 'Payment method to be used when delivering the package(e.g.: cash, credit card, ). Structure including at least attribute name. Notice that the use of a voucher can be managed as a specific methodtype, where he voucher code can be passed as value.'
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
                required:
                - id
              placeFrom:
                type: object
                description: Source location of the package. E.g. warehouse or shop location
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
              placeTo:
                type: object
                description: Destination of the package. E.g. customer home address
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
              relatedParty:
                type: array
                items:
                  type: object
                  description: Related party specialization that includes contact information
                  required:
                  - '@referredType'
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
                    contactMedium:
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
                      description: When sub-classing, this defines the sub-class Extensible name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
                description: A list of parties which are involved in this shipment and the role they are playing
              relatedShipment:
                type: array
                items:
                  type: object
                  description: A related shipment addressable entity
                  required:
                  - role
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
                      description: The role of an entity.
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
                description: A list of existing shipments that has some form of correlation with the given shipment
              shipmentCharacteristic:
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
                      description: When sub-classing, this defines the sub-class Extensible name
                description: List of characteristics with values
              shipmentItem:
                type: array
                items:
                  type: object
                  properties:
                    id:
                      examples:
                      - 4aafacbd-11ff-4dc8-b445-305f2215715f789
                      type: string
                      description: Identifier of the individual shipment line item
                    quantity:
                      examples:
                      - 10 units
                      type: string
                      description: Quantity the individual shipment line item
                    sku:
                      examples:
                      - UGG-BB-PUR-06
                      type: string
                      description: SKU (Stock Keeping Unit) is a unique code that you use to identify every inventory item in your warehouse
                    action:
                      $ref: '#/$defs/ShipmentItemActionType'
                      description: 'The action to be carried out on the shipment item. Can be: add, modify, delete, noChange'
                    characteristic:
                      type: array
                      items: {}
                      description: List of characteristics with values that define the test run
                    externalIdentifier:
                      type: array
                      items: {}
                      description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
                    product:
                      $ref: '#/$defs/ProductRefOrValue'
                      description: This data structure captures the product information.
                    productReservationRef:
                      $ref: '#/$defs/ReserveProductStockRef'
                    productStockRef:
                      $ref: '#/$defs/ProductStockRef'
                    shipmentItemPrice:
                      $ref: '#/$defs/Price'
                      description: Item price details
                    weight:
                      $ref: '#/$defs/Quantity'
                      description: Weight of the shipping item package/parcel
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
                description: List of items that are part of the shipment (parcel/package)
              shipmentPrice:
                type: object
                description: Shipment price
                required:
                - price
                - priceType
                properties:
                  id:
                    type: string
                    description: unique identifier
                  href:
                    type: string
                    format: uri
                    description: Hyperlink reference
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
                    items:
                      $ref: '#/$defs/PriceAlteration'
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
              shipmentSpecification:
                type: object
                description: A set of characteristics to describe the shipment
                properties:
                  id:
                    type: string
                    description: unique identifier
                  href:
                    type: string
                    format: uri
                    description: Hyperlink reference
                  description:
                    examples:
                    - Airmail delivery
                    type: string
                    description: Description of this REST resource
                  isBundle:
                    examples:
                    - true
                    type: boolean
                    description: isBundle determines whether an ShipmentSpecification represents a single ShipmentSpecification (false), or a bundle of ShipmentSpecification (true).
                  lastUpdate:
                    examples:
                    - '2020-11-20T08:00:00Z'
                    type: string
                    format: date-time
                    description: Date and time of the last update of this REST resource
                  lifecycleStatus:
                    examples:
                    - active
                    type: string
                    description: Used to indicate the current lifecycle status of this catalog item
                  name:
                    type: string
                    description: Name of the related entity.
                  version:
                    examples:
                    - 4.0.1
                    type: string
                    description: Entity specification version
                  attachment:
                    type: array
                    items:
                      $ref: '#/$defs/AttachmentRefOrValue'
                    description: Attachments that may be of relevance to this specification, such as picture, document, media
                  constraint:
                    type: array
                    items:
                      $ref: '#/$defs/ConstraintRef'
                    description: This is a list of constraint references applied to this specification
                  relatedParty:
                    type: array
                    items:
                      $ref: '#/$defs/RelatedParty'
                    description: Parties who manage or otherwise have an interest in this shipment specification
                  shipmentSpecRelationship:
                    type: array
                    items:
                      $ref: '#/$defs/ShipmentSpecificationRelationship'
                    description: Relationship to another shipment specification, might be dependency, substitution, etc.
                  shipmentSpecificationCharacteristic:
                    type: array
                    items:
                      $ref: '#/$defs/CharacteristicSpecification'
                    description: List of characteristics that the shipment can take
                  targetShipmentSchema:
                    $ref: '#/$defs/TargetShipmentSchema'
                    description: Pointer to a schema that defines the target shipment
                  validFor:
                    $ref: '#/$defs/TimePeriod'
                    description: The period for which this REST resource is valid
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
              shipmentTracking:
                type: object
                description: A reference number usually provided by the delivery partner(carrier) used to identify and track shipments across the delivery network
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
                required:
                - id
              shippingInstruction:
                type: object
                description: Shipping instructions, usually relevant for the carrier.
                properties:
                  id:
                    type: string
                    description: unique identifier
                  href:
                    type: string
                    format: uri
                    description: Hyperlink reference
                  carrierId:
                    examples:
                    - '1010123'
                    type: string
                    description: The carrier identifier
                  carrierName:
                    examples:
                    - On Time Deliveries Ltd
                    type: string
                    description: The carrier name
                  carrierServiceCode:
                    examples:
                    - XH545554533GB
                    type: string
                    description: The service code used by the carrier to ship the package, royal mail ground, royal mail first class, etc
                  deliveryAttempts:
                    examples:
                    - 3
                    type: integer
                    description: Shipping delivery attempts that should be performed
                  deliverySpeed:
                    examples:
                    - SameDay
                    type: string
                    description: Shipping delivery speed, same day, next day, next business day, etc
                  labelMessage:
                    examples:
                    - FAO Ink Industries
                    type: string
                    description: Shipping delivery message label
                  packageType:
                    examples:
                    - Bottle, gas
                    type: string
                    description: The type of packaging
                  receiptConfirmation:
                    examples:
                    - signature
                    type: string
                    description: Delivery confirmation required for the shipment (none, signature, over18Signature)
                  shippingType:
                    examples:
                    - large_package
                    type: string
                    description: The shipping type, e.g. thick_envelope, small_flat_rate_box, large_package, etc.
                  signatureRequired:
                    examples:
                    - 'true'
                    type: boolean
                  warehouseId:
                    examples:
                    - wh12345
                    type: string
                    description: The identification of the warehouse that the shipment is being shipped from.
                  deliveryTimeSlot:
                    examples:
                    - 12-4pm
                    $ref: '#/$defs/TimePeriod'
                    description: Shipping delivery time slot
                  instructionCharacteristic:
                    type: array
                    items:
                      $ref: '#/$defs/Characteristic'
                    description: Additional shipping characteristics that maybe specific to one or another carrier
                  insuredValue:
                    $ref: '#/$defs/Money'
                    description: Shipping delivery value
                  note:
                    type: array
                    items:
                      $ref: '#/$defs/Note'
                    description: A list of notes made on this shipment item
                  signatureRequiredBy:
                    $ref: '#/$defs/SignatureRequiredByType'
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
              weight:
                type: object
                description: Weight of the shipping package/parcel
                properties:
                  amount:
                    default: 1
                    type: number
                    format: float
                    description: Numeric value in a given unit
                  units:
                    type: string
                    description: Unit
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
          shippingInstruction:
            type: object
            description: Shipping instructions, usually relevant for the carrier.
            properties:
              id:
                type: string
                description: unique identifier
              href:
                type: string
                format: uri
                description: Hyperlink reference
              carrierId:
                examples:
                - '1010123'
                type: string
                description: The carrier identifier
              carrierName:
                examples:
                - On Time Deliveries Ltd
                type: string
                description: The carrier name
              carrierServiceCode:
                examples:
                - XH545554533GB
                type: string
                description: The service code used by the carrier to ship the package, royal mail ground, royal mail first class, etc
              deliveryAttempts:
                examples:
                - 3
                type: integer
                description: Shipping delivery attempts that should be performed
              deliverySpeed:
                examples:
                - SameDay
                type: string
                description: Shipping delivery speed, same day, next day, next business day, etc
              labelMessage:
                examples:
                - FAO Ink Industries
                type: string
                description: Shipping delivery message label
              packageType:
                examples:
                - Bottle, gas
                type: string
                description: The type of packaging
              receiptConfirmation:
                examples:
                - signature
                type: string
                description: Delivery confirmation required for the shipment (none, signature, over18Signature)
              shippingType:
                examples:
                - large_package
                type: string
                description: The shipping type, e.g. thick_envelope, small_flat_rate_box, large_package, etc.
              signatureRequired:
                examples:
                - 'true'
                type: boolean
              warehouseId:
                examples:
                - wh12345
                type: string
                description: The identification of the warehouse that the shipment is being shipped from.
              deliveryTimeSlot:
                type: object
                description: Shipping delivery time slot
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
                examples:
                - 12-4pm
              instructionCharacteristic:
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
                      description: When sub-classing, this defines the sub-class Extensible name
                description: Additional shipping characteristics that maybe specific to one or another carrier
              insuredValue:
                type: object
                description: Shipping delivery value
                properties:
                  unit:
                    type: string
                    description: Currency (ISO4217 norm uses 3 letters to define the currency)
                  value:
                    type: number
                    format: float
                    description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
              note:
                type: array
                items:
                  type: object
                  description: Extra information about a given entity
                  properties:
                    id:
                      examples:
                      - - afa9-3d90aaa8da0f
                      type: string
                      description: Identifier of the note within its containing entity
                    author:
                      examples:
                      - - Mr. N. Bene
                      type: string
                      description: Author of the note
                    date:
                      examples:
                      - - '2020-11-20T08:00:00Z'
                      type: string
                      format: date-time
                      description: Date of the note
                    text:
                      examples:
                      - - This is important
                      type: string
                      description: Text of the note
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
                description: A list of notes made on this shipment item
              signatureRequiredBy:
                type: string
                description: Possible values for the signature requirement upon receiving the shipment
                enum:
                - adult
                - receiver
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
          shippingOrderItemOffering:
            type: object
            description: Each shipping order item can have a corresponding product offer in the product catalog.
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
            required:
            - id
          shippingOrderItemPrice:
            type: object
            description: Shipping Order Item price. The price of shipping this item. It depends if there is a ShippingOrder level price or per each individual item.
            required:
            - price
            - priceType
            properties:
              id:
                type: string
                description: unique identifier
              href:
                type: string
                format: uri
                description: Hyperlink reference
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
                  ratingType:
                    type: string
                    description: Indicates whether the account follows a specific payment option such as prepaid or postpaid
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
              price:
                type: object
                description: Provides all amounts (tax included, duty free, tax rate), used currency and percentage to apply for Price Alteration.
                properties:
                  id:
                    type: string
                    description: unique identifier
                  href:
                    type: string
                    format: uri
                    description: Hyperlink reference
                  percentage:
                    type: number
                    format: float
                    description: Percentage to apply for ProdOfferPriceAlteration
                  taxRate:
                    type: number
                    format: float
                    description: Tax rate
                  dutyFreeAmount:
                    $ref: '#/$defs/Money'
                    description: All taxes excluded amount (expressed in the given currency)
                  taxIncludedAmount:
                    $ref: '#/$defs/Money'
                    description: All taxes included amount (expressed in the given currency)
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
              productOfferingPrice:
                type: object
                description: ProductPriceOffering reference. An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased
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
                required:
                - id
              productPriceAlteration:
                type: array
                items:
                  type: object
                  description: Is an amount, usually of money, that modifies the price charged for an order item.
                  required:
                  - price
                  - priceType
                  properties:
                    id:
                      type: string
                      description: unique identifier
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    applicationDuration:
                      type: integer
                      description: Duration during which the alteration applies on the order item price (for instance 2 months free of charge for the recurring charge)
                    description:
                      type: string
                      description: A narrative that explains in detail the semantics of this order item price alteration
                    name:
                      type: string
                      description: Name of the order item price alteration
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
                      $ref: '#/$defs/Price'
                    productOfferingPrice:
                      $ref: '#/$defs/ProductOfferingPriceRef'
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
      description: A list of shipping order items. Each shipping order item has a corresponding Shipment(e.g. parcel) which has one or multiple products in it
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingOrderItem
    shippingOrderOffering:
      type: string
      format: uri
      description: Shipping order can have a corresponding entry in the product catalog (product offering). In TMF this is a ProductOfferingRef object; here the NGSI-LD id of the referenced ProductOffering entity (urn:ngsi-ld:ProductOffering:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingOrderOffering
    shippingOrderPrice:
      type: object
      description: Shipping Order price
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/shippingOrderPrice
      required:
      - price
      - priceType
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          format: uri
          description: Hyperlink reference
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
            ratingType:
              type: string
              description: Indicates whether the account follows a specific payment option such as prepaid or postpaid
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
        price:
          type: object
          description: Provides all amounts (tax included, duty free, tax rate), used currency and percentage to apply for Price Alteration.
          properties:
            id:
              type: string
              description: unique identifier
            href:
              type: string
              format: uri
              description: Hyperlink reference
            percentage:
              type: number
              format: float
              description: Percentage to apply for ProdOfferPriceAlteration
            taxRate:
              type: number
              format: float
              description: Tax rate
            dutyFreeAmount:
              type: object
              description: All taxes excluded amount (expressed in the given currency)
              properties:
                unit:
                  type: string
                  description: Currency (ISO4217 norm uses 3 letters to define the currency)
                value:
                  type: number
                  format: float
                  description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
            taxIncludedAmount:
              type: object
              description: All taxes included amount (expressed in the given currency)
              properties:
                unit:
                  type: string
                  description: Currency (ISO4217 norm uses 3 letters to define the currency)
                value:
                  type: number
                  format: float
                  description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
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
        productOfferingPrice:
          type: object
          description: ProductPriceOffering reference. An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased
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
          required:
          - id
        productPriceAlteration:
          type: array
          items:
            type: object
            description: Is an amount, usually of money, that modifies the price charged for an order item.
            required:
            - price
            - priceType
            properties:
              id:
                type: string
                description: unique identifier
              href:
                type: string
                format: uri
                description: Hyperlink reference
              applicationDuration:
                type: integer
                description: Duration during which the alteration applies on the order item price (for instance 2 months free of charge for the recurring charge)
              description:
                type: string
                description: A narrative that explains in detail the semantics of this order item price alteration
              name:
                type: string
                description: Name of the order item price alteration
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
                type: object
                description: Provides all amounts (tax included, duty free, tax rate), used currency and percentage to apply for Price Alteration.
                properties:
                  id:
                    type: string
                    description: unique identifier
                  href:
                    type: string
                    format: uri
                    description: Hyperlink reference
                  percentage:
                    type: number
                    format: float
                    description: Percentage to apply for ProdOfferPriceAlteration
                  taxRate:
                    type: number
                    format: float
                    description: Tax rate
                  dutyFreeAmount:
                    $ref: '#/$defs/Money'
                    description: All taxes excluded amount (expressed in the given currency)
                  taxIncludedAmount:
                    $ref: '#/$defs/Money'
                    description: All taxes included amount (expressed in the given currency)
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
              productOfferingPrice:
                type: object
                description: ProductPriceOffering reference. An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased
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
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ShippingOrder'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF700_ShippingOrder/blob/e00143dfbf2af5712e54a7eb57af7233b66aae84/TMF700-ShippingOrder-v4.0.0.swagger.json#/definitions/ShippingOrder/properties/@type
  type: object
  description: A Shipping Order is a document used by a business to specify what items are to be transferred from a storage location or warehouse to which person and to which new location. A Shipping Order can typically be sent along with a shipment of goods so that the person receiving them can verify that the document correctly reflects the items that they actually received. (TM Forum TMF700 API ShippingOrder 4.0.0, Swagger definition ShippingOrder; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ShippingOrder/schema.json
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

#### ShippingOrder NGSI-v2 key-values Example

Here is an example of a ShippingOrder in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShippingOrder:538b3008-0000-4000-8000-421d2136759d",
  "type": "ShippingOrder",
  "tmfId": "538b3008-0000-4000-8000-421d2136759d",
  "tmfType": "ShippingOrder",
  "creationDate": "2020-11-10T08:00:00Z",
  "lastUpdateDate": "2020-11-10T08:00:00Z",
  "status": "active",
  "productOrder": "urn:ngsi-ld:ProductOrder:30001",
  "shippingOrderOffering": "urn:ngsi-ld:ProductOffering:7655",
  "source": "Synthetic example generated from the TMF700 API ShippingOrder 4.0.0 Swagger schema (the specification has no example payload for ShippingOrder); values are placeholders, not real data."
}
```

</details>

#### ShippingOrder NGSI-v2 normalized Example

Here is an example of a ShippingOrder in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShippingOrder:538b3008-0000-4000-8000-421d2136759d",
  "type": "ShippingOrder",
  "tmfId": {
    "type": "Text",
    "value": "538b3008-0000-4000-8000-421d2136759d"
  },
  "tmfType": {
    "type": "Text",
    "value": "ShippingOrder"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2020-11-10T08:00:00Z"
  },
  "lastUpdateDate": {
    "type": "DateTime",
    "value": "2020-11-10T08:00:00Z"
  },
  "status": {
    "type": "Text",
    "value": "active"
  },
  "productOrder": {
    "type": "URL",
    "value": "urn:ngsi-ld:ProductOrder:30001"
  },
  "shippingOrderOffering": {
    "type": "URL",
    "value": "urn:ngsi-ld:ProductOffering:7655"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF700 API ShippingOrder 4.0.0 Swagger schema (the specification has no example payload for ShippingOrder); values are placeholders, not real data."
  }
}
```

</details>

#### ShippingOrder NGSI-LD key-values Example

Here is an example of a ShippingOrder in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShippingOrder:538b3008-0000-4000-8000-421d2136759d",
  "type": "ShippingOrder",
  "tmfId": "538b3008-0000-4000-8000-421d2136759d",
  "tmfType": "ShippingOrder",
  "creationDate": "2020-11-10T08:00:00Z",
  "lastUpdateDate": "2020-11-10T08:00:00Z",
  "status": "active",
  "productOrder": "urn:ngsi-ld:ProductOrder:30001",
  "shippingOrderOffering": "urn:ngsi-ld:ProductOffering:7655",
  "source": "Synthetic example generated from the TMF700 API ShippingOrder 4.0.0 Swagger schema (the specification has no example payload for ShippingOrder); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ShippingOrder/context.jsonld"
  ]
}
```

</details>

#### ShippingOrder NGSI-LD normalized Example

Here is an example of a ShippingOrder in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShippingOrder:538b3008-0000-4000-8000-421d2136759d",
  "type": "ShippingOrder",
  "tmfId": {
    "type": "Property",
    "value": "538b3008-0000-4000-8000-421d2136759d"
  },
  "tmfType": {
    "type": "Property",
    "value": "ShippingOrder"
  },
  "creationDate": {
    "type": "Property",
    "value": "2020-11-10T08:00:00Z"
  },
  "lastUpdateDate": {
    "type": "Property",
    "value": "2020-11-10T08:00:00Z"
  },
  "status": {
    "type": "Property",
    "value": "active"
  },
  "productOrder": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ProductOrder:30001"
  },
  "shippingOrderOffering": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ProductOffering:7655"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF700 API ShippingOrder 4.0.0 Swagger schema (the specification has no example payload for ShippingOrder); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ShippingOrder/context.jsonld"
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

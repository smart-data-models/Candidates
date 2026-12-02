<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Product
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A product offering procured by a customer or other interested party playing a party role. A product is realized as one or more service(s) and / or resource(s). (TM Forum TMF637 ProductInventory 5.0.0, OpenAPI component Product; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.2
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Product:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Product'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Product' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Product:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `agreementItem[array]`: It's a Agreement item that has been executed previously. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/agreementItem](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/agreementItem)
- `billingAccount[uri]`: BillingAccount reference. A BillingAccount is a detailed description of a bill structure. In TMF this is a BillingAccountRef object; here the NGSI-LD id of the referenced BillingAccount entity (urn:ngsi-ld:BillingAccount:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/billingAccount](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/billingAccount)
- `creationDate[date-time]`: Date and time when the product was created. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/creationDate](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/creationDate)
- `description[string]`: Is the description of the product. It could be copied from the description of the Product Offering. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/description](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/description)
- `isBundle[boolean]`: If true, the product is a ProductBundle which is an instantiation of a BundledProductOffering. If false, the product is a ProductComponent which is an instantiation of a SimpleProductOffering. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/isBundle](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/isBundle)
- `isCustomerVisible[boolean]`: If true, the product is visible by the customer. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/isCustomerVisible](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/isCustomerVisible)
- `name[string]`: Name of the product. It could be the same as the name of the product offering. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/name](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/name)
- `orderDate[date-time]`: Is the date when the product was ordered. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/orderDate](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/orderDate)
- `productCharacteristic[array]`: Describes a given characteristic of an object or entity through a name/value pair. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productCharacteristic](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productCharacteristic)
- `productOffering[uri]`: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information. In TMF this is a ProductOfferingRef object; here the NGSI-LD id of the referenced ProductOffering entity (urn:ngsi-ld:ProductOffering:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productOffering](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productOffering)
- `productOrderItem[array]`: It's a Order item that has been executed previously. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productOrderItem](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productOrderItem)
- `product[array]`: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Product entity and not the ProductRefOrValue class itself. In TMF this is an array of ProductRefOrValue objects; here the NGSI-LD ids of the referenced Product entities (urn:ngsi-ld:Product:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/product](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/product)
- `productPrice[array]`: Description of price and discount awarded. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productPrice](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productPrice)
- `productRelationship[array]`: Used to describe relationship between product. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productRelationship](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productRelationship)
- `productSerialNumber[string]`: Is the serial number for the product. This is typically applicable to tangible products e.g. Broadband Router. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productSerialNumber](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productSerialNumber)
- `productSpecification[uri]`: ProductSpecification reference. A product Specification represents entities that are orderable from the provider of the catalog. In TMF this is a ProductSpecificationRef object; here the NGSI-LD id of the referenced ProductSpecification entity (urn:ngsi-ld:ProductSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productSpecification](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productSpecification)
- `productTerm[array]`: Description of a productTerm linked to this product. This represent a commitment with a duration. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productTerm](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productTerm)
- `realizingResource[array]`: Resource reference, for when Resource is used by other entities. In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/realizingResource](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/realizingResource)
- `realizingService[array]`: Service reference, for when Service is used by other entities. In TMF this is an array of ServiceRef objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/realizingService](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/realizingService)
- `relatedParty[array]`: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/relatedParty](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/relatedParty)
- `place[array]`: Entity reference. The polymorphic attributes @type, @schemaLocation & @referredType are related to the RelatedPlace entity and not the RelatedPlaceRefOrValue class itself. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/place](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/place)
- `startDate[date-time]`: Is the date from which the product starts. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/startDate](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/startDate)
- `status[string]`: Possible values for the status of the product. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/status](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/status)
- `terminationDate[date-time]`: Is the date when the product was terminated. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/terminationDate](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/terminationDate)
- `intent[uri]`: Intent Ref (if Intent already exists) or Value (if Intent be created or its details be presented). In TMF this is a IntentRefOrValue object; here the NGSI-LD id of the referenced Intent entity (urn:ngsi-ld:Intent:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/intent](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/intent)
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
Product:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Product:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Product
      description: NGSI-LD Entity type. It must be equal to 'Product'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Product'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Product:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    agreementItem:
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
        - agreementName:
            type: string
            description: Name of the related entity.
          agreementHref:
            type: string
            description: Reference of the related entity.
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
          agreementId:
            type: string
            description: Unique identifier of a related entity.
          agreementItemId:
            type: string
            description: Id of an item of a Agreement
      description: It's a Agreement item that has been executed previously.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/agreementItem
    billingAccount:
      type: string
      format: uri
      description: BillingAccount reference. A BillingAccount is a detailed description of a bill structure. In TMF this is a BillingAccountRef object; here the NGSI-LD id of the referenced BillingAccount entity (urn:ngsi-ld:BillingAccount:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/billingAccount
    creationDate:
      type: string
      format: date-time
      description: Date and time when the product was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/creationDate
    description:
      type: string
      description: Is the description of the product. It could be copied from the description of the Product Offering.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/description
    isBundle:
      type: boolean
      description: If true, the product is a ProductBundle which is an instantiation of a BundledProductOffering. If false, the product is a ProductComponent which is an instantiation of a SimpleProductOffering.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/isBundle
    isCustomerVisible:
      type: boolean
      description: If true, the product is visible by the customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/isCustomerVisible
    name:
      type: string
      description: Name of the product. It could be the same as the name of the product offering
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/name
    orderDate:
      type: string
      format: date-time
      description: Is the date when the product was ordered
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/orderDate
    productCharacteristic:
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
                  description: Unique identifier of the characteristic
                relationshipType:
                  type: string
                  description: The type of relationship
      description: Describes a given characteristic of an object or entity through a name/value pair.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productCharacteristic
    productOffering:
      type: string
      format: uri
      description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information. In TMF this is a ProductOfferingRef object; here the NGSI-LD id of the referenced ProductOffering entity (urn:ngsi-ld:ProductOffering:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productOffering
    productOrderItem:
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
        - orderItemAction:
            enum:
            - add
            - modify
            - delete
            - noChange
            type: string
            description: action to be performed on the entity managed by the item
          orderHref:
            type: string
            description: Reference of the related entity.
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
          role:
            type: string
            description: Role played by the Order
          orderId:
            type: string
            description: Unique identifier of a related Order.
          orderItemId:
            type: string
            description: Id of an item of a prduct order
      description: It's a Order item that has been executed previously.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productOrderItem
    product:
      type: array
      items:
        type: string
        format: uri
      description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Product entity and not the ProductRefOrValue class itself. In TMF this is an array of ProductRefOrValue objects; here the NGSI-LD ids of the referenced Product entities (urn:ngsi-ld:Product:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/product
    productPrice:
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
            description: Description of the Product price
          name:
            type: string
            description: Name of the Product price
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
            description: Used for recurring charge to indicate period (month, week, etc..).
          unitOfMeasure:
            type: string
            description: Unit of Measure if price depending on it (Gb, SMS volume, etc..)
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
          priceType:
            type: string
            description: indicate if the price is for recurrent or no-recurrent charge
      description: Description of price and discount awarded
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productPrice
    productRelationship:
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
        - id:
            type: string
            description: Id of the related product
          relationshipType:
            type: string
            description: Relationship type as relies on, bundles, etc...
      description: Used to describe relationship between product.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productRelationship
    productSerialNumber:
      type: string
      description: Is the serial number for the product. This is typically applicable to tangible products e.g. Broadband Router.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productSerialNumber
    productSpecification:
      type: string
      format: uri
      description: ProductSpecification reference. A product Specification represents entities that are orderable from the provider of the catalog. In TMF this is a ProductSpecificationRef object; here the NGSI-LD id of the referenced ProductSpecification entity (urn:ngsi-ld:ProductSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productSpecification
    productTerm:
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
            description: Description of the productTerm
          duration:
            type: object
            description: A time interval in a given unit of time
            properties:
              amount:
                type: integer
                description: Time interval (number of seconds, minutes, hours, etc.)
              units:
                type: string
                description: Unit of time (seconds, minutes, hours, etc.)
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
          name:
            type: string
            description: Name of the productTerm
            examples:
            - 12months commitment
      description: Description of a productTerm linked to this product. This represent a commitment with a duration
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/productTerm
    realizingResource:
      type: array
      items:
        type: string
        format: uri
      description: Resource reference, for when Resource is used by other entities. In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/realizingResource
    realizingService:
      type: array
      items:
        type: string
        format: uri
      description: Service reference, for when Service is used by other entities. In TMF this is an array of ServiceRef objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/realizingService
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
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/relatedParty
    place:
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
            type: string
          place:
            type: object
            description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Place entity and not the PlaceRefOrValue class itself
            anyOf:
            - allOf:
              - $ref: '#/$defs/Place'
              - id:
                  type: string
                  description: Unique identifier of the geographic location
                href:
                  type: string
                  description: An URI used to access to the geographic location resource
                '@type':
                  type: string
                  enum:
                  - GeoJsonPoint
                  - GeoJsonMultiPoint
                  - GeoJsonLineString
                  - GeoJsonMultiLineString
                  - GeoJsonPolygon
                  description: The name of the GeoJSON structure used in the geometry attribute
                bbox:
                  type: array
                  description: A bounding box array that contains the geometry. The axes order follows the axes order of the geometry
                  items: {}
            - allOf:
              - $ref: '#/$defs/Place'
              - code:
                  type: string
                  description: 'A code that may be used for some addressing schemes eg: [ANSI T1.253-1999]'
                creationDate:
                  type: string
                  format: date-time
                  description: Date and time when the GeographicSite was created
                description:
                  type: string
                  description: Text describing additional information regarding the site
                status:
                  type: string
                  description: The condition of the GeographicSite, such as planned, underConstruction, cancelled, active, inactive, former
                relatedParty:
                  type: array
                  items: {}
                externalIdentifier:
                  type: array
                  items: {}
                calendar:
                  type: array
                  items: {}
                place:
                  type: array
                  items: {}
                siteRelationship:
                  type: array
                  items: {}
            - allOf:
              - $ref: '#/$defs/Place'
              - city:
                  type: string
                  description: City that the address is in
                country:
                  type: string
                  description: Country that the address is in
                locality:
                  type: string
                  description: An area of defined or undefined boundaries within a local authority or other legislatively defined area, usually rural or semi rural in nature. [ANZLIC-STREET], or a suburb, a bounded locality within a city, town or shire principally of urban character [ANZLICSTREET]
                postcode:
                  type: string
                  description: descriptor for a postal delivery area, used to speed and simplify the delivery of mail (also know as zipcode)
                stateOrProvince:
                  type: string
                  description: the State or Province that the address is in
                streetName:
                  type: string
                  description: Name of the street or other street type
                streetNr:
                  type: string
                  description: Number identifying a specific property on a public street. It may be combined with streetNrLast for ranged addresses
                streetNrLast:
                  type: string
                  description: Last number in a range of street numbers allocated to a property
                streetNrLastSuffix:
                  type: string
                  description: Last street number suffix for a ranged address
                streetNrSuffix:
                  type: string
                  description: the first street number suffix
                streetSuffix:
                  type: string
                  description: A modifier denoting a relative direction
                streetType:
                  type: string
                  description: alley, avenue, boulevard, brae, crescent, drive, highway, lane, terrace, parade, place, tarn, way, wharf
                countryCode:
                  type: array
                  items: {}
                  description: Country codes are short alphabetic or numeric geographical codes (geocodes) developed to represent countries and dependent areas, for use in data processing and communications. Several different systems have been developed to do this. The term country code frequently refers to ISO 3166-1 alpha-2 or international dialing codes, the E.164 country calling codes.
                externalIdentifier:
                  type: array
                  items: {}
                geographicLocation:
                  $ref: '#/$defs/GeographicLocationRefOrValue'
                geographicSubAddress:
                  type: array
                  items: {}
                geographicAddressType:
                  type: string
                  description: Classification of the address, e.g., residential, industrial
            - type: object
              description: Place reference.
              allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/EntityRef'
      description: Entity reference. The polymorphic attributes @type, @schemaLocation & @referredType are related to the RelatedPlace entity and not the RelatedPlaceRefOrValue class itself
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/place
    startDate:
      type: string
      format: date-time
      description: Is the date from which the product starts
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/startDate
    status:
      enum:
      - created
      - pendingActive
      - cancelled
      - active
      - pendingTerminate
      - terminated
      - suspended
      - aborted
      type: string
      description: Possible values for the status of the product
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/status
    terminationDate:
      type: string
      format: date-time
      description: Is the date when the product was terminated
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/terminationDate
    intent:
      type: string
      format: uri
      description: Intent Ref (if Intent already exists) or Value (if Intent be created or its details be presented). In TMF this is a IntentRefOrValue object; here the NGSI-LD id of the referenced Intent entity (urn:ngsi-ld:Intent:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF637_ProductInventory/blob/v5.0.0/TMF637-ProductInventory-v5.0.0.oas.yaml#/components/schemas/Product/properties/intent
  type: object
  description: A product offering procured by a customer or other interested party playing a party role. A product is realized as one or more service(s) and / or resource(s). (TM Forum TMF637 ProductInventory 5.0.0, OpenAPI component Product; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.2
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Product/schema.json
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

#### Product NGSI-v2 key-values Example

Here is an example of a Product in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Product:g265-tf85",
  "type": "Product",
  "tmfId": "g265-tf85",
  "description": "This product is an Product Specification instance",
  "isBundle": false,
  "isCustomerVisible": false,
  "name": "Voice Over IP Basic instance",
  "creationDate": "2021-04-12T23:59:59.52Z",
  "status": "created",
  "tmfType": "Product",
  "productCharacteristic": [
    {
      "@type": "BooleanCharacteristic",
      "id": "Char1",
      "name": "FixedIP",
      "valueType": "boolean",
      "value": false
    },
    {
      "@type": "ObjectCharacteristic",
      "id": "Char5",
      "name": "FiberSpeed",
      "valueType": "object",
      "value": {
        "@type": "Speed",
        "volume": 90,
        "unit": "Mbps"
      }
    }
  ],
  "place": [
    {
      "role": "installationAddress",
      "place": {
        "id": "9912",
        "href": "https://host:port/geographicAddressManagement/v5/geographicAddress/9912",
        "@referredType": "GeographicAddress",
        "@type": "PlaceRef"
      },
      "@type": "RelatedPlaceRefOrValue"
    }
  ],
  "realizingService": [
    "urn:ngsi-ld:Service:5351"
  ],
  "productSpecification": "urn:ngsi-ld:ProductSpecification:PS-101",
  "relatedParty": [
    {
      "role": "User",
      "partyOrPartyRole": {
        "id": "45hj-999",
        "href": "https://host:port/partyManagement/v5/individual/45hj-999",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyOrPartyRole"
    }
  ],
  "realizingResource": [
    "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  ],
  "source": "Adapted from the example payload 'RetrieveProduct1_response' of the TMF637 ProductInventory 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids; realizingService/realizingResource point to the Service and Resource examples of TMF638/TMF639 (TMF uses service id 7854)."
}
```

</details>

#### Product NGSI-v2 normalized Example

Here is an example of a Product in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Product:g265-tf85",
  "type": "Product",
  "tmfId": {
    "type": "Text",
    "value": "g265-tf85"
  },
  "description": {
    "type": "Text",
    "value": "This product is an Product Specification instance"
  },
  "isBundle": {
    "type": "Boolean",
    "value": false
  },
  "isCustomerVisible": {
    "type": "Boolean",
    "value": false
  },
  "name": {
    "type": "Text",
    "value": "Voice Over IP Basic instance"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2021-04-12T23:59:59.52Z"
  },
  "status": {
    "type": "Text",
    "value": "created"
  },
  "tmfType": {
    "type": "Text",
    "value": "Product"
  },
  "productCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "BooleanCharacteristic",
        "id": "Char1",
        "name": "FixedIP",
        "valueType": "boolean",
        "value": false
      },
      {
        "@type": "ObjectCharacteristic",
        "id": "Char5",
        "name": "FiberSpeed",
        "valueType": "object",
        "value": {
          "@type": "Speed",
          "volume": 90,
          "unit": "Mbps"
        }
      }
    ]
  },
  "place": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "installationAddress",
        "place": {
          "id": "9912",
          "href": "https://host:port/geographicAddressManagement/v5/geographicAddress/9912",
          "@referredType": "GeographicAddress",
          "@type": "PlaceRef"
        },
        "@type": "RelatedPlaceRefOrValue"
      }
    ]
  },
  "realizingService": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Service:5351"
    ]
  },
  "productSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:ProductSpecification:PS-101"
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "User",
        "partyOrPartyRole": {
          "id": "45hj-999",
          "href": "https://host:port/partyManagement/v5/individual/45hj-999",
          "@type": "PartyRef",
          "@referredType": "Individual"
        },
        "@type": "RelatedPartyOrPartyRole"
      }
    ]
  },
  "realizingResource": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'RetrieveProduct1_response' of the TMF637 ProductInventory 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids; realizingService/realizingResource point to the Service and Resource examples of TMF638/TMF639 (TMF uses service id 7854)."
  }
}
```

</details>

#### Product NGSI-LD key-values Example

Here is an example of a Product in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Product:g265-tf85",
  "type": "Product",
  "tmfId": "g265-tf85",
  "description": "This product is an Product Specification instance",
  "isBundle": false,
  "isCustomerVisible": false,
  "name": "Voice Over IP Basic instance",
  "creationDate": "2021-04-12T23:59:59.52Z",
  "status": "created",
  "tmfType": "Product",
  "productCharacteristic": [
    {
      "@type": "BooleanCharacteristic",
      "id": "Char1",
      "name": "FixedIP",
      "valueType": "boolean",
      "value": false
    },
    {
      "@type": "ObjectCharacteristic",
      "id": "Char5",
      "name": "FiberSpeed",
      "valueType": "object",
      "value": {
        "@type": "Speed",
        "volume": 90,
        "unit": "Mbps"
      }
    }
  ],
  "place": [
    {
      "role": "installationAddress",
      "place": {
        "id": "9912",
        "href": "https://host:port/geographicAddressManagement/v5/geographicAddress/9912",
        "@referredType": "GeographicAddress",
        "@type": "PlaceRef"
      },
      "@type": "RelatedPlaceRefOrValue"
    }
  ],
  "realizingService": [
    "urn:ngsi-ld:Service:5351"
  ],
  "productSpecification": "urn:ngsi-ld:ProductSpecification:PS-101",
  "relatedParty": [
    {
      "role": "User",
      "partyOrPartyRole": {
        "id": "45hj-999",
        "href": "https://host:port/partyManagement/v5/individual/45hj-999",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyOrPartyRole"
    }
  ],
  "realizingResource": [
    "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  ],
  "source": "Adapted from the example payload 'RetrieveProduct1_response' of the TMF637 ProductInventory 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids; realizingService/realizingResource point to the Service and Resource examples of TMF638/TMF639 (TMF uses service id 7854).",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Product/context.jsonld"
  ]
}
```

</details>

#### Product NGSI-LD normalized Example

Here is an example of a Product in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Product:g265-tf85",
  "type": "Product",
  "tmfId": {
    "type": "Property",
    "value": "g265-tf85"
  },
  "description": {
    "type": "Property",
    "value": "This product is an Product Specification instance"
  },
  "isBundle": {
    "type": "Property",
    "value": false
  },
  "isCustomerVisible": {
    "type": "Property",
    "value": false
  },
  "name": {
    "type": "Property",
    "value": "Voice Over IP Basic instance"
  },
  "creationDate": {
    "type": "Property",
    "value": "2021-04-12T23:59:59.52Z"
  },
  "status": {
    "type": "Property",
    "value": "created"
  },
  "tmfType": {
    "type": "Property",
    "value": "Product"
  },
  "productCharacteristic": {
    "type": "Property",
    "value": [
      {
        "@type": "BooleanCharacteristic",
        "id": "Char1",
        "name": "FixedIP",
        "valueType": "boolean",
        "value": false
      },
      {
        "@type": "ObjectCharacteristic",
        "id": "Char5",
        "name": "FiberSpeed",
        "valueType": "object",
        "value": {
          "@type": "Speed",
          "volume": 90,
          "unit": "Mbps"
        }
      }
    ]
  },
  "place": {
    "type": "Property",
    "value": [
      {
        "role": "installationAddress",
        "place": {
          "id": "9912",
          "href": "https://host:port/geographicAddressManagement/v5/geographicAddress/9912",
          "@referredType": "GeographicAddress",
          "@type": "PlaceRef"
        },
        "@type": "RelatedPlaceRefOrValue"
      }
    ]
  },
  "realizingService": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Service:5351"
    ]
  },
  "productSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ProductSpecification:PS-101"
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "User",
        "partyOrPartyRole": {
          "id": "45hj-999",
          "href": "https://host:port/partyManagement/v5/individual/45hj-999",
          "@type": "PartyRef",
          "@referredType": "Individual"
        },
        "@type": "RelatedPartyOrPartyRole"
      }
    ]
  },
  "realizingResource": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'RetrieveProduct1_response' of the TMF637 ProductInventory 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids; realizingService/realizingResource point to the Service and Resource examples of TMF638/TMF639 (TMF uses service id 7854)."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Product/context.jsonld"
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

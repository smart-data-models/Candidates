<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: QueryProductOfferingQualification
=========================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **QueryProductOfferingQualification is used to perform a commercial eligibility. It allows client side to pass a list of criteria (search criteria to provide the context of the qualification) and in the response the seller send (if any) a list of product offering qualified. (TM Forum TMF679 Product Offering Qualification 5.0.0, OpenAPI component QueryProductOfferingQualification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:QueryProductOfferingQualification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'QueryProductOfferingQualification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'QueryProductOfferingQualification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/href](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:QueryProductOfferingQualification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/id](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/id)
- `channel[object]`: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/channel](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/channel)
- `description[string]`: Description of the QueryProductOfferingQualification. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/description](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/description)
- `effectiveQualificationDate[date-time]`: Effective date to QueryProductOfferingQualification completion. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/effectiveQualificationDate](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/effectiveQualificationDate)
- `expectedQualificationCompletionDate[date-time]`: Expected date rom the server to provide an answer for the query qualification request. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/expectedQualificationCompletionDate](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/expectedQualificationCompletionDate)
- `expirationDate[date-time]`: Date the qualification response expires. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/expirationDate](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/expirationDate)
- `note[array]`: Free form text associated with the qualification request. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/note](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/note)
- `qualifiedProductOfferingItem[array]`: Qualification item for a product or a category. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/qualifiedProductOfferingItem](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/qualifiedProductOfferingItem)
- `searchCriteria[object]`: . Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/searchCriteria.](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/searchCriteria.)
- `relatedParty[array]`: Party playing a role for this qualification (as requester for example). Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/relatedParty](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/relatedParty)
- `requestedQualificationCompletionDate[date-time]`: Deadline date when the requester expected a qualification answer. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/requestedQualificationCompletionDate](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/requestedQualificationCompletionDate)
- `state[string]`: Possible values for the state of a task. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/state](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/state)
- `creationDate[date-time]`: Date and time when the QueryProductOfferingQualification was created. Model: [https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/creationDate](https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/creationDate)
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
QueryProductOfferingQualification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:QueryProductOfferingQualification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - QueryProductOfferingQualification
      description: NGSI-LD Entity type. It must be equal to 'QueryProductOfferingQualification'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''QueryProductOfferingQualification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:QueryProductOfferingQualification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/id
    channel:
      type: object
      description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/channel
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
    description:
      type: string
      description: Description of the QueryProductOfferingQualification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/description
    effectiveQualificationDate:
      type: string
      format: date-time
      description: Effective date to QueryProductOfferingQualification completion
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/effectiveQualificationDate
    expectedQualificationCompletionDate:
      type: string
      format: date-time
      description: Expected date rom the server to provide an answer for the query qualification request
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/expectedQualificationCompletionDate
    expirationDate:
      type: string
      format: date-time
      description: Date the qualification response expires
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/expirationDate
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
      description: Free form text associated with the qualification request
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/note
    qualifiedProductOfferingItem:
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
        - qualificationItemRelationship:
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
                  description: Id of the related POQ item (must be in the same POQ)
                relationshipType:
                  type: string
                  description: Relationship type as relies on, bundles, etc...
          product:
            type: object
            description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Product entity and not the ProductRefOrValue class itself
            anyOf:
            - allOf:
              - $ref: '#/$defs/Entity'
              - agreementItem:
                  type: array
                  description: Collection of agreements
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
                  description: Collection of product characteristics
                  items: {}
                productOffering:
                  $ref: '#/$defs/ProductOfferingRef'
                productOrderItem:
                  type: array
                  description: Collection of product order items
                  items: {}
                product:
                  type: array
                  description: Collection of products
                  items: {}
                productPrice:
                  type: array
                  description: Collection of product prices
                  items: {}
                productRelationship:
                  type: array
                  description: Collection of product relationships
                  items: {}
                productSerialNumber:
                  type: string
                  description: Is the serial number for the product. This is typically applicable to tangible products e.g. Broadband Router.
                productSpecification:
                  $ref: '#/$defs/ProductSpecificationRef'
                productTerm:
                  type: array
                  description: Collection of product terms
                  items: {}
                realizingResource:
                  type: array
                  description: Collection of realizing resources
                  items: {}
                realizingService:
                  type: array
                  description: Collection of realizing services
                  items: {}
                relatedParty:
                  type: array
                  description: Collection of related parties
                  items: {}
                place:
                  type: array
                  description: Collection of places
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
              - $ref: '#/$defs/EntityRef'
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
          category:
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
              description: Reference to a category in the catalog.
              properties:
                version:
                  type: string
                  description: Version of the category
          promotion:
            type: object
            description: Promotion reference. Promotion Resource is used to provide the additional discount, voucher, bonus or gift to the customer who meets the pre-defined criteria. Using promotion, the enterprise is able to attract the users and encourage more consumption, especially continuous purchases.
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
          id:
            type: string
            description: Identifier of the ProductOfferingQualification item (generally it is a sequence number 01, 02, 03, ...)
      description: Qualification item for a product or a category
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/qualifiedProductOfferingItem
    searchCriteria:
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
      - qualificationItemRelationship:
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
                description: Id of the related POQ item (must be in the same POQ)
              relationshipType:
                type: string
                description: Relationship type as relies on, bundles, etc...
        product:
          type: object
          description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Product entity and not the ProductRefOrValue class itself
          anyOf:
          - allOf:
            - $ref: '#/$defs/Entity'
            - agreementItem:
                type: array
                description: Collection of agreements
                items:
                  $ref: '#/$defs/AgreementItemRef'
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
                description: Collection of product characteristics
                items:
                  $ref: '#/$defs/Characteristic'
              productOffering:
                $ref: '#/$defs/ProductOfferingRef'
              productOrderItem:
                type: array
                description: Collection of product order items
                items:
                  $ref: '#/$defs/RelatedOrderItem'
              product:
                type: array
                description: Collection of products
                items:
                  $ref: '#/$defs/ProductRefOrValue'
              productPrice:
                type: array
                description: Collection of product prices
                items:
                  $ref: '#/$defs/ProductPrice'
              productRelationship:
                type: array
                description: Collection of product relationships
                items:
                  $ref: '#/$defs/ProductRelationship'
              productSerialNumber:
                type: string
                description: Is the serial number for the product. This is typically applicable to tangible products e.g. Broadband Router.
              productSpecification:
                $ref: '#/$defs/ProductSpecificationRef'
              productTerm:
                type: array
                description: Collection of product terms
                items:
                  $ref: '#/$defs/ProductTerm'
              realizingResource:
                type: array
                description: Collection of realizing resources
                items:
                  $ref: '#/$defs/ResourceRef'
              realizingService:
                type: array
                description: Collection of realizing services
                items:
                  $ref: '#/$defs/ServiceRef'
              relatedParty:
                type: array
                description: Collection of related parties
                items:
                  $ref: '#/$defs/RelatedPartyOrPartyRole'
              place:
                type: array
                description: Collection of places
                items:
                  $ref: '#/$defs/RelatedPlaceRefOrValue'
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
            - $ref: '#/$defs/EntityRef'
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
        category:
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
            description: Reference to a category in the catalog.
            properties:
              version:
                type: string
                description: Version of the category
        promotion:
          type: object
          description: Promotion reference. Promotion Resource is used to provide the additional discount, voucher, bonus or gift to the customer who meets the pre-defined criteria. Using promotion, the enterprise is able to attract the users and encourage more consumption, especially continuous purchases.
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
        id:
          type: string
          description: Identifier of the ProductOfferingQualification item (generally it is a sequence number 01, 02, 03, ...)
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/searchCriteria.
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
                  description: Collection of accounts
                  items: {}
                agreement:
                  type: array
                  description: Collection of agreements
                  items: {}
                contactMedium:
                  type: array
                  description: Collection of contact mediums
                  items: {}
                paymentMethod:
                  type: array
                  description: Collection of payment methods
                  items: {}
                creditProfile:
                  type: array
                  description: Collection of credit profiles
                  items: {}
                relatedParty:
                  type: array
                  description: Collection of related parties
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
      description: Party playing a role for this qualification (as requester for example)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/relatedParty
    requestedQualificationCompletionDate:
      type: string
      format: date-time
      description: Deadline date when the requester expected a qualification answer
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/requestedQualificationCompletionDate
    state:
      enum:
      - acknowledged
      - rejected
      - inProgress
      - cancelled
      - done
      - terminatedWithError
      type: string
      description: Possible values for the state of a task
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/state
    creationDate:
      type: string
      format: date-time
      description: Date and time when the QueryProductOfferingQualification was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF679_ProductOfferingQualification/blob/v5.0.0/TMF679-Product_Offering_Qualification-v5.0.0.oas.yaml#/components/schemas/QueryProductOfferingQualification/properties/creationDate
  type: object
  description: QueryProductOfferingQualification is used to perform a commercial eligibility. It allows client side to pass a list of criteria (search criteria to provide the context of the qualification) and in the response the seller send (if any) a list of product offering qualified. (TM Forum TMF679 Product Offering Qualification 5.0.0, OpenAPI component QueryProductOfferingQualification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/QueryProductOfferingQualification/schema.json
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

#### QueryProductOfferingQualification NGSI-v2 key-values Example

Here is an example of a QueryProductOfferingQualification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QueryProductOfferingQualification:14",
  "type": "QueryProductOfferingQualification",
  "tmfId": "14",
  "tmfType": "QueryProductOfferingQualification",
  "description": "Example for an inProgress QueryProductOfferingQualification resource",
  "expectedQualificationCompletionDate": "2021-09-06T15:51:12.570Z",
  "qualifiedProductOfferingItem": [
    {
      "@type": "QueryProductOfferingQualificationItem",
      "product": {
        "id": "1",
        "@type": "Product",
        "productSpecification": {
          "id": "dfg-56d",
          "href": "https://host:port/productCatalogManagement/v5/productSpecification/dfg-56d",
          "version": "v2",
          "name": "UNI specification"
        },
        "productCharacteristic": [
          {
            "@type": "ObjectCharacteristic",
            "id": "UNI_Characteristic",
            "name": "UNI order configuration",
            "valueType": "UNISpec JSON descriptor",
            "value": {
              "@valueSchemaLocation": "https://github.com/..UNISpec.json",
              "@type": "UNIJsonSpecification",
              "physicalLayer": "100BASE-T",
              "synchronousModeEnabled": true,
              "numberOfLinks": 1,
              "tokenShareEnabled": true,
              "uniResiliency": "NONE",
              "maxServiceFrameSize": 1256
            }
          }
        ],
        "place": [
          {
            "role": "INSTALL_LOCATION",
            "place": {
              "streetType": "rue",
              "streetName": "Pellisier",
              "streetNr": "14",
              "city": "Paris",
              "postcode": "75004",
              "country": "France",
              "@type": "GeographicAddress"
            },
            "@type": "RelatedPlaceRefOrValue"
          }
        ]
      }
    }
  ],
  "relatedParty": [
    {
      "role": "requester",
      "partyOrPartyRole": {
        "id": "45hj-999",
        "href": "https://host:port/partyManagement/v5/individual/45hj-999",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyOrPartyRole"
    }
  ],
  "requestedQualificationCompletionDate": "2021-09-06T15:51:12.570Z",
  "state": "inProgress",
  "creationDate": "2021-08-31T15:51:12.570Z",
  "source": "Adapted from the example payload 'QueryProductOfferingQualification_partialupdate_example_application_json_response' of the TMF679 Product Offering Qualification 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### QueryProductOfferingQualification NGSI-v2 normalized Example

Here is an example of a QueryProductOfferingQualification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QueryProductOfferingQualification:14",
  "type": "QueryProductOfferingQualification",
  "tmfId": {
    "type": "Text",
    "value": "14"
  },
  "tmfType": {
    "type": "Text",
    "value": "QueryProductOfferingQualification"
  },
  "description": {
    "type": "Text",
    "value": "Example for an inProgress QueryProductOfferingQualification resource"
  },
  "expectedQualificationCompletionDate": {
    "type": "DateTime",
    "value": "2021-09-06T15:51:12.570Z"
  },
  "qualifiedProductOfferingItem": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "QueryProductOfferingQualificationItem",
        "product": {
          "id": "1",
          "@type": "Product",
          "productSpecification": {
            "id": "dfg-56d",
            "href": "https://host:port/productCatalogManagement/v5/productSpecification/dfg-56d",
            "version": "v2",
            "name": "UNI specification"
          },
          "productCharacteristic": [
            {
              "@type": "ObjectCharacteristic",
              "id": "UNI_Characteristic",
              "name": "UNI order configuration",
              "valueType": "UNISpec JSON descriptor",
              "value": {
                "@valueSchemaLocation": "https://github.com/..UNISpec.json",
                "@type": "UNIJsonSpecification",
                "physicalLayer": "100BASE-T",
                "synchronousModeEnabled": true,
                "numberOfLinks": 1,
                "tokenShareEnabled": true,
                "uniResiliency": "NONE",
                "maxServiceFrameSize": 1256
              }
            }
          ],
          "place": [
            {
              "role": "INSTALL_LOCATION",
              "place": {
                "streetType": "rue",
                "streetName": "Pellisier",
                "streetNr": "14",
                "city": "Paris",
                "postcode": "75004",
                "country": "France",
                "@type": "GeographicAddress"
              },
              "@type": "RelatedPlaceRefOrValue"
            }
          ]
        }
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "requester",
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
  "requestedQualificationCompletionDate": {
    "type": "DateTime",
    "value": "2021-09-06T15:51:12.570Z"
  },
  "state": {
    "type": "Text",
    "value": "inProgress"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2021-08-31T15:51:12.570Z"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'QueryProductOfferingQualification_partialupdate_example_application_json_response' of the TMF679 Product Offering Qualification 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### QueryProductOfferingQualification NGSI-LD key-values Example

Here is an example of a QueryProductOfferingQualification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QueryProductOfferingQualification:14",
  "type": "QueryProductOfferingQualification",
  "tmfId": "14",
  "tmfType": "QueryProductOfferingQualification",
  "description": "Example for an inProgress QueryProductOfferingQualification resource",
  "expectedQualificationCompletionDate": "2021-09-06T15:51:12.570Z",
  "qualifiedProductOfferingItem": [
    {
      "@type": "QueryProductOfferingQualificationItem",
      "product": {
        "id": "1",
        "@type": "Product",
        "productSpecification": {
          "id": "dfg-56d",
          "href": "https://host:port/productCatalogManagement/v5/productSpecification/dfg-56d",
          "version": "v2",
          "name": "UNI specification"
        },
        "productCharacteristic": [
          {
            "@type": "ObjectCharacteristic",
            "id": "UNI_Characteristic",
            "name": "UNI order configuration",
            "valueType": "UNISpec JSON descriptor",
            "value": {
              "@valueSchemaLocation": "https://github.com/..UNISpec.json",
              "@type": "UNIJsonSpecification",
              "physicalLayer": "100BASE-T",
              "synchronousModeEnabled": true,
              "numberOfLinks": 1,
              "tokenShareEnabled": true,
              "uniResiliency": "NONE",
              "maxServiceFrameSize": 1256
            }
          }
        ],
        "place": [
          {
            "role": "INSTALL_LOCATION",
            "place": {
              "streetType": "rue",
              "streetName": "Pellisier",
              "streetNr": "14",
              "city": "Paris",
              "postcode": "75004",
              "country": "France",
              "@type": "GeographicAddress"
            },
            "@type": "RelatedPlaceRefOrValue"
          }
        ]
      }
    }
  ],
  "relatedParty": [
    {
      "role": "requester",
      "partyOrPartyRole": {
        "id": "45hj-999",
        "href": "https://host:port/partyManagement/v5/individual/45hj-999",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyOrPartyRole"
    }
  ],
  "requestedQualificationCompletionDate": "2021-09-06T15:51:12.570Z",
  "state": "inProgress",
  "creationDate": "2021-08-31T15:51:12.570Z",
  "source": "Adapted from the example payload 'QueryProductOfferingQualification_partialupdate_example_application_json_response' of the TMF679 Product Offering Qualification 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/QueryProductOfferingQualification/context.jsonld"
  ]
}
```

</details>

#### QueryProductOfferingQualification NGSI-LD normalized Example

Here is an example of a QueryProductOfferingQualification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QueryProductOfferingQualification:14",
  "type": "QueryProductOfferingQualification",
  "tmfId": {
    "type": "Property",
    "value": "14"
  },
  "tmfType": {
    "type": "Property",
    "value": "QueryProductOfferingQualification"
  },
  "description": {
    "type": "Property",
    "value": "Example for an inProgress QueryProductOfferingQualification resource"
  },
  "expectedQualificationCompletionDate": {
    "type": "Property",
    "value": "2021-09-06T15:51:12.570Z"
  },
  "qualifiedProductOfferingItem": {
    "type": "Property",
    "value": [
      {
        "@type": "QueryProductOfferingQualificationItem",
        "product": {
          "id": "1",
          "@type": "Product",
          "productSpecification": {
            "id": "dfg-56d",
            "href": "https://host:port/productCatalogManagement/v5/productSpecification/dfg-56d",
            "version": "v2",
            "name": "UNI specification"
          },
          "productCharacteristic": [
            {
              "@type": "ObjectCharacteristic",
              "id": "UNI_Characteristic",
              "name": "UNI order configuration",
              "valueType": "UNISpec JSON descriptor",
              "value": {
                "@valueSchemaLocation": "https://github.com/..UNISpec.json",
                "@type": "UNIJsonSpecification",
                "physicalLayer": "100BASE-T",
                "synchronousModeEnabled": true,
                "numberOfLinks": 1,
                "tokenShareEnabled": true,
                "uniResiliency": "NONE",
                "maxServiceFrameSize": 1256
              }
            }
          ],
          "place": [
            {
              "role": "INSTALL_LOCATION",
              "place": {
                "streetType": "rue",
                "streetName": "Pellisier",
                "streetNr": "14",
                "city": "Paris",
                "postcode": "75004",
                "country": "France",
                "@type": "GeographicAddress"
              },
              "@type": "RelatedPlaceRefOrValue"
            }
          ]
        }
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "requester",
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
  "requestedQualificationCompletionDate": {
    "type": "Property",
    "value": "2021-09-06T15:51:12.570Z"
  },
  "state": {
    "type": "Property",
    "value": "inProgress"
  },
  "creationDate": {
    "type": "Property",
    "value": "2021-08-31T15:51:12.570Z"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'QueryProductOfferingQualification_partialupdate_example_application_json_response' of the TMF679 Product Offering Qualification 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/QueryProductOfferingQualification/context.jsonld"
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

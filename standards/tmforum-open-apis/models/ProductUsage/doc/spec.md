<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ProductUsage
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An occurrence of usage on a product, typically derived from one or various service usages. (TM Forum TMF635 Product Usage Management 5.0.0, OpenAPI component ProductUsage; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ProductUsage:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ProductUsage'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ProductUsage' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductUsage:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `creationDate[date-time]`: Creation date of the product usage. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/creationDate](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/creationDate)
- `lastUpdate[date-time]`: The date and time that the product usage was last updated. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/lastUpdate](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/lastUpdate)
- `status[string]`: Possible values for the status of the Product Usage. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/status](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/status)
- `usageType[string]`: This attribute can be used to precise the type of usage, for instance in the case 1 single ProductUsageSpecification manages different types of usages. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/usageType](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/usageType)
- `usageCharacteristic[array]`: Characteristics of product usage. Each characteristic should correspond to a characteristic specification described in the corresponding product usage specification. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/usageCharacteristic](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/usageCharacteristic)
- `serviceUsage[array]`: The service usage(s) that participated in the creation of this product usage. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/serviceUsage](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/serviceUsage)
- `relatedParty[array]`: Parties related to the product usage. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/relatedParty](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/relatedParty)
- `usageProductPrice[array]`: Price assigned to the product usage when product usage is rated. The price should be valued without applied taxes (dutyFreeAmount), that permits to avoid loss of precision. Better precision is reached by applying taxes on the total dutyFreeAmount of several Product Usage Price. Note that in this API the recurringChargePeriod attribute is not applicable. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/usageProductPrice](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/usageProductPrice)
- `product[uri]`: A Product reference. In TMF this is a ProductRef object; here the NGSI-LD id of the referenced Product entity (urn:ngsi-ld:Product:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/product](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/product)
- `usageSpecification[uri]`: ProductUsageSpecification reference. ProductUsageSpecification is a detailed description of a product usage event that are of interest to the business and can have charges applied to it. It is comprised of characteristics, which define all attributes known for a particular type of usage. In TMF this is a ProductUsageSpecificationRef object; here the NGSI-LD id of the referenced ProductUsageSpecification entity (urn:ngsi-ld:ProductUsageSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/usageSpecification](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/usageSpecification)
- `externalIdentifier[array]`: A list of external identifiers associated with this product usage. Model: [https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/externalIdentifier](https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/externalIdentifier)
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
ProductUsage:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ProductUsage:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ProductUsage
      description: NGSI-LD Entity type. It must be equal to 'ProductUsage'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ProductUsage'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductUsage:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    creationDate:
      type: string
      format: date-time
      description: Creation date of the product usage.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/creationDate
    lastUpdate:
      type: string
      format: date-time
      description: The date and time that the product usage was last updated
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/lastUpdate
    status:
      enum:
      - initialized
      - rejected
      - validated
      - rated
      - corrected
      - superseded
      - notRated
      - failed
      type: string
      description: Possible values for the status of the Product Usage.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/status
    usageType:
      type: string
      description: This attribute can be used to precise the type of usage, for instance in the case 1 single ProductUsageSpecification manages different types of usages.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/usageType
    usageCharacteristic:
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
            description: Collection of characteristic relationships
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
      description: Characteristics of product usage. Each characteristic should correspond to a characteristic specification described in the corresponding product usage specification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/usageCharacteristic
    serviceUsage:
      type: array
      items:
        allOf:
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
          x-ngsi:
            type: Property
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
          - href:
              type: string
              description: Hyperlink reference
            id:
              type: string
              description: unique identifier
        - name:
            type: string
            description: The name of the usage
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: The service usage(s) that participated in the creation of this product usage.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/serviceUsage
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
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - '@type':
                  type: string
                  enum:
                  - PartyRef
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - '@type':
                  type: string
                  enum:
                  - PartyRoleRef
                partyId:
                  type: string
                  description: The identifier of the engaged party that is linked to the PartyRole object.
                partyName:
                  type: string
                  description: The name of the engaged party that is linked to the PartyRole object.
      description: Parties related to the product usage
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/relatedParty
    usageProductPrice:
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
            description: Collection of price changes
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
      description: Price assigned to the product usage when product usage is rated. The price should be valued without applied taxes (dutyFreeAmount), that permits to avoid loss of precision. Better precision is reached by applying taxes on the total dutyFreeAmount of several Product Usage Price. Note that in this API the recurringChargePeriod attribute is not applicable.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/usageProductPrice
    product:
      type: string
      format: uri
      description: A Product reference. In TMF this is a ProductRef object; here the NGSI-LD id of the referenced Product entity (urn:ngsi-ld:Product:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/product
    usageSpecification:
      type: string
      format: uri
      description: ProductUsageSpecification reference. ProductUsageSpecification is a detailed description of a product usage event that are of interest to the business and can have charges applied to it. It is comprised of characteristics, which define all attributes known for a particular type of usage. In TMF this is a ProductUsageSpecificationRef object; here the NGSI-LD id of the referenced ProductUsageSpecification entity (urn:ngsi-ld:ProductUsageSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/usageSpecification
    externalIdentifier:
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
        - owner:
            type: string
            description: Name of the external system that owns the entity.
            examples:
            - MagentoCommerce
          externalIdentifierType:
            type: string
            description: Type of the identification, typically would be the type of the entity within the external system
            examples:
            - ProductOrder
          id:
            type: string
            description: identification of the entity within the external system.
      description: A list of external identifiers associated with this product usage
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF635_UsageManagement/blob/v5.0.0/TMF635-Product_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ProductUsage/properties/externalIdentifier
  type: object
  description: An occurrence of usage on a product, typically derived from one or various service usages. (TM Forum TMF635 Product Usage Management 5.0.0, OpenAPI component ProductUsage; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductUsage/schema.json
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

#### ProductUsage NGSI-v2 key-values Example

Here is an example of a ProductUsage in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductUsage:83c780b5-517c-4e28-9924-625e3fc7b341",
  "type": "ProductUsage",
  "tmfType": "ProductUsage",
  "tmfId": "83c780b5-517c-4e28-9924-625e3fc7b341",
  "creationDate": "2023-09-11T14:35:05Z",
  "lastUpdate": "2023-09-11T14:38:00Z",
  "status": "rated",
  "usageType": "InternationalVoice",
  "usageCharacteristic": [
    {
      "@type": "StringCharacteristic",
      "name": "originatingCountryCode",
      "value": "FR"
    },
    {
      "@type": "StringCharacteristic",
      "name": "destinationCountryCode",
      "value": "GB"
    },
    {
      "@type": "StringCharacteristic",
      "name": "destinationPhoneNumber",
      "value": "+447700900456"
    },
    {
      "@type": "StringCharacteristic",
      "name": "originatingPhoneNumber",
      "value": "+33199001234"
    },
    {
      "@type": "StringCharacteristic",
      "name": "callType",
      "value": "outgoing"
    },
    {
      "@type": "IntegerCharacteristic",
      "name": "duration",
      "value": 300
    },
    {
      "@type": "StringCharacteristic",
      "name": "startDateTime",
      "valueType": "date-time",
      "value": "2023-09-11T14:30:00Z"
    },
    {
      "@type": "StringCharacteristic",
      "name": "endDateTime",
      "valueType": "date-time",
      "value": "2023-09-11T14:35:00Z"
    },
    {
      "@type": "StringCharacteristic",
      "name": "callStatus",
      "value": "completed"
    }
  ],
  "usageProductPrice": [
    {
      "@type": "ProductPrice",
      "price": {
        "@type": "Price",
        "dutyFreeAmount": {
          "unit": "EUR",
          "value": 2.5
        },
        "taxRate": 20
      },
      "productOfferingPrice": {
        "@type": "ProductOfferingPriceRef",
        "@referredType": "ProductOfferingPrice",
        "href": "https://mycsp.com/tmf-api/productCatalogManagement/v5/productOffering/419ce511-dbb9-4753-8155-3391b9998cd7",
        "id": "419ce511-dbb9-4753-8155-3391b9998cd7"
      },
      "priceType": "usage"
    }
  ],
  "serviceUsage": [
    {
      "@type": "ServiceUsageRef",
      "@referredType": "ServiceUsage",
      "href": "https://mycsp.com/tmf-api/serviceUsageManagement/v5/serviceUsage/472999bf-1aeb-48e6-b954-1303c2c7939b",
      "id": "472999bf-1aeb-48e6-b954-1303c2c7939b"
    }
  ],
  "product": "urn:ngsi-ld:Product:05c89397-6984-4c8e-9030-7cf092754f18",
  "usageSpecification": "urn:ngsi-ld:ProductUsageSpecification:c2d6642b-59be-4cd1-800d-f3920dd4bc7f",
  "source": "Adapted from the example payload 'Product_Usage_retrieve_example_response' of the TMF635 Product Usage Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ProductUsage NGSI-v2 normalized Example

Here is an example of a ProductUsage in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductUsage:83c780b5-517c-4e28-9924-625e3fc7b341",
  "type": "ProductUsage",
  "tmfType": {
    "type": "Text",
    "value": "ProductUsage"
  },
  "tmfId": {
    "type": "Text",
    "value": "83c780b5-517c-4e28-9924-625e3fc7b341"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2023-09-11T14:35:05Z"
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2023-09-11T14:38:00Z"
  },
  "status": {
    "type": "Text",
    "value": "rated"
  },
  "usageType": {
    "type": "Text",
    "value": "InternationalVoice"
  },
  "usageCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "StringCharacteristic",
        "name": "originatingCountryCode",
        "value": "FR"
      },
      {
        "@type": "StringCharacteristic",
        "name": "destinationCountryCode",
        "value": "GB"
      },
      {
        "@type": "StringCharacteristic",
        "name": "destinationPhoneNumber",
        "value": "+447700900456"
      },
      {
        "@type": "StringCharacteristic",
        "name": "originatingPhoneNumber",
        "value": "+33199001234"
      },
      {
        "@type": "StringCharacteristic",
        "name": "callType",
        "value": "outgoing"
      },
      {
        "@type": "IntegerCharacteristic",
        "name": "duration",
        "value": 300
      },
      {
        "@type": "StringCharacteristic",
        "name": "startDateTime",
        "valueType": "date-time",
        "value": "2023-09-11T14:30:00Z"
      },
      {
        "@type": "StringCharacteristic",
        "name": "endDateTime",
        "valueType": "date-time",
        "value": "2023-09-11T14:35:00Z"
      },
      {
        "@type": "StringCharacteristic",
        "name": "callStatus",
        "value": "completed"
      }
    ]
  },
  "usageProductPrice": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "ProductPrice",
        "price": {
          "@type": "Price",
          "dutyFreeAmount": {
            "unit": "EUR",
            "value": 2.5
          },
          "taxRate": 20
        },
        "productOfferingPrice": {
          "@type": "ProductOfferingPriceRef",
          "@referredType": "ProductOfferingPrice",
          "href": "https://mycsp.com/tmf-api/productCatalogManagement/v5/productOffering/419ce511-dbb9-4753-8155-3391b9998cd7",
          "id": "419ce511-dbb9-4753-8155-3391b9998cd7"
        },
        "priceType": "usage"
      }
    ]
  },
  "serviceUsage": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "ServiceUsageRef",
        "@referredType": "ServiceUsage",
        "href": "https://mycsp.com/tmf-api/serviceUsageManagement/v5/serviceUsage/472999bf-1aeb-48e6-b954-1303c2c7939b",
        "id": "472999bf-1aeb-48e6-b954-1303c2c7939b"
      }
    ]
  },
  "product": {
    "type": "URL",
    "value": "urn:ngsi-ld:Product:05c89397-6984-4c8e-9030-7cf092754f18"
  },
  "usageSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:ProductUsageSpecification:c2d6642b-59be-4cd1-800d-f3920dd4bc7f"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Product_Usage_retrieve_example_response' of the TMF635 Product Usage Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ProductUsage NGSI-LD key-values Example

Here is an example of a ProductUsage in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductUsage:83c780b5-517c-4e28-9924-625e3fc7b341",
  "type": "ProductUsage",
  "tmfType": "ProductUsage",
  "tmfId": "83c780b5-517c-4e28-9924-625e3fc7b341",
  "creationDate": "2023-09-11T14:35:05Z",
  "lastUpdate": "2023-09-11T14:38:00Z",
  "status": "rated",
  "usageType": "InternationalVoice",
  "usageCharacteristic": [
    {
      "@type": "StringCharacteristic",
      "name": "originatingCountryCode",
      "value": "FR"
    },
    {
      "@type": "StringCharacteristic",
      "name": "destinationCountryCode",
      "value": "GB"
    },
    {
      "@type": "StringCharacteristic",
      "name": "destinationPhoneNumber",
      "value": "+447700900456"
    },
    {
      "@type": "StringCharacteristic",
      "name": "originatingPhoneNumber",
      "value": "+33199001234"
    },
    {
      "@type": "StringCharacteristic",
      "name": "callType",
      "value": "outgoing"
    },
    {
      "@type": "IntegerCharacteristic",
      "name": "duration",
      "value": 300
    },
    {
      "@type": "StringCharacteristic",
      "name": "startDateTime",
      "valueType": "date-time",
      "value": "2023-09-11T14:30:00Z"
    },
    {
      "@type": "StringCharacteristic",
      "name": "endDateTime",
      "valueType": "date-time",
      "value": "2023-09-11T14:35:00Z"
    },
    {
      "@type": "StringCharacteristic",
      "name": "callStatus",
      "value": "completed"
    }
  ],
  "usageProductPrice": [
    {
      "@type": "ProductPrice",
      "price": {
        "@type": "Price",
        "dutyFreeAmount": {
          "unit": "EUR",
          "value": 2.5
        },
        "taxRate": 20
      },
      "productOfferingPrice": {
        "@type": "ProductOfferingPriceRef",
        "@referredType": "ProductOfferingPrice",
        "href": "https://mycsp.com/tmf-api/productCatalogManagement/v5/productOffering/419ce511-dbb9-4753-8155-3391b9998cd7",
        "id": "419ce511-dbb9-4753-8155-3391b9998cd7"
      },
      "priceType": "usage"
    }
  ],
  "serviceUsage": [
    {
      "@type": "ServiceUsageRef",
      "@referredType": "ServiceUsage",
      "href": "https://mycsp.com/tmf-api/serviceUsageManagement/v5/serviceUsage/472999bf-1aeb-48e6-b954-1303c2c7939b",
      "id": "472999bf-1aeb-48e6-b954-1303c2c7939b"
    }
  ],
  "product": "urn:ngsi-ld:Product:05c89397-6984-4c8e-9030-7cf092754f18",
  "usageSpecification": "urn:ngsi-ld:ProductUsageSpecification:c2d6642b-59be-4cd1-800d-f3920dd4bc7f",
  "source": "Adapted from the example payload 'Product_Usage_retrieve_example_response' of the TMF635 Product Usage Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductUsage/context.jsonld"
  ]
}
```

</details>

#### ProductUsage NGSI-LD normalized Example

Here is an example of a ProductUsage in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductUsage:83c780b5-517c-4e28-9924-625e3fc7b341",
  "type": "ProductUsage",
  "tmfType": {
    "type": "Property",
    "value": "ProductUsage"
  },
  "tmfId": {
    "type": "Property",
    "value": "83c780b5-517c-4e28-9924-625e3fc7b341"
  },
  "creationDate": {
    "type": "Property",
    "value": "2023-09-11T14:35:05Z"
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2023-09-11T14:38:00Z"
  },
  "status": {
    "type": "Property",
    "value": "rated"
  },
  "usageType": {
    "type": "Property",
    "value": "InternationalVoice"
  },
  "usageCharacteristic": {
    "type": "Property",
    "value": [
      {
        "@type": "StringCharacteristic",
        "name": "originatingCountryCode",
        "value": "FR"
      },
      {
        "@type": "StringCharacteristic",
        "name": "destinationCountryCode",
        "value": "GB"
      },
      {
        "@type": "StringCharacteristic",
        "name": "destinationPhoneNumber",
        "value": "+447700900456"
      },
      {
        "@type": "StringCharacteristic",
        "name": "originatingPhoneNumber",
        "value": "+33199001234"
      },
      {
        "@type": "StringCharacteristic",
        "name": "callType",
        "value": "outgoing"
      },
      {
        "@type": "IntegerCharacteristic",
        "name": "duration",
        "value": 300
      },
      {
        "@type": "StringCharacteristic",
        "name": "startDateTime",
        "valueType": "date-time",
        "value": "2023-09-11T14:30:00Z"
      },
      {
        "@type": "StringCharacteristic",
        "name": "endDateTime",
        "valueType": "date-time",
        "value": "2023-09-11T14:35:00Z"
      },
      {
        "@type": "StringCharacteristic",
        "name": "callStatus",
        "value": "completed"
      }
    ]
  },
  "usageProductPrice": {
    "type": "Property",
    "value": [
      {
        "@type": "ProductPrice",
        "price": {
          "@type": "Price",
          "dutyFreeAmount": {
            "unit": "EUR",
            "value": 2.5
          },
          "taxRate": 20
        },
        "productOfferingPrice": {
          "@type": "ProductOfferingPriceRef",
          "@referredType": "ProductOfferingPrice",
          "href": "https://mycsp.com/tmf-api/productCatalogManagement/v5/productOffering/419ce511-dbb9-4753-8155-3391b9998cd7",
          "id": "419ce511-dbb9-4753-8155-3391b9998cd7"
        },
        "priceType": "usage"
      }
    ]
  },
  "serviceUsage": {
    "type": "Property",
    "value": [
      {
        "@type": "ServiceUsageRef",
        "@referredType": "ServiceUsage",
        "href": "https://mycsp.com/tmf-api/serviceUsageManagement/v5/serviceUsage/472999bf-1aeb-48e6-b954-1303c2c7939b",
        "id": "472999bf-1aeb-48e6-b954-1303c2c7939b"
      }
    ]
  },
  "product": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Product:05c89397-6984-4c8e-9030-7cf092754f18"
  },
  "usageSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ProductUsageSpecification:c2d6642b-59be-4cd1-800d-f3920dd4bc7f"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Product_Usage_retrieve_example_response' of the TMF635 Product Usage Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductUsage/context.jsonld"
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

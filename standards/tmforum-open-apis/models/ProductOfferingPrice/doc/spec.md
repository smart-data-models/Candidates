<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ProductOfferingPrice
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Is based on both the basic cost to develop and produce products and the enterprises policy on revenue targets. This price may be further revised through discounting (a Product Offering Price that reflects an alteration). The price, applied for a productOffering may also be influenced by the productOfferingTerm, the customer selected, eg: a productOffering can be offered with multiple terms, like commitment periods for the contract. The price may be influenced by this productOfferingTerm. A productOffering may be cheaper with a 24 month commitment than with a 12 month commitment. (TM Forum TMF620 Product Catalog Management 5.0.0, OpenAPI component ProductOfferingPrice; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ProductOfferingPrice:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ProductOfferingPrice'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ProductOfferingPrice' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductOfferingPrice:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Description of the productOfferingPrice. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/description](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/description)
- `version[string]`: ProductOfferingPrice version. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/version](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/version)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/validFor](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `unitOfMeasure[object]`: An amount in a given unit. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/unitOfMeasure](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/unitOfMeasure)
  - `amount[float]`: Numeric value in a given unit
  - `units[string]`: Unit
- `recurringChargePeriodType[string]`: The period to repeat the application of the price Could be month, week. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/recurringChargePeriodType](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/recurringChargePeriodType)
- `recurringChargePeriodLength[integer]`: the period of the recurring charge: 1, 2, ... .It sets to zero if it is not applicable. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/recurringChargePeriodLength](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/recurringChargePeriodLength)
- `isBundle[boolean]`: A flag indicating if this ProductOfferingPrice is composite (bundle) or not. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/isBundle](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/isBundle)
- `price[object]`: A base / value business entity used to represent money. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/price](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/price)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
- `percentage[float]`: Percentage to apply if this Product Offering Price is an Alteration (such as a Discount). Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/percentage](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/percentage)
- `bundledPopRelationship[array]`: this object represents a bundle relationship from a bundle product offering price (parent) to a simple product offering price (child). A simple product offering price may participate in more than one bundle relationship. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/bundledPopRelationship](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/bundledPopRelationship)
- `popRelationship[array]`: Product Offering Prices related to this Product Offering Price, for example a price alteration such as allowance or discount. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/popRelationship](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/popRelationship)
- `prodSpecCharValueUse[array]`: A use of the ProductSpecificationCharacteristicValue by a ProductOfferingPrice to which additional properties (attributes) apply or override the properties of similar properties contained in ProductSpecificationCharacteristicValue. It should be noted that characteristics which their value(s) addressed by this object must exist in corresponding product specification. The available characteristic values for a ProductSpecificationCharacteristic in a Product specification can be modified at the ProductOffering and ProcuctOfferingPrice level. The list of values in ProductSpecificationCharacteristicValueUse is a strict subset of the list of values as defined in the corresponding product specification characteristics. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/prodSpecCharValueUse](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/prodSpecCharValueUse)
- `productOfferingTerm[array]`: A list of conditions under which a ProductOfferingPrice is made available to Customers. For instance, a Product Offering Price can be offered with multiple commitment periods. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/productOfferingTerm](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/productOfferingTerm)
- `place[array]`: Place defines the places where the products are sold or delivered. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/place](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/place)
- `policy[array]`: The Policy resource represents a policy/rule applied to ProductOfferingPrice. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/policy](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/policy)
- `pricingLogicAlgorithm[array]`: The PricingLogicAlgorithm entity represents an instantiation of an interface specification to external rating function (without a modeled behavior in SID). Some of the parameters of the interface definition may be already set (such as price per unit) and some may be gathered during the rating process from the event (such as call duration) or from ProductCharacteristicValues (such as assigned bandwidth). Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/pricingLogicAlgorithm](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/pricingLogicAlgorithm)
- `tax[array]`: An amount of money levied on the price of a Product by a legislative body. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/tax](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/tax)
- `name[string]`: Name of the productOfferingPrice. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/name](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/name)
- `priceType[string]`: A category that describes the price, such as recurring, discount, allowance, penalty, and so forth. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/priceType](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/priceType)
- `lastUpdate[date-time]`: the last update time of this ProductOfferingPrice. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/lastUpdate](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/lastUpdate)
- `lifecycleStatus[string]`: the lifecycle status of this ProductOfferingPrice. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/lifecycleStatus)
- `externalIdentifier[array]`: List of external identifieers for the offering price, e.g. identifier in source catalog. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/externalIdentifier](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/externalIdentifier)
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
ProductOfferingPrice:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ProductOfferingPrice:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ProductOfferingPrice
      description: NGSI-LD Entity type. It must be equal to 'ProductOfferingPrice'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ProductOfferingPrice'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductOfferingPrice:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: Description of the productOfferingPrice
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/description
    version:
      type: string
      description: ProductOfferingPrice version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/version
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/validFor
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
    unitOfMeasure:
      type: object
      description: An amount in a given unit
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/unitOfMeasure
      properties:
        amount:
          type: number
          format: float
          default: 1
          description: Numeric value in a given unit
        units:
          type: string
          description: Unit
    recurringChargePeriodType:
      type: string
      description: The period to repeat the application of the price Could be month, week...
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/recurringChargePeriodType
    recurringChargePeriodLength:
      type: integer
      description: 'the period of the recurring charge: 1, 2, ... .It sets to zero if it is not applicable'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/recurringChargePeriodLength
    isBundle:
      type: boolean
      description: A flag indicating if this ProductOfferingPrice is composite (bundle) or not
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/isBundle
    price:
      type: object
      description: A base / value business entity used to represent money
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/price
      properties:
        unit:
          type: string
          description: Currency (ISO4217 norm uses 3 letters to define the currency)
        value:
          type: number
          format: float
          description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
    percentage:
      type: number
      format: float
      description: Percentage to apply if this Product Offering Price is an Alteration (such as a Discount)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/percentage
    bundledPopRelationship:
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
        - version:
            type: string
            description: Version of the referred product offering price.
      description: this object represents a bundle relationship from a bundle product offering price (parent) to a simple product offering price (child). A simple product offering price may participate in more than one bundle relationship.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/bundledPopRelationship
    popRelationship:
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
        - role:
            type: string
            description: The association role for the source product offering price
          relationshipType:
            type: string
            description: type of the relationship, for example override, discount, etc.
          version:
            type: string
            description: Version of the referred product offering price.
      description: Product Offering Prices related to this Product Offering Price, for example a price alteration such as allowance or discount
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/popRelationship
    prodSpecCharValueUse:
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
        - name:
            type: string
            description: Name of the associated productSpecificationCharacteristic
          id:
            type: string
            description: Unique ID for the characteristic
          description:
            type: string
            description: A narrative that explains in detail what the productSpecificationCharacteristic is
          valueType:
            type: string
            description: A kind of value that the characteristic can take on, such as numeric, text and so forth
          minCardinality:
            type: integer
            description: The minimum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where zero is the value for the minCardinality.
          maxCardinality:
            type: integer
            description: The maximum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where five is the value for the maxCardinality.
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
          productSpecCharacteristicValue:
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
              - valueType:
                  type: string
                  description: A kind of value that the characteristic value can take on, such as numeric, text and so forth
                isDefault:
                  type: boolean
                  description: If true, the Boolean Indicates if the value is the default value for a characteristic
                unitOfMeasure:
                  type: string
                  description: A length, surface, volume, dry measure, liquid measure, money, weight, time, and the like. In general, a determinate quantity or magnitude of the kind designated, taken as a standard of comparison for others of the same kind, in assigning to them numerical values, as 1 foot, 1 yard, 1 mile, 1 square foot.
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties: {}
                valueFrom:
                  type: integer
                  description: The low range value that a characteristic can take on
                valueTo:
                  type: integer
                  description: The upper range value that a characteristic can take on
                rangeInterval:
                  type: string
                  description: An indicator that specifies the inclusion or exclusion of the valueFrom and valueTo attributes. If applicable, possible values are open, closed, closedBottom and closedTop.
                regex:
                  type: string
                  description: A regular expression constraint for given value
            description: A number or text that can be assigned to a ProductSpecificationCharacteristic.
          productSpecification:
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
              description: ProductSpecification reference. A product Specification represents entities that are orderable from the provider of the catalog.
              properties:
                version:
                  type: string
                  description: Version of the product specification
                targetProductSchema:
                  type: object
                  description: The reference object to the schema and type of target product which is described by product specification
                  properties:
                    '@type': {}
                    '@schemaLocation': {}
      description: A use of the ProductSpecificationCharacteristicValue by a ProductOfferingPrice to which additional properties (attributes) apply or override the properties of similar properties contained in ProductSpecificationCharacteristicValue. It should be noted that characteristics which their value(s) addressed by this object must exist in corresponding product specification. The available characteristic values for a ProductSpecificationCharacteristic in a Product specification can be modified at the ProductOffering and ProcuctOfferingPrice level. The list of values in ProductSpecificationCharacteristicValueUse is a strict subset of the list of values as defined in the corresponding product specification characteristics.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/prodSpecCharValueUse
    productOfferingTerm:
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
            description: Description of the productOfferingTerm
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
          name:
            type: string
            description: Name of the productOfferingTerm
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
      description: A list of conditions under which a ProductOfferingPrice is made available to Customers. For instance, a Product Offering Price can be offered with multiple commitment periods.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/productOfferingTerm
    place:
      type: array
      items:
        type: object
        description: Place reference.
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
      description: Place defines the places where the products are sold or delivered.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/place
    policy:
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
            description: unique identifier
          href:
            type: string
            description: Hyperlink reference
          version:
            type: string
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
      description: The Policy resource represents a policy/rule applied to ProductOfferingPrice.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/policy
    pricingLogicAlgorithm:
      type: array
      items:
        allOf:
        - type: object
          description: Base entity schema for use in TMForum Open-APIs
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
        - description:
            type: string
            description: Description of the PricingLogicAlgorithm
          name:
            type: string
            description: Name given to the PricingLogicAlgorithm
          plaSpecId:
            type: string
            description: id of corresponding PricingLogicAlgorithm specification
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
      description: The PricingLogicAlgorithm entity represents an instantiation of an interface specification to external rating function (without a modeled behavior in SID). Some of the parameters of the interface definition may be already set (such as price per unit) and some may be gathered during the rating process from the event (such as call duration) or from ProductCharacteristicValues (such as assigned bandwidth).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/pricingLogicAlgorithm
    tax:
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
        - taxAmount:
            type: object
            description: A base / value business entity used to represent money
            properties:
              unit:
                type: string
                description: Currency (ISO4217 norm uses 3 letters to define the currency)
              value:
                type: number
                format: float
                description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
          taxCategory:
            type: string
            description: Tax category
          taxRate:
            type: number
            format: float
            description: Applied rate of the tax
      description: An amount of money levied on the price of a Product by a legislative body.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/tax
    name:
      type: string
      description: Name of the productOfferingPrice
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/name
    priceType:
      type: string
      description: A category that describes the price, such as recurring, discount, allowance, penalty, and so forth.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/priceType
    lastUpdate:
      type: string
      format: date-time
      description: the last update time of this ProductOfferingPrice
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: the lifecycle status of this ProductOfferingPrice
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/lifecycleStatus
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
      description: List of external identifieers for the offering price, e.g. identifier in source catalog
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOfferingPrice/properties/externalIdentifier
  type: object
  description: 'Is based on both the basic cost to develop and produce products and the enterprises policy on revenue targets. This price may be further revised through discounting (a Product Offering Price that reflects an alteration). The price, applied for a productOffering may also be influenced by the productOfferingTerm, the customer selected, eg: a productOffering can be offered with multiple terms, like commitment periods for the contract. The price may be influenced by this productOfferingTerm. A productOffering may be cheaper with a 24 month commitment than with a 12 month commitment. (TM Forum TMF620 Product Catalog Management 5.0.0, OpenAPI component ProductOfferingPrice; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)'
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductOfferingPrice/schema.json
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

#### ProductOfferingPrice NGSI-v2 key-values Example

Here is an example of a ProductOfferingPrice in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOfferingPrice:1747",
  "type": "ProductOfferingPrice",
  "tmfId": "1747",
  "name": "Recurring Charge for Business Firewall",
  "description": "This pricing describes the recurring charge for a firewall service that can be deployed in business customer premise.",
  "version": "2.0",
  "validFor": {
    "startDateTime": "2020-09-22T00:00:00Z",
    "endDateTime": "2021-09-22T00:00:00Z"
  },
  "priceType": "recurring",
  "recurringChargePeriodType": "monthly",
  "recurringChargePeriodLength": 1,
  "lastUpdate": "2020-09-23T00:00:00Z",
  "isBundle": false,
  "lifecycleStatus": "Active",
  "unitOfMeasure": {
    "amount": 1,
    "units": "Month"
  },
  "price": {
    "unit": "EUR",
    "value": 50
  },
  "percentage": 0,
  "productOfferingTerm": [
    {
      "name": "12 Month",
      "description": "12 month contract",
      "duration": {
        "amount": 12,
        "units": "Month"
      },
      "validFor": {
        "startDateTime": "2020-09-22T16:42:23Z",
        "endDateTime": "2021-09-22T00:00:00Z"
      },
      "@type": "ProductOfferingTerm"
    }
  ],
  "place": [
    {
      "id": "2707",
      "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/2707",
      "name": "San Francisco Bay Area",
      "@referredType": "GeographicAddress",
      "@type": "PlaceRef"
    }
  ],
  "policy": [
    {
      "@referredType": "Policy",
      "name": "PriceRuleNo1",
      "id": "2503",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/policy/2503",
      "@type": "PolicyRef"
    }
  ],
  "pricingLogicAlgorithm": [
    {
      "id": "2777",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/PricingLogicAlgorithm/2777",
      "name": "RecurringRatingPLA",
      "description": "Algorithm that rates Recurring event",
      "plaSpecId": "2801",
      "validFor": {
        "startDateTime": "2020-09-22T16:42:23Z",
        "endDateTime": "2021-09-22T00:00:00Z"
      },
      "@type": "PricingLogicAlgorithm"
    }
  ],
  "tax": [
    {
      "taxAmount": {
        "unit": "EUR",
        "value": 10
      },
      "taxCategory": "VAT",
      "taxRate": 20,
      "@type": "TaxItem"
    }
  ],
  "popRelationship": [
    {
      "id": "1741",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOfferingPrice/1741",
      "relationshipType": "discountedBy",
      "validFor": {
        "startDateTime": "2020-09-23T16:42:23Z",
        "endDateTime": "2021-09-22T00:00:00Z"
      },
      "role": "A-Charge",
      "@referredType": "ProductOfferingPriceAlteration",
      "@type": "ProductOfferingPriceRelationship"
    }
  ],
  "tmfType": "ProductOfferingPrice",
  "source": "Adapted from the example payload 'ProductOfferingPrice_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ProductOfferingPrice NGSI-v2 normalized Example

Here is an example of a ProductOfferingPrice in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOfferingPrice:1747",
  "type": "ProductOfferingPrice",
  "tmfId": {
    "type": "Text",
    "value": "1747"
  },
  "name": {
    "type": "Text",
    "value": "Recurring Charge for Business Firewall"
  },
  "description": {
    "type": "Text",
    "value": "This pricing describes the recurring charge for a firewall service that can be deployed in business customer premise."
  },
  "version": {
    "type": "Text",
    "value": "2.0"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2020-09-22T00:00:00Z",
      "endDateTime": "2021-09-22T00:00:00Z"
    }
  },
  "priceType": {
    "type": "Text",
    "value": "recurring"
  },
  "recurringChargePeriodType": {
    "type": "Text",
    "value": "monthly"
  },
  "recurringChargePeriodLength": {
    "type": "Number",
    "value": 1
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2020-09-23T00:00:00Z"
  },
  "isBundle": {
    "type": "Boolean",
    "value": false
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "Active"
  },
  "unitOfMeasure": {
    "type": "StructuredValue",
    "value": {
      "amount": 1,
      "units": "Month"
    }
  },
  "price": {
    "type": "StructuredValue",
    "value": {
      "unit": "EUR",
      "value": 50
    }
  },
  "percentage": {
    "type": "Number",
    "value": 0
  },
  "productOfferingTerm": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "12 Month",
        "description": "12 month contract",
        "duration": {
          "amount": 12,
          "units": "Month"
        },
        "validFor": {
          "startDateTime": "2020-09-22T16:42:23Z",
          "endDateTime": "2021-09-22T00:00:00Z"
        },
        "@type": "ProductOfferingTerm"
      }
    ]
  },
  "place": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "2707",
        "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/2707",
        "name": "San Francisco Bay Area",
        "@referredType": "GeographicAddress",
        "@type": "PlaceRef"
      }
    ]
  },
  "policy": {
    "type": "StructuredValue",
    "value": [
      {
        "@referredType": "Policy",
        "name": "PriceRuleNo1",
        "id": "2503",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/policy/2503",
        "@type": "PolicyRef"
      }
    ]
  },
  "pricingLogicAlgorithm": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "2777",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/PricingLogicAlgorithm/2777",
        "name": "RecurringRatingPLA",
        "description": "Algorithm that rates Recurring event",
        "plaSpecId": "2801",
        "validFor": {
          "startDateTime": "2020-09-22T16:42:23Z",
          "endDateTime": "2021-09-22T00:00:00Z"
        },
        "@type": "PricingLogicAlgorithm"
      }
    ]
  },
  "tax": {
    "type": "StructuredValue",
    "value": [
      {
        "taxAmount": {
          "unit": "EUR",
          "value": 10
        },
        "taxCategory": "VAT",
        "taxRate": 20,
        "@type": "TaxItem"
      }
    ]
  },
  "popRelationship": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1741",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOfferingPrice/1741",
        "relationshipType": "discountedBy",
        "validFor": {
          "startDateTime": "2020-09-23T16:42:23Z",
          "endDateTime": "2021-09-22T00:00:00Z"
        },
        "role": "A-Charge",
        "@referredType": "ProductOfferingPriceAlteration",
        "@type": "ProductOfferingPriceRelationship"
      }
    ]
  },
  "tmfType": {
    "type": "Text",
    "value": "ProductOfferingPrice"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'ProductOfferingPrice_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ProductOfferingPrice NGSI-LD key-values Example

Here is an example of a ProductOfferingPrice in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOfferingPrice:1747",
  "type": "ProductOfferingPrice",
  "tmfId": "1747",
  "name": "Recurring Charge for Business Firewall",
  "description": "This pricing describes the recurring charge for a firewall service that can be deployed in business customer premise.",
  "version": "2.0",
  "validFor": {
    "startDateTime": "2020-09-22T00:00:00Z",
    "endDateTime": "2021-09-22T00:00:00Z"
  },
  "priceType": "recurring",
  "recurringChargePeriodType": "monthly",
  "recurringChargePeriodLength": 1,
  "lastUpdate": "2020-09-23T00:00:00Z",
  "isBundle": false,
  "lifecycleStatus": "Active",
  "unitOfMeasure": {
    "amount": 1,
    "units": "Month"
  },
  "price": {
    "unit": "EUR",
    "value": 50
  },
  "percentage": 0,
  "productOfferingTerm": [
    {
      "name": "12 Month",
      "description": "12 month contract",
      "duration": {
        "amount": 12,
        "units": "Month"
      },
      "validFor": {
        "startDateTime": "2020-09-22T16:42:23Z",
        "endDateTime": "2021-09-22T00:00:00Z"
      },
      "@type": "ProductOfferingTerm"
    }
  ],
  "place": [
    {
      "id": "2707",
      "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/2707",
      "name": "San Francisco Bay Area",
      "@referredType": "GeographicAddress",
      "@type": "PlaceRef"
    }
  ],
  "policy": [
    {
      "@referredType": "Policy",
      "name": "PriceRuleNo1",
      "id": "2503",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/policy/2503",
      "@type": "PolicyRef"
    }
  ],
  "pricingLogicAlgorithm": [
    {
      "id": "2777",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/PricingLogicAlgorithm/2777",
      "name": "RecurringRatingPLA",
      "description": "Algorithm that rates Recurring event",
      "plaSpecId": "2801",
      "validFor": {
        "startDateTime": "2020-09-22T16:42:23Z",
        "endDateTime": "2021-09-22T00:00:00Z"
      },
      "@type": "PricingLogicAlgorithm"
    }
  ],
  "tax": [
    {
      "taxAmount": {
        "unit": "EUR",
        "value": 10
      },
      "taxCategory": "VAT",
      "taxRate": 20,
      "@type": "TaxItem"
    }
  ],
  "popRelationship": [
    {
      "id": "1741",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOfferingPrice/1741",
      "relationshipType": "discountedBy",
      "validFor": {
        "startDateTime": "2020-09-23T16:42:23Z",
        "endDateTime": "2021-09-22T00:00:00Z"
      },
      "role": "A-Charge",
      "@referredType": "ProductOfferingPriceAlteration",
      "@type": "ProductOfferingPriceRelationship"
    }
  ],
  "tmfType": "ProductOfferingPrice",
  "source": "Adapted from the example payload 'ProductOfferingPrice_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductOfferingPrice/context.jsonld"
  ]
}
```

</details>

#### ProductOfferingPrice NGSI-LD normalized Example

Here is an example of a ProductOfferingPrice in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOfferingPrice:1747",
  "type": "ProductOfferingPrice",
  "tmfId": {
    "type": "Property",
    "value": "1747"
  },
  "name": {
    "type": "Property",
    "value": "Recurring Charge for Business Firewall"
  },
  "description": {
    "type": "Property",
    "value": "This pricing describes the recurring charge for a firewall service that can be deployed in business customer premise."
  },
  "version": {
    "type": "Property",
    "value": "2.0"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2020-09-22T00:00:00Z",
      "endDateTime": "2021-09-22T00:00:00Z"
    }
  },
  "priceType": {
    "type": "Property",
    "value": "recurring"
  },
  "recurringChargePeriodType": {
    "type": "Property",
    "value": "monthly"
  },
  "recurringChargePeriodLength": {
    "type": "Property",
    "value": 1
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2020-09-23T00:00:00Z"
  },
  "isBundle": {
    "type": "Property",
    "value": false
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "Active"
  },
  "unitOfMeasure": {
    "type": "Property",
    "value": {
      "amount": 1,
      "units": "Month"
    }
  },
  "price": {
    "type": "Property",
    "value": {
      "unit": "EUR",
      "value": 50
    }
  },
  "percentage": {
    "type": "Property",
    "value": 0
  },
  "productOfferingTerm": {
    "type": "Property",
    "value": [
      {
        "name": "12 Month",
        "description": "12 month contract",
        "duration": {
          "amount": 12,
          "units": "Month"
        },
        "validFor": {
          "startDateTime": "2020-09-22T16:42:23Z",
          "endDateTime": "2021-09-22T00:00:00Z"
        },
        "@type": "ProductOfferingTerm"
      }
    ]
  },
  "place": {
    "type": "Property",
    "value": [
      {
        "id": "2707",
        "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/2707",
        "name": "San Francisco Bay Area",
        "@referredType": "GeographicAddress",
        "@type": "PlaceRef"
      }
    ]
  },
  "policy": {
    "type": "Property",
    "value": [
      {
        "@referredType": "Policy",
        "name": "PriceRuleNo1",
        "id": "2503",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/policy/2503",
        "@type": "PolicyRef"
      }
    ]
  },
  "pricingLogicAlgorithm": {
    "type": "Property",
    "value": [
      {
        "id": "2777",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/PricingLogicAlgorithm/2777",
        "name": "RecurringRatingPLA",
        "description": "Algorithm that rates Recurring event",
        "plaSpecId": "2801",
        "validFor": {
          "startDateTime": "2020-09-22T16:42:23Z",
          "endDateTime": "2021-09-22T00:00:00Z"
        },
        "@type": "PricingLogicAlgorithm"
      }
    ]
  },
  "tax": {
    "type": "Property",
    "value": [
      {
        "taxAmount": {
          "unit": "EUR",
          "value": 10
        },
        "taxCategory": "VAT",
        "taxRate": 20,
        "@type": "TaxItem"
      }
    ]
  },
  "popRelationship": {
    "type": "Property",
    "value": [
      {
        "id": "1741",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOfferingPrice/1741",
        "relationshipType": "discountedBy",
        "validFor": {
          "startDateTime": "2020-09-23T16:42:23Z",
          "endDateTime": "2021-09-22T00:00:00Z"
        },
        "role": "A-Charge",
        "@referredType": "ProductOfferingPriceAlteration",
        "@type": "ProductOfferingPriceRelationship"
      }
    ]
  },
  "tmfType": {
    "type": "Property",
    "value": "ProductOfferingPrice"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'ProductOfferingPrice_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductOfferingPrice/context.jsonld"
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

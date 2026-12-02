<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ProductOffering
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Represents entities that are orderable from the provider of the catalog, this resource includes pricing information. (TM Forum TMF620 Product Catalog Management 5.0.0, OpenAPI component ProductOffering; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ProductOffering:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ProductOffering'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ProductOffering' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductOffering:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Description of the productOffering. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/description](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/description)
- `isBundle[boolean]`: isBundle determines whether a productOffering represents a single productOffering (false), or a bundle of productOfferings (true). Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/isBundle](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/isBundle)
- `isSellable[boolean]`: A flag indicating if this product offer can be sold stand-alone for sale or not. If this flag is false it indicates that the offer can only be sold within a bundle. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/isSellable](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/isSellable)
- `statusReason[string]`: A string providing a complementary information on the value of the lifecycle status attribute. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/statusReason](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/statusReason)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/validFor](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `version[string]`: ProductOffering version. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/version](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/version)
- `place[array]`: Place defines the places where the products are sold or delivered. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/place](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/place)
- `serviceLevelAgreement[object]`: ServiceLevelAgreement reference: A service level agreement (SLA) is a type of agreement that represents a formal negotiated agreement between two parties designed to create a common understanding about products, services, priorities, responsibilities, and so forth. The SLA is a set of appropriate procedures and targets formally or informally agreed between parties in order to achieve and maintain specified Quality of Service. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/serviceLevelAgreement](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/serviceLevelAgreement)
- `channel[array]`: The channel defines the channel for selling product offerings. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/channel](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/channel)
- `serviceCandidate[uri]`: ServiceCandidate reference. ServiceCandidate is an entity that makes a ServiceSpecification available to a catalog. In TMF this is a ServiceCandidateRef object; here the NGSI-LD id of the referenced ServiceCandidate entity (urn:ngsi-ld:ServiceCandidate:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/serviceCandidate](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/serviceCandidate)
- `category[array]`: The category resource is used to group product offerings, service and resource candidates in logical containers. Categories can contain other categories and/or product offerings, resource or service candidates. In TMF this is an array of CategoryRef objects; here the NGSI-LD ids of the referenced Category entities (urn:ngsi-ld:Category:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/category](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/category)
- `resourceCandidate[uri]`: ResourceCandidate is an entity that makes a resource specification available to a catalog. A ResourceCandidate and its associated resource specification may be published - made visible - in any number of resource catalogs, or in none. In TMF this is a ResourceCandidateRef object; here the NGSI-LD id of the referenced ResourceCandidate entity (urn:ngsi-ld:ResourceCandidate:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/resourceCandidate](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/resourceCandidate)
- `productOfferingTerm[array]`: A condition under which a ProductOffering is made available to Customers. For instance, a productOffering can be offered with multiple commitment periods. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productOfferingTerm](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productOfferingTerm)
- `productOfferingPrice[array]`: An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased. The price is valid for a defined period of time and may not represent the actual price paid by a customer. In TMF this is an array of ProductOfferingPriceRefOrValue objects; here the NGSI-LD ids of the referenced ProductOfferingPrice entities (urn:ngsi-ld:ProductOfferingPrice:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productOfferingPrice](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productOfferingPrice)
- `agreement[array]`: An agreement represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/agreement](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/agreement)
- `bundledProductOffering[array]`: A type of ProductOffering that belongs to a grouping of ProductOfferings made available to the market. It inherits of all attributes of ProductOffering. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/bundledProductOffering](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/bundledProductOffering)
- `bundledGroupProductOffering[array]`: A group of ProductOfferings that can be selected for instantiation, e.g. between 2 and 7 from a list of 15 channel packs. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/bundledGroupProductOffering](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/bundledGroupProductOffering)
- `attachment[array]`: Complements the description of an element (for instance a product) through video, pictures. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/attachment](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/attachment)
- `marketSegment[array]`: provides references to the corresponding market segment as target of product offerings. A market segment is grouping of Parties, GeographicAreas, SalesChannels, and so forth. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/marketSegment](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/marketSegment)
- `productOfferingRelationship[array]`: A relationship between this product offering and other product offerings. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productOfferingRelationship](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productOfferingRelationship)
- `productOfferingCharacteristic[array]`: A characteristic quality or distinctive feature of a ProductOffering. The characteristic can take on a discrete value fixed at design (catalog authoring) time, such as Mobile Plan Rank, and is not generally modifiable at inventory level. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productOfferingCharacteristic](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productOfferingCharacteristic)
- `prodSpecCharValueUse[array]`: A use of the ProductSpecificationCharacteristicValue by a ProductOffering to which additional properties (attributes) apply or override the properties of similar properties contained in ProductSpecificationCharacteristicValue. It should be noted that characteristics which their value(s) addressed by this object must exist in corresponding product specification. The available characteristic values for a ProductSpecificationCharacteristic in a Product specification can be modified at the ProductOffering level. For example, a characteristic 'Color' might have values White, Blue, Green, and Red. But, the list of values can be restricted to e.g. White and Blue in an associated product offering. It should be noted that the list of values in 'ProductSpecificationCharacteristicValueUse' is a strict subset of the list of values as defined in the corresponding product specification characteristics. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/prodSpecCharValueUse](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/prodSpecCharValueUse)
- `policy[array]`: The Policy resource represents a policy/rule applied to ProductOffering. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/policy](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/policy)
- `allowedAction[array]`: List of actions that can be executed (in context of a product order) on products instantiated from this offering. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/allowedAction](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/allowedAction)
- `lastUpdate[date-time]`: Date and time of the last update. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/lastUpdate](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/lifecycleStatus)
- `name[string]`: Name of the productOffering. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/name](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/name)
- `productSpecification[uri]`: ProductSpecification reference. A product Specification represents entities that are orderable from the provider of the catalog. In TMF this is a ProductSpecificationRef object; here the NGSI-LD id of the referenced ProductSpecification entity (urn:ngsi-ld:ProductSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productSpecification](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productSpecification)
- `externalIdentifier[array]`: List of external identifieers for the offering, e.g. identifier in source catalog. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/externalIdentifier](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/externalIdentifier)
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
ProductOffering:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ProductOffering:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ProductOffering
      description: NGSI-LD Entity type. It must be equal to 'ProductOffering'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ProductOffering'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductOffering:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: Description of the productOffering
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/description
    isBundle:
      type: boolean
      description: isBundle determines whether a productOffering represents a single productOffering (false), or a bundle of productOfferings (true).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/isBundle
    isSellable:
      type: boolean
      description: A flag indicating if this product offer can be sold stand-alone for sale or not. If this flag is false it indicates that the offer can only be sold within a bundle.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/isSellable
    statusReason:
      type: string
      description: A string providing a complementary information on the value of the lifecycle status attribute.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/statusReason
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/validFor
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
    version:
      type: string
      description: ProductOffering version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/version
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
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/place
    serviceLevelAgreement:
      type: object
      description: 'ServiceLevelAgreement reference: A service level agreement (SLA) is a type of agreement that represents a formal negotiated agreement between two parties designed to create a common understanding about products, services, priorities, responsibilities, and so forth. The SLA is a set of appropriate procedures and targets formally or informally agreed between parties in order to achieve and maintain specified Quality of Service.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/serviceLevelAgreement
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
    channel:
      type: array
      items:
        type: object
        description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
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
      description: The channel defines the channel for selling product offerings.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/channel
    serviceCandidate:
      type: string
      format: uri
      description: ServiceCandidate reference. ServiceCandidate is an entity that makes a ServiceSpecification available to a catalog. In TMF this is a ServiceCandidateRef object; here the NGSI-LD id of the referenced ServiceCandidate entity (urn:ngsi-ld:ServiceCandidate:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/serviceCandidate
    category:
      type: array
      items:
        type: string
        format: uri
      description: The category resource is used to group product offerings, service and resource candidates in logical containers. Categories can contain other categories and/or product offerings, resource or service candidates. In TMF this is an array of CategoryRef objects; here the NGSI-LD ids of the referenced Category entities (urn:ngsi-ld:Category:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/category
    resourceCandidate:
      type: string
      format: uri
      description: ResourceCandidate is an entity that makes a resource specification available to a catalog. A ResourceCandidate and its associated resource specification may be published - made visible - in any number of resource catalogs, or in none. In TMF this is a ResourceCandidateRef object; here the NGSI-LD id of the referenced ResourceCandidate entity (urn:ngsi-ld:ResourceCandidate:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/resourceCandidate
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
      description: A condition under which a ProductOffering is made available to Customers. For instance, a productOffering can be offered with multiple commitment periods.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productOfferingTerm
    productOfferingPrice:
      type: array
      items:
        type: string
        format: uri
      description: An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased. The price is valid for a defined period of time and may not represent the actual price paid by a customer. In TMF this is an array of ProductOfferingPriceRefOrValue objects; here the NGSI-LD ids of the referenced ProductOfferingPrice entities (urn:ngsi-ld:ProductOfferingPrice:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productOfferingPrice
    agreement:
      type: array
      items:
        type: string
        format: uri
      description: An agreement represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/agreement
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
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/bundledProductOffering
    bundledGroupProductOffering:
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
            description: Locally unique identifier of the group, useful in case the parent product offering or group includes multiple groups.
            examples:
            - '1'
          name:
            type: string
            description: The name of the group of child offerings. Required to distinguish several choice groups.
            examples:
            - TV Channels
          bundledProductOffering:
            type: array
            items:
              allOf:
              - allOf:
                - {}
                - {}
              - bundledProductOfferingOption:
                  allOf:
                  - {}
                  - {}
            description: Child offerings, from which instances can be created as direct or hierarchically indirect children of the parent offering.
          bundledGroupProductOffering:
            type: array
            items:
              $ref: '#/$defs/BundledGroupProductOffering'
            description: Child groups of product offerings, to enable hierarchical sub-grouping.
          bundledGroupProductOfferingOption:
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
              description: Defines for a BundledProductOfferingGroup (i.e. a group of multiple child offerings of a parent product offering), how many instances from the child offerings can be chosen in total. For example facilitate the choice of between 2 and 7 channel packs from a list, and cause certain items to be selected by default
              properties:
                numberRelOfferLowerLimit:
                  type: integer
                  description: The minimum total number of instances of the child offerings directly of hierarchically in the group that should be instantiated
                  examples:
                  - 2
                numberRelOfferUpperLimit:
                  type: integer
                  description: The maximum total number of instances of the child offerings directly of hierarchically in the group that should be instantiated
                  examples:
                  - 7
      description: A group of ProductOfferings that can be selected for instantiation, e.g. between 2 and 7 from a list of 15 channel packs.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/bundledGroupProductOffering
    attachment:
      type: array
      items:
        type: object
        description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself
        anyOf:
        - allOf:
          - type: object
            description: Base entity schema for use in TMForum Open-APIs
            x-ngsi:
              type: Property
            allOf:
            - $ref: '#/$defs/Extensible'
            - $ref: '#/$defs/Addressable'
          - name:
              type: string
              description: The name of the attachment
            description:
              type: string
              description: A narrative text describing the content of the attachment
              examples:
              - Photograph of the Product
            url:
              type: string
              description: Uniform Resource Locator, is a web page address (a subset of URI)
              examples:
              - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
            content:
              type: string
              format: base64
              description: The actual contents of the attachment object, if embedded, encoded as base64
            size:
              type: object
              description: An amount in a given unit
              properties:
                amount: {}
                units: {}
            validFor:
              type: object
              description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
              properties:
                startDateTime: {}
                endDateTime: {}
            attachmentType:
              type: string
              description: a business characterization of the purpose of the attachment, for example logo, instructionManual, contractCopy
            mimeType:
              type: string
              description: a technical characterization of the attachment content format using IETF Mime Types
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
          - description:
              type: string
              description: A narrative text describing the content of the attachment
            url:
              description: Link to the attachment media/content
              type: string
      description: Complements the description of an element (for instance a product) through video, pictures...
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/attachment
    marketSegment:
      type: array
      items:
        type: object
        description: provides references to the corresponding market segment as target of product offerings. A market segment is grouping of Parties, GeographicAreas, SalesChannels, and so forth.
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
      description: provides references to the corresponding market segment as target of product offerings. A market segment is grouping of Parties, GeographicAreas, SalesChannels, and so forth.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/marketSegment
    productOfferingRelationship:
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
            description: The association role for the source product offering
          name:
            type: string
            description: Name of the referred product offering type.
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
          relationshipType:
            type: string
            description: Type of relationship between product offerings such as requires, exchangableTo, optionalFor
          version:
            type: string
            description: Version of the referred product offering.
      description: A relationship between this product offering and other product offerings.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productOfferingRelationship
    productOfferingCharacteristic:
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
            description: Unique ID for the characteristic
          name:
            type: string
            description: A word, term, or phrase by which this characteristic specification is known and distinguished from other characteristic specifications.
          valueType:
            type: string
            description: A kind of value that the characteristic can take on, such as numeric, text and so forth
          description:
            type: string
            description: A narrative that explains the CharacteristicSpecification.
          configurable:
            type: boolean
            description: If true, the Boolean indicates that the target Characteristic is configurable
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
          minCardinality:
            type: integer
            description: The minimum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where zero is the value for the minCardinality.
          maxCardinality:
            type: integer
            description: The maximum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where five is the value for the maxCardinality.
          isUnique:
            type: boolean
            description: Specifies if the value of this characteristic is unique across all entities instantiated from the specification that uses this characteristc. For example, consider a ProductSpecification for a set-top box, with a CharacteristicSpecification cardID. Each set-top box must have a different value for cardID, so this isUnique attribute would be set to true for the characteristic.
          regex:
            type: string
            description: A rule or principle represented in regular expression used to derive the value of a characteristic value.
          extensible:
            type: boolean
            description: An indicator that specifies that the values for the characteristic can be extended by adding new values when instantiating a characteristic for a resource.
          '@valueSchemaLocation':
            type: string
            description: This (optional) field provides a link to the schema describing the value type.
          charSpecRelationship:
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
              - relationshipType:
                  type: string
                  description: Type of relationship such as aggregation, migration, substitution, dependency, exclusivity
                name:
                  type: string
                  description: Name of the target characteristic within the specification
                characteristicSpecificationId:
                  type: string
                  description: Unique identifier of the characteristic within the specification
                parentSpecificationHref:
                  type: string
                  format: uri
                  description: Hyperlink reference to the parent specification containing the target characteristic
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties: {}
                parentSpecificationId:
                  type: string
                  description: Unique identifier of the parent specification containing the target characteristic
            description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Specification Characteristics.
          characteristicValueSpecification:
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
            description: A CharacteristicValueSpecification object is used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a CharacteristicSpecification object. The values of the attributes in the CharacteristicValueSpecification object describe the values of the attributes that a corresponding Characteristic object can take on.
      description: A characteristic quality or distinctive feature of a ProductOffering. The characteristic can take on a discrete value fixed at design (catalog authoring) time, such as Mobile Plan Rank, and is not generally modifiable at inventory level.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productOfferingCharacteristic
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
      description: A use of the ProductSpecificationCharacteristicValue by a ProductOffering to which additional properties (attributes) apply or override the properties of similar properties contained in ProductSpecificationCharacteristicValue. It should be noted that characteristics which their value(s) addressed by this object must exist in corresponding product specification. The available characteristic values for a ProductSpecificationCharacteristic in a Product specification can be modified at the ProductOffering level. For example, a characteristic 'Color' might have values White, Blue, Green, and Red. But, the list of values can be restricted to e.g. White and Blue in an associated product offering. It should be noted that the list of values in 'ProductSpecificationCharacteristicValueUse' is a strict subset of the list of values as defined in the corresponding product specification characteristics.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/prodSpecCharValueUse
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
      description: The Policy resource represents a policy/rule applied to ProductOffering.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/policy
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
        - validFor:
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
          channel:
            type: array
            items:
              type: object
              description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
              allOf:
              - allOf:
                - {}
                - {}
                - {}
            description: A list of sales channels in which this action is allowed; for instance Remove might be allowed only in an assisted channel not in a self-service channel
            examples:
            - id: '4406'
              href: https://mycsp.com:8080/tmf-api/salesChannelManagement/v4/channel/4406
              name: Online Channel
              '@referredType': SalesChannel
              '@type': ChannelRef
              '@baseType': ''
              '@schemaLocation': https://mycsp.com:8080/tmf-api/schemas/Common/ChannelRef.schema.json
          action:
            type: string
            description: The name of the action
            examples:
            - add
      description: List of actions that can be executed (in context of a product order) on products instantiated from this offering
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/allowedAction
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/lifecycleStatus
    name:
      type: string
      description: Name of the productOffering
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/name
    productSpecification:
      type: string
      format: uri
      description: ProductSpecification reference. A product Specification represents entities that are orderable from the provider of the catalog. In TMF this is a ProductSpecificationRef object; here the NGSI-LD id of the referenced ProductSpecification entity (urn:ngsi-ld:ProductSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/productSpecification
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
      description: List of external identifieers for the offering, e.g. identifier in source catalog
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductOffering/properties/externalIdentifier
  type: object
  description: Represents entities that are orderable from the provider of the catalog, this resource includes pricing information. (TM Forum TMF620 Product Catalog Management 5.0.0, OpenAPI component ProductOffering; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductOffering/schema.json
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

#### ProductOffering NGSI-v2 key-values Example

Here is an example of a ProductOffering in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOffering:7655",
  "type": "ProductOffering",
  "tmfId": "7655",
  "name": "Basic Firewall for Business",
  "description": "This product offering suggests a firewall service that can be deployed in business customer premise.",
  "version": "2.1",
  "validFor": {
    "startDateTime": "2020-09-23T00:00:00Z",
    "endDateTime": "2021-08-25T00:00:00Z"
  },
  "lastUpdate": "2020-09-27T00:00:00Z",
  "lifecycleStatus": "Active",
  "isBundle": false,
  "isSellable": true,
  "statusReason": "Released for sale",
  "place": [
    {
      "id": "9979",
      "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/9979",
      "name": "San Francisco Bay Area",
      "@referredType": "GeographicAddress",
      "@type": "PlaceRef"
    }
  ],
  "serviceLevelAgreement": {
    "id": "8082",
    "href": "https://mycsp.com:8080/tmf-api/slaManagement/v5/sla/8082",
    "name": "Gold SLA for Business",
    "@referredType": "ServiceLevelAgreement",
    "@type": "ServiceLevelAgreementRef"
  },
  "productSpecification": "urn:ngsi-ld:ProductSpecification:9881",
  "channel": [
    {
      "id": "4406",
      "href": "https://mycsp.com:8080/tmf-api/salesChannelManagement/v5/channel/4406",
      "name": "Online Channel",
      "@referredType": "Channel",
      "@type": "ChannelRef"
    }
  ],
  "serviceCandidate": "urn:ngsi-ld:ServiceCandidate:8167",
  "category": [
    "urn:ngsi-ld:Category:2646"
  ],
  "resourceCandidate": "urn:ngsi-ld:ResourceCandidate:8937",
  "productOfferingTerm": [
    {
      "name": "New Client Condition",
      "description": "This product offering term is for new client at fix duration of less than a year",
      "duration": {
        "amount": 12,
        "units": "Month"
      },
      "validFor": {
        "startDateTime": "2020-09-23T00:00:00Z",
        "endDateTime": "2021-09-23T00:00:00Z"
      },
      "@type": "ProductOfferingTerm"
    }
  ],
  "productOfferingPrice": [
    "urn:ngsi-ld:ProductOfferingPrice:1747"
  ],
  "agreement": [
    "urn:ngsi-ld:Agreement:5537"
  ],
  "attachment": [
    {
      "description": "This attachment gives a block diagram of the firewall.",
      "href": "https://mycsp.com:8080/tmf-api/documentManagement/v5/attachment/22",
      "mimeType": "image/jpeg",
      "id": "22",
      "url": "https://mycsp.com:7070/docloader?docnum=3534536",
      "@referredType": "Attachment",
      "@type": "AttachmentRefOrValue"
    }
  ],
  "marketSegment": [
    {
      "id": "1266",
      "href": "https://mycsp.com:8080/tmf-api/productOfferingReferences/v5/marketSegment/1266",
      "name": "North Region",
      "@referredType": "MarketSegment",
      "@type": "MarketSegmentRef"
    }
  ],
  "bundledProductOffering": [],
  "productOfferingRelationship": [
    {
      "id": "331",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOffering/331",
      "relationshipType": "DependsOn",
      "validFor": {
        "startDateTime": "2020-09-23T16:42:23Z"
      },
      "role": "A-Role",
      "name": "Carrier Grade NAT",
      "@referredType": "ProductOffering",
      "@type": "ProductOfferingRelationship"
    }
  ],
  "prodSpecCharValueUse": [
    {
      "name": "Number of Ports",
      "id": "3331",
      "description": "The total Number of Ports for this product",
      "valueType": "number",
      "minCardinality": 1,
      "maxCardinality": 1,
      "validFor": {
        "startDateTime": "2020-09-23T00:00:00Z",
        "endDateTime": "2021-09-23T00:00:00Z"
      },
      "@type": "ProductSpecificationCharacteristicValueUse",
      "productSpecCharacteristicValue": [
        {
          "isDefault": true,
          "valueType": "number",
          "validFor": {
            "startDateTime": "2020-09-23T00:00:00Z",
            "endDateTime": "2021-09-23T00:00:00Z"
          },
          "value": 8,
          "@type": "NumberCharacteristicValueSpecification"
        },
        {
          "isDefault": false,
          "valueType": "number",
          "validFor": {
            "startDateTime": "2020-09-23T00:00:00Z",
            "endDateTime": "2021-09-23T00:00:00Z"
          },
          "value": 16,
          "@type": "NumberCharacteristicValueSpecification"
        }
      ],
      "productSpecification": {
        "id": "9881",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/9881",
        "version": "1.1",
        "name": "Robotics999",
        "@referredType": "ProductSpecification",
        "@type": "ProductSpecificationRef"
      }
    }
  ],
  "tmfType": "ProductOffering",
  "source": "Adapted from the example payload 'ProductOffering_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ProductOffering NGSI-v2 normalized Example

Here is an example of a ProductOffering in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOffering:7655",
  "type": "ProductOffering",
  "tmfId": {
    "type": "Text",
    "value": "7655"
  },
  "name": {
    "type": "Text",
    "value": "Basic Firewall for Business"
  },
  "description": {
    "type": "Text",
    "value": "This product offering suggests a firewall service that can be deployed in business customer premise."
  },
  "version": {
    "type": "Text",
    "value": "2.1"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2020-09-23T00:00:00Z",
      "endDateTime": "2021-08-25T00:00:00Z"
    }
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2020-09-27T00:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "Active"
  },
  "isBundle": {
    "type": "Boolean",
    "value": false
  },
  "isSellable": {
    "type": "Boolean",
    "value": true
  },
  "statusReason": {
    "type": "Text",
    "value": "Released for sale"
  },
  "place": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "9979",
        "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/9979",
        "name": "San Francisco Bay Area",
        "@referredType": "GeographicAddress",
        "@type": "PlaceRef"
      }
    ]
  },
  "serviceLevelAgreement": {
    "type": "StructuredValue",
    "value": {
      "id": "8082",
      "href": "https://mycsp.com:8080/tmf-api/slaManagement/v5/sla/8082",
      "name": "Gold SLA for Business",
      "@referredType": "ServiceLevelAgreement",
      "@type": "ServiceLevelAgreementRef"
    }
  },
  "productSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:ProductSpecification:9881"
  },
  "channel": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "4406",
        "href": "https://mycsp.com:8080/tmf-api/salesChannelManagement/v5/channel/4406",
        "name": "Online Channel",
        "@referredType": "Channel",
        "@type": "ChannelRef"
      }
    ]
  },
  "serviceCandidate": {
    "type": "URL",
    "value": "urn:ngsi-ld:ServiceCandidate:8167"
  },
  "category": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Category:2646"
    ]
  },
  "resourceCandidate": {
    "type": "URL",
    "value": "urn:ngsi-ld:ResourceCandidate:8937"
  },
  "productOfferingTerm": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "New Client Condition",
        "description": "This product offering term is for new client at fix duration of less than a year",
        "duration": {
          "amount": 12,
          "units": "Month"
        },
        "validFor": {
          "startDateTime": "2020-09-23T00:00:00Z",
          "endDateTime": "2021-09-23T00:00:00Z"
        },
        "@type": "ProductOfferingTerm"
      }
    ]
  },
  "productOfferingPrice": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ProductOfferingPrice:1747"
    ]
  },
  "agreement": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Agreement:5537"
    ]
  },
  "attachment": {
    "type": "StructuredValue",
    "value": [
      {
        "description": "This attachment gives a block diagram of the firewall.",
        "href": "https://mycsp.com:8080/tmf-api/documentManagement/v5/attachment/22",
        "mimeType": "image/jpeg",
        "id": "22",
        "url": "https://mycsp.com:7070/docloader?docnum=3534536",
        "@referredType": "Attachment",
        "@type": "AttachmentRefOrValue"
      }
    ]
  },
  "marketSegment": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1266",
        "href": "https://mycsp.com:8080/tmf-api/productOfferingReferences/v5/marketSegment/1266",
        "name": "North Region",
        "@referredType": "MarketSegment",
        "@type": "MarketSegmentRef"
      }
    ]
  },
  "bundledProductOffering": {
    "type": "StructuredValue",
    "value": []
  },
  "productOfferingRelationship": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "331",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOffering/331",
        "relationshipType": "DependsOn",
        "validFor": {
          "startDateTime": "2020-09-23T16:42:23Z"
        },
        "role": "A-Role",
        "name": "Carrier Grade NAT",
        "@referredType": "ProductOffering",
        "@type": "ProductOfferingRelationship"
      }
    ]
  },
  "prodSpecCharValueUse": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "Number of Ports",
        "id": "3331",
        "description": "The total Number of Ports for this product",
        "valueType": "number",
        "minCardinality": 1,
        "maxCardinality": 1,
        "validFor": {
          "startDateTime": "2020-09-23T00:00:00Z",
          "endDateTime": "2021-09-23T00:00:00Z"
        },
        "@type": "ProductSpecificationCharacteristicValueUse",
        "productSpecCharacteristicValue": [
          {
            "isDefault": true,
            "valueType": "number",
            "validFor": {
              "startDateTime": "2020-09-23T00:00:00Z",
              "endDateTime": "2021-09-23T00:00:00Z"
            },
            "value": 8,
            "@type": "NumberCharacteristicValueSpecification"
          },
          {
            "isDefault": false,
            "valueType": "number",
            "validFor": {
              "startDateTime": "2020-09-23T00:00:00Z",
              "endDateTime": "2021-09-23T00:00:00Z"
            },
            "value": 16,
            "@type": "NumberCharacteristicValueSpecification"
          }
        ],
        "productSpecification": {
          "id": "9881",
          "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/9881",
          "version": "1.1",
          "name": "Robotics999",
          "@referredType": "ProductSpecification",
          "@type": "ProductSpecificationRef"
        }
      }
    ]
  },
  "tmfType": {
    "type": "Text",
    "value": "ProductOffering"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'ProductOffering_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ProductOffering NGSI-LD key-values Example

Here is an example of a ProductOffering in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOffering:7655",
  "type": "ProductOffering",
  "tmfId": "7655",
  "name": "Basic Firewall for Business",
  "description": "This product offering suggests a firewall service that can be deployed in business customer premise.",
  "version": "2.1",
  "validFor": {
    "startDateTime": "2020-09-23T00:00:00Z",
    "endDateTime": "2021-08-25T00:00:00Z"
  },
  "lastUpdate": "2020-09-27T00:00:00Z",
  "lifecycleStatus": "Active",
  "isBundle": false,
  "isSellable": true,
  "statusReason": "Released for sale",
  "place": [
    {
      "id": "9979",
      "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/9979",
      "name": "San Francisco Bay Area",
      "@referredType": "GeographicAddress",
      "@type": "PlaceRef"
    }
  ],
  "serviceLevelAgreement": {
    "id": "8082",
    "href": "https://mycsp.com:8080/tmf-api/slaManagement/v5/sla/8082",
    "name": "Gold SLA for Business",
    "@referredType": "ServiceLevelAgreement",
    "@type": "ServiceLevelAgreementRef"
  },
  "productSpecification": "urn:ngsi-ld:ProductSpecification:9881",
  "channel": [
    {
      "id": "4406",
      "href": "https://mycsp.com:8080/tmf-api/salesChannelManagement/v5/channel/4406",
      "name": "Online Channel",
      "@referredType": "Channel",
      "@type": "ChannelRef"
    }
  ],
  "serviceCandidate": "urn:ngsi-ld:ServiceCandidate:8167",
  "category": [
    "urn:ngsi-ld:Category:2646"
  ],
  "resourceCandidate": "urn:ngsi-ld:ResourceCandidate:8937",
  "productOfferingTerm": [
    {
      "name": "New Client Condition",
      "description": "This product offering term is for new client at fix duration of less than a year",
      "duration": {
        "amount": 12,
        "units": "Month"
      },
      "validFor": {
        "startDateTime": "2020-09-23T00:00:00Z",
        "endDateTime": "2021-09-23T00:00:00Z"
      },
      "@type": "ProductOfferingTerm"
    }
  ],
  "productOfferingPrice": [
    "urn:ngsi-ld:ProductOfferingPrice:1747"
  ],
  "agreement": [
    "urn:ngsi-ld:Agreement:5537"
  ],
  "attachment": [
    {
      "description": "This attachment gives a block diagram of the firewall.",
      "href": "https://mycsp.com:8080/tmf-api/documentManagement/v5/attachment/22",
      "mimeType": "image/jpeg",
      "id": "22",
      "url": "https://mycsp.com:7070/docloader?docnum=3534536",
      "@referredType": "Attachment",
      "@type": "AttachmentRefOrValue"
    }
  ],
  "marketSegment": [
    {
      "id": "1266",
      "href": "https://mycsp.com:8080/tmf-api/productOfferingReferences/v5/marketSegment/1266",
      "name": "North Region",
      "@referredType": "MarketSegment",
      "@type": "MarketSegmentRef"
    }
  ],
  "bundledProductOffering": [],
  "productOfferingRelationship": [
    {
      "id": "331",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOffering/331",
      "relationshipType": "DependsOn",
      "validFor": {
        "startDateTime": "2020-09-23T16:42:23Z"
      },
      "role": "A-Role",
      "name": "Carrier Grade NAT",
      "@referredType": "ProductOffering",
      "@type": "ProductOfferingRelationship"
    }
  ],
  "prodSpecCharValueUse": [
    {
      "name": "Number of Ports",
      "id": "3331",
      "description": "The total Number of Ports for this product",
      "valueType": "number",
      "minCardinality": 1,
      "maxCardinality": 1,
      "validFor": {
        "startDateTime": "2020-09-23T00:00:00Z",
        "endDateTime": "2021-09-23T00:00:00Z"
      },
      "@type": "ProductSpecificationCharacteristicValueUse",
      "productSpecCharacteristicValue": [
        {
          "isDefault": true,
          "valueType": "number",
          "validFor": {
            "startDateTime": "2020-09-23T00:00:00Z",
            "endDateTime": "2021-09-23T00:00:00Z"
          },
          "value": 8,
          "@type": "NumberCharacteristicValueSpecification"
        },
        {
          "isDefault": false,
          "valueType": "number",
          "validFor": {
            "startDateTime": "2020-09-23T00:00:00Z",
            "endDateTime": "2021-09-23T00:00:00Z"
          },
          "value": 16,
          "@type": "NumberCharacteristicValueSpecification"
        }
      ],
      "productSpecification": {
        "id": "9881",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/9881",
        "version": "1.1",
        "name": "Robotics999",
        "@referredType": "ProductSpecification",
        "@type": "ProductSpecificationRef"
      }
    }
  ],
  "tmfType": "ProductOffering",
  "source": "Adapted from the example payload 'ProductOffering_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductOffering/context.jsonld"
  ]
}
```

</details>

#### ProductOffering NGSI-LD normalized Example

Here is an example of a ProductOffering in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOffering:7655",
  "type": "ProductOffering",
  "tmfId": {
    "type": "Property",
    "value": "7655"
  },
  "name": {
    "type": "Property",
    "value": "Basic Firewall for Business"
  },
  "description": {
    "type": "Property",
    "value": "This product offering suggests a firewall service that can be deployed in business customer premise."
  },
  "version": {
    "type": "Property",
    "value": "2.1"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2020-09-23T00:00:00Z",
      "endDateTime": "2021-08-25T00:00:00Z"
    }
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2020-09-27T00:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "Active"
  },
  "isBundle": {
    "type": "Property",
    "value": false
  },
  "isSellable": {
    "type": "Property",
    "value": true
  },
  "statusReason": {
    "type": "Property",
    "value": "Released for sale"
  },
  "place": {
    "type": "Property",
    "value": [
      {
        "id": "9979",
        "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/9979",
        "name": "San Francisco Bay Area",
        "@referredType": "GeographicAddress",
        "@type": "PlaceRef"
      }
    ]
  },
  "serviceLevelAgreement": {
    "type": "Property",
    "value": {
      "id": "8082",
      "href": "https://mycsp.com:8080/tmf-api/slaManagement/v5/sla/8082",
      "name": "Gold SLA for Business",
      "@referredType": "ServiceLevelAgreement",
      "@type": "ServiceLevelAgreementRef"
    }
  },
  "productSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ProductSpecification:9881"
  },
  "channel": {
    "type": "Property",
    "value": [
      {
        "id": "4406",
        "href": "https://mycsp.com:8080/tmf-api/salesChannelManagement/v5/channel/4406",
        "name": "Online Channel",
        "@referredType": "Channel",
        "@type": "ChannelRef"
      }
    ]
  },
  "serviceCandidate": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ServiceCandidate:8167"
  },
  "category": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Category:2646"
    ]
  },
  "resourceCandidate": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ResourceCandidate:8937"
  },
  "productOfferingTerm": {
    "type": "Property",
    "value": [
      {
        "name": "New Client Condition",
        "description": "This product offering term is for new client at fix duration of less than a year",
        "duration": {
          "amount": 12,
          "units": "Month"
        },
        "validFor": {
          "startDateTime": "2020-09-23T00:00:00Z",
          "endDateTime": "2021-09-23T00:00:00Z"
        },
        "@type": "ProductOfferingTerm"
      }
    ]
  },
  "productOfferingPrice": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ProductOfferingPrice:1747"
    ]
  },
  "agreement": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Agreement:5537"
    ]
  },
  "attachment": {
    "type": "Property",
    "value": [
      {
        "description": "This attachment gives a block diagram of the firewall.",
        "href": "https://mycsp.com:8080/tmf-api/documentManagement/v5/attachment/22",
        "mimeType": "image/jpeg",
        "id": "22",
        "url": "https://mycsp.com:7070/docloader?docnum=3534536",
        "@referredType": "Attachment",
        "@type": "AttachmentRefOrValue"
      }
    ]
  },
  "marketSegment": {
    "type": "Property",
    "value": [
      {
        "id": "1266",
        "href": "https://mycsp.com:8080/tmf-api/productOfferingReferences/v5/marketSegment/1266",
        "name": "North Region",
        "@referredType": "MarketSegment",
        "@type": "MarketSegmentRef"
      }
    ]
  },
  "bundledProductOffering": {
    "type": "Property",
    "value": []
  },
  "productOfferingRelationship": {
    "type": "Property",
    "value": [
      {
        "id": "331",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productOffering/331",
        "relationshipType": "DependsOn",
        "validFor": {
          "startDateTime": "2020-09-23T16:42:23Z"
        },
        "role": "A-Role",
        "name": "Carrier Grade NAT",
        "@referredType": "ProductOffering",
        "@type": "ProductOfferingRelationship"
      }
    ]
  },
  "prodSpecCharValueUse": {
    "type": "Property",
    "value": [
      {
        "name": "Number of Ports",
        "id": "3331",
        "description": "The total Number of Ports for this product",
        "valueType": "number",
        "minCardinality": 1,
        "maxCardinality": 1,
        "validFor": {
          "startDateTime": "2020-09-23T00:00:00Z",
          "endDateTime": "2021-09-23T00:00:00Z"
        },
        "@type": "ProductSpecificationCharacteristicValueUse",
        "productSpecCharacteristicValue": [
          {
            "isDefault": true,
            "valueType": "number",
            "validFor": {
              "startDateTime": "2020-09-23T00:00:00Z",
              "endDateTime": "2021-09-23T00:00:00Z"
            },
            "value": 8,
            "@type": "NumberCharacteristicValueSpecification"
          },
          {
            "isDefault": false,
            "valueType": "number",
            "validFor": {
              "startDateTime": "2020-09-23T00:00:00Z",
              "endDateTime": "2021-09-23T00:00:00Z"
            },
            "value": 16,
            "@type": "NumberCharacteristicValueSpecification"
          }
        ],
        "productSpecification": {
          "id": "9881",
          "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/9881",
          "version": "1.1",
          "name": "Robotics999",
          "@referredType": "ProductSpecification",
          "@type": "ProductSpecificationRef"
        }
      }
    ]
  },
  "tmfType": {
    "type": "Property",
    "value": "ProductOffering"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'ProductOffering_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductOffering/context.jsonld"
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

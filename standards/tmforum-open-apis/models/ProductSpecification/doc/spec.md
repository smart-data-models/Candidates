<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ProductSpecification
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Is a detailed description of a tangible or intangible object made available externally in the form of a ProductOffering to customers or other parties playing a party role. (TM Forum TMF620 Product Catalog Management 5.0.0, OpenAPI component ProductSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ProductSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ProductSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ProductSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductSpecification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `brand[string]`: The manufacturer or trademark of the specification. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/brand](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/brand)
- `description[string]`: A narrative that explains in detail what the product specification is. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/description](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/description)
- `isBundle[boolean]`: isBundle determines whether a productSpecification represents a single productSpecification (false), or a bundle of productSpecification (true). Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/isBundle](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/isBundle)
- `productNumber[string]`: An identification number assigned to uniquely identity the specification. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/productNumber](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/productNumber)
- `category[array]`: The category resource is used to group product specifications in logical containers. Categories can contain other categories and/or other catalog entries. In TMF this is an array of CategoryRef objects; here the NGSI-LD ids of the referenced Category entities (urn:ngsi-ld:Category:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/category](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/category)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/validFor](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `version[string]`: Product specification version. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/version](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/version)
- `relatedParty[array]`: A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/relatedParty](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/relatedParty)
- `productSpecCharacteristic[array]`: A characteristic quality or distinctive feature of a ProductSpecification. The characteristic can be take on a discrete value, such as color, can take on a range of values, (for example, sensitivity of 100-240 mV), or can be derived from a formula (for example, usage time (hrs) = 30 - talk time *3). Certain characteristics, such as color, may be configured during the ordering or some other process. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/productSpecCharacteristic](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/productSpecCharacteristic)
- `serviceSpecification[array]`: ServiceSpecification(s) required to realize a ProductSpecification. In TMF this is an array of ServiceSpecificationRef objects; here the NGSI-LD ids of the referenced ServiceSpecification entities (urn:ngsi-ld:ServiceSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/serviceSpecification](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/serviceSpecification)
- `bundledProductSpecification[array]`: A type of ProductSpecification that belongs to a grouping of ProductSpecifications made available to the market. It inherits of all attributes of ProductSpecification. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/bundledProductSpecification](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/bundledProductSpecification)
- `productSpecificationRelationship[array]`: A migration, substitution, dependency or exclusivity relationship between/among product specifications. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/productSpecificationRelationship](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/productSpecificationRelationship)
- `resourceSpecification[array]`: The ResourceSpecification is required to realize a ProductSpecification. In TMF this is an array of ResourceSpecificationRef objects; here the NGSI-LD ids of the referenced ResourceSpecification entities (urn:ngsi-ld:ResourceSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/resourceSpecification](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/resourceSpecification)
- `attachment[array]`: Complements the description of an element (for instance a product) through video, pictures. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/attachment](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/attachment)
- `policy[array]`: The Policy resource represents a policy/rule applied to ProductSpecification. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/policy](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/policy)
- `targetProductSchema[object]`: The reference object to the schema and type of target product which is described by product specification. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/targetProductSchema](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/targetProductSchema)
  - `@type[string]`: Class type of the target product
  - `@schemaLocation[uri]`: This field provides a link to the schema describing the target product
- `intentSpecification[uri]`: In TMF this is a IntentSpecificationRef object; here the NGSI-LD id of the referenced IntentSpecification entity (urn:ngsi-ld:IntentSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/intentSpecification](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/intentSpecification)
- `lastUpdate[date-time]`: Date and time of the last update. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/lastUpdate](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/lifecycleStatus)
- `name[string]`: Name of the product specification. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/name](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/name)
- `externalIdentifier[array]`: List of external identifieers for the specification, e.g. identifier in source catalog. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/externalIdentifier](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/externalIdentifier)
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
ProductSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ProductSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ProductSpecification
      description: NGSI-LD Entity type. It must be equal to 'ProductSpecification'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ProductSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductSpecification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    brand:
      type: string
      description: The manufacturer or trademark of the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/brand
    description:
      type: string
      description: A narrative that explains in detail what the product specification is
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/description
    isBundle:
      type: boolean
      description: isBundle determines whether a productSpecification represents a single productSpecification (false), or a bundle of productSpecification (true).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/isBundle
    productNumber:
      type: string
      description: An identification number assigned to uniquely identity the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/productNumber
    category:
      type: array
      items:
        type: string
        format: uri
      description: The category resource is used to group product specifications in logical containers. Categories can contain other categories and/or other catalog entries. In TMF this is an array of CategoryRef objects; here the NGSI-LD ids of the referenced Category entities (urn:ngsi-ld:Category:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/category
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/validFor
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
      description: Product specification version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/version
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
      description: A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/relatedParty
    productSpecCharacteristic:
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
      description: A characteristic quality or distinctive feature of a ProductSpecification. The characteristic can be take on a discrete value, such as color, can take on a range of values, (for example, sensitivity of 100-240 mV), or can be derived from a formula (for example, usage time (hrs) = 30 - talk time *3). Certain characteristics, such as color, may be configured during the ordering or some other process.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/productSpecCharacteristic
    serviceSpecification:
      type: array
      items:
        type: string
        format: uri
      description: ServiceSpecification(s) required to realize a ProductSpecification. In TMF this is an array of ServiceSpecificationRef objects; here the NGSI-LD ids of the referenced ServiceSpecification entities (urn:ngsi-ld:ServiceSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/serviceSpecification
    bundledProductSpecification:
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
        - href:
            type: string
            description: Reference of the product specification
          id:
            type: string
            description: Unique identifier of the product specification
          lifecycleStatus:
            type: string
            description: Used to indicate the current lifecycle status
          name:
            type: string
            description: Name of the product specification
          version:
            type: string
            description: Version of the product specification
      description: A type of ProductSpecification that belongs to a grouping of ProductSpecifications made available to the market. It inherits of all attributes of ProductSpecification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/bundledProductSpecification
    productSpecificationRelationship:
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
        - characteristic:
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
                  properties: {}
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
                  items: {}
                  description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Specification Characteristics.
                characteristicValueSpecification:
                  type: array
                  items: {}
                  description: A CharacteristicValueSpecification object is used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a CharacteristicSpecification object. The values of the attributes in the CharacteristicValueSpecification object describe the values of the attributes that a corresponding Characteristic object can take on.
            description: A characteristic that refines the relationship. For example, consider the relationship between broadband and TV. For a 4k TV it is important to know the minimum bandwidth to support 4k, so a characteristic Resolution might be defined on the relationship to allow capturing of this in the inventory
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
            description: type of the relationship, for example override, discount, etc.
          version:
            type: string
            description: Version of the referred product specification.
      description: A migration, substitution, dependency or exclusivity relationship between/among product specifications.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/productSpecificationRelationship
    resourceSpecification:
      type: array
      items:
        type: string
        format: uri
      description: The ResourceSpecification is required to realize a ProductSpecification. In TMF this is an array of ResourceSpecificationRef objects; here the NGSI-LD ids of the referenced ResourceSpecification entities (urn:ngsi-ld:ResourceSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/resourceSpecification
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
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/attachment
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
      description: The Policy resource represents a policy/rule applied to ProductSpecification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/policy
    targetProductSchema:
      type: object
      description: The reference object to the schema and type of target product which is described by product specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/targetProductSchema
      properties:
        '@type':
          type: string
          description: Class type of the target product
        '@schemaLocation':
          type: string
          format: uri
          description: This field provides a link to the schema describing the target product
    intentSpecification:
      type: string
      format: uri
      description: In TMF this is a IntentSpecificationRef object; here the NGSI-LD id of the referenced IntentSpecification entity (urn:ngsi-ld:IntentSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/intentSpecification
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/lifecycleStatus
    name:
      type: string
      description: Name of the product specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/name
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
      description: List of external identifieers for the specification, e.g. identifier in source catalog
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductSpecification/properties/externalIdentifier
  type: object
  description: Is a detailed description of a tangible or intangible object made available externally in the form of a ProductOffering to customers or other parties playing a party role. (TM Forum TMF620 Product Catalog Management 5.0.0, OpenAPI component ProductSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductSpecification/schema.json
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

#### ProductSpecification NGSI-v2 key-values Example

Here is an example of a ProductSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductSpecification:9881",
  "type": "ProductSpecification",
  "tmfId": "9881",
  "name": "Cisco Firepower NGFW",
  "brand": "Cisco",
  "productNumber": "CSC-340-NGFW",
  "description": "Powerful product that integrates with a firewall, including intrusion prevention, advanced malware protection, cloud-based sandboxing, URL filtering, endpoint protection, web gateway, email security, network traffic analysis, network access control and CASB.",
  "isBundle": true,
  "lastUpdate": "2020-09-23T16:42:23Z",
  "lifecycleStatus": "Active",
  "validFor": {
    "startDateTime": "2020-09-23T00:00:00Z",
    "endDateTime": "2022-11-24T16:42:23Z"
  },
  "version": "2.0",
  "relatedParty": [
    {
      "role": "Owner",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "1234",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/partyRole/1234",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "attachment": [
    {
      "id": "22",
      "href": "https://mycsp.com:8080/tmf-api/documentManagement/v5/attachment/22",
      "name": "Product Picture",
      "mimeType": "image/jpeg",
      "url": "https://mycsp.com:7070/docloader?docnum=774451234",
      "@referredType": "Attachment",
      "@type": "AttachmentRefOrValue"
    },
    {
      "id": "33",
      "href": "https://mycsp.com:8080/tmf-api/documentManagement/v5/attachment/22",
      "name": "Product Manual",
      "mimeType": "application/pdf",
      "url": "https://mycsp.com:7070/docloader?docnum=774454321",
      "@referredType": "Attachment",
      "@type": "AttachmentRefOrValue"
    }
  ],
  "bundledProductSpecification": [
    {
      "id": "15",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/15",
      "name": "URL Filter",
      "@type": "BundledProductSpecification",
      "lifecycleStatus": "Active"
    },
    {
      "id": "64",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/64",
      "name": "Malware Protector",
      "@type": "BundledProductSpecification",
      "lifecycleStatus": "Active"
    }
  ],
  "targetProductSchema": {
    "@type": "Firewall",
    "@schemaLocation": "https://mycsp.com:8080/tmf-api/schema/Product/Firewall.schema.json"
  },
  "productSpecificationRelationship": [
    {
      "id": "23",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/23",
      "relationshipType": "OptionalFor",
      "validFor": {
        "startDateTime": "2020-09-23T16:42:23Z"
      },
      "name": "DataPlan",
      "role": "A-Item",
      "@referredType": "ProductSpecification",
      "@type": "ProductSpecificationRelationship"
    }
  ],
  "serviceSpecification": [
    "urn:ngsi-ld:ServiceSpecification:22"
  ],
  "resourceSpecification": [
    "urn:ngsi-ld:ResourceSpecification:63"
  ],
  "productSpecCharacteristic": [
    {
      "name": "Number of Ports",
      "description": "The total Number of Ports for this product",
      "valueType": "number",
      "configurable": true,
      "minCardinality": 1,
      "maxCardinality": 1,
      "isUnique": true,
      "@type": "CharacteristicSpecification",
      "charSpecRelationship": [
        {
          "parentSpecificationId": "43",
          "parentSpecificationHref": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/43",
          "characteristicSpecificationId": "2",
          "relationshipType": "Dependency",
          "name": "Bandwidth",
          "validFor": {
            "startDateTime": "2020-09-23T16:42:23-04:00"
          },
          "@type": "CharacteristicSpecificationRelationship"
        }
      ],
      "characteristicValueSpecification": [
        {
          "isDefault": true,
          "valueType": "number",
          "validFor": {
            "startDateTime": "2020-09-23T00:00:00Z",
            "endDateTime": "2022-11-24T00:00:00Z"
          },
          "value": 8,
          "@type": "NumberCharacteristicValueSpecification"
        },
        {
          "isDefault": false,
          "valueType": "number",
          "validFor": {
            "startDateTime": "2020-09-23T00:00:00Z",
            "endDateTime": "2022-11-24T00:00:00Z"
          },
          "value": 16,
          "@type": "NumberCharacteristicValueSpecification"
        },
        {
          "isDefault": false,
          "valueType": "number",
          "validFor": {
            "startDateTime": "2020-09-23T00:00:00Z",
            "endDateTime": "2022-11-24T00:00:00Z"
          },
          "value": 24,
          "@type": "NumberCharacteristicValueSpecification"
        }
      ],
      "validFor": {
        "startDateTime": "2020-09-23T16:42:23Z"
      }
    },
    {
      "name": "Color",
      "description": "Color of the Firewall housing",
      "valueType": "string",
      "configurable": true,
      "minCardinality": 1,
      "maxCardinality": 1,
      "extensible": true,
      "isUnique": true,
      "@type": "CharacteristicSpecification",
      "characteristicValueSpecification": [
        {
          "isDefault": true,
          "valueType": "string",
          "value": "Black",
          "@type": "StringCharacteristicValueSpecification"
        },
        {
          "isDefault": false,
          "valueType": "string",
          "value": "White",
          "@type": "StringCharacteristicValueSpecification"
        }
      ],
      "validFor": {
        "startDateTime": "2020-09-23T16:42:23Z"
      }
    }
  ],
  "tmfType": "ProductSpecification",
  "source": "Adapted from the example payload 'ProductSpecification_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ProductSpecification NGSI-v2 normalized Example

Here is an example of a ProductSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductSpecification:9881",
  "type": "ProductSpecification",
  "tmfId": {
    "type": "Text",
    "value": "9881"
  },
  "name": {
    "type": "Text",
    "value": "Cisco Firepower NGFW"
  },
  "brand": {
    "type": "Text",
    "value": "Cisco"
  },
  "productNumber": {
    "type": "Text",
    "value": "CSC-340-NGFW"
  },
  "description": {
    "type": "Text",
    "value": "Powerful product that integrates with a firewall, including intrusion prevention, advanced malware protection, cloud-based sandboxing, URL filtering, endpoint protection, web gateway, email security, network traffic analysis, network access control and CASB."
  },
  "isBundle": {
    "type": "Boolean",
    "value": true
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2020-09-23T16:42:23Z"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "Active"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2020-09-23T00:00:00Z",
      "endDateTime": "2022-11-24T16:42:23Z"
    }
  },
  "version": {
    "type": "Text",
    "value": "2.0"
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "Owner",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "1234",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/partyRole/1234",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "attachment": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "22",
        "href": "https://mycsp.com:8080/tmf-api/documentManagement/v5/attachment/22",
        "name": "Product Picture",
        "mimeType": "image/jpeg",
        "url": "https://mycsp.com:7070/docloader?docnum=774451234",
        "@referredType": "Attachment",
        "@type": "AttachmentRefOrValue"
      },
      {
        "id": "33",
        "href": "https://mycsp.com:8080/tmf-api/documentManagement/v5/attachment/22",
        "name": "Product Manual",
        "mimeType": "application/pdf",
        "url": "https://mycsp.com:7070/docloader?docnum=774454321",
        "@referredType": "Attachment",
        "@type": "AttachmentRefOrValue"
      }
    ]
  },
  "bundledProductSpecification": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "15",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/15",
        "name": "URL Filter",
        "@type": "BundledProductSpecification",
        "lifecycleStatus": "Active"
      },
      {
        "id": "64",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/64",
        "name": "Malware Protector",
        "@type": "BundledProductSpecification",
        "lifecycleStatus": "Active"
      }
    ]
  },
  "targetProductSchema": {
    "type": "StructuredValue",
    "value": {
      "@type": "Firewall",
      "@schemaLocation": "https://mycsp.com:8080/tmf-api/schema/Product/Firewall.schema.json"
    }
  },
  "productSpecificationRelationship": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "23",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/23",
        "relationshipType": "OptionalFor",
        "validFor": {
          "startDateTime": "2020-09-23T16:42:23Z"
        },
        "name": "DataPlan",
        "role": "A-Item",
        "@referredType": "ProductSpecification",
        "@type": "ProductSpecificationRelationship"
      }
    ]
  },
  "serviceSpecification": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ServiceSpecification:22"
    ]
  },
  "resourceSpecification": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ResourceSpecification:63"
    ]
  },
  "productSpecCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "Number of Ports",
        "description": "The total Number of Ports for this product",
        "valueType": "number",
        "configurable": true,
        "minCardinality": 1,
        "maxCardinality": 1,
        "isUnique": true,
        "@type": "CharacteristicSpecification",
        "charSpecRelationship": [
          {
            "parentSpecificationId": "43",
            "parentSpecificationHref": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/43",
            "characteristicSpecificationId": "2",
            "relationshipType": "Dependency",
            "name": "Bandwidth",
            "validFor": {
              "startDateTime": "2020-09-23T16:42:23-04:00"
            },
            "@type": "CharacteristicSpecificationRelationship"
          }
        ],
        "characteristicValueSpecification": [
          {
            "isDefault": true,
            "valueType": "number",
            "validFor": {
              "startDateTime": "2020-09-23T00:00:00Z",
              "endDateTime": "2022-11-24T00:00:00Z"
            },
            "value": 8,
            "@type": "NumberCharacteristicValueSpecification"
          },
          {
            "isDefault": false,
            "valueType": "number",
            "validFor": {
              "startDateTime": "2020-09-23T00:00:00Z",
              "endDateTime": "2022-11-24T00:00:00Z"
            },
            "value": 16,
            "@type": "NumberCharacteristicValueSpecification"
          },
          {
            "isDefault": false,
            "valueType": "number",
            "validFor": {
              "startDateTime": "2020-09-23T00:00:00Z",
              "endDateTime": "2022-11-24T00:00:00Z"
            },
            "value": 24,
            "@type": "NumberCharacteristicValueSpecification"
          }
        ],
        "validFor": {
          "startDateTime": "2020-09-23T16:42:23Z"
        }
      },
      {
        "name": "Color",
        "description": "Color of the Firewall housing",
        "valueType": "string",
        "configurable": true,
        "minCardinality": 1,
        "maxCardinality": 1,
        "extensible": true,
        "isUnique": true,
        "@type": "CharacteristicSpecification",
        "characteristicValueSpecification": [
          {
            "isDefault": true,
            "valueType": "string",
            "value": "Black",
            "@type": "StringCharacteristicValueSpecification"
          },
          {
            "isDefault": false,
            "valueType": "string",
            "value": "White",
            "@type": "StringCharacteristicValueSpecification"
          }
        ],
        "validFor": {
          "startDateTime": "2020-09-23T16:42:23Z"
        }
      }
    ]
  },
  "tmfType": {
    "type": "Text",
    "value": "ProductSpecification"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'ProductSpecification_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ProductSpecification NGSI-LD key-values Example

Here is an example of a ProductSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductSpecification:9881",
  "type": "ProductSpecification",
  "tmfId": "9881",
  "name": "Cisco Firepower NGFW",
  "brand": "Cisco",
  "productNumber": "CSC-340-NGFW",
  "description": "Powerful product that integrates with a firewall, including intrusion prevention, advanced malware protection, cloud-based sandboxing, URL filtering, endpoint protection, web gateway, email security, network traffic analysis, network access control and CASB.",
  "isBundle": true,
  "lastUpdate": "2020-09-23T16:42:23Z",
  "lifecycleStatus": "Active",
  "validFor": {
    "startDateTime": "2020-09-23T00:00:00Z",
    "endDateTime": "2022-11-24T16:42:23Z"
  },
  "version": "2.0",
  "relatedParty": [
    {
      "role": "Owner",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "1234",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/partyRole/1234",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "attachment": [
    {
      "id": "22",
      "href": "https://mycsp.com:8080/tmf-api/documentManagement/v5/attachment/22",
      "name": "Product Picture",
      "mimeType": "image/jpeg",
      "url": "https://mycsp.com:7070/docloader?docnum=774451234",
      "@referredType": "Attachment",
      "@type": "AttachmentRefOrValue"
    },
    {
      "id": "33",
      "href": "https://mycsp.com:8080/tmf-api/documentManagement/v5/attachment/22",
      "name": "Product Manual",
      "mimeType": "application/pdf",
      "url": "https://mycsp.com:7070/docloader?docnum=774454321",
      "@referredType": "Attachment",
      "@type": "AttachmentRefOrValue"
    }
  ],
  "bundledProductSpecification": [
    {
      "id": "15",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/15",
      "name": "URL Filter",
      "@type": "BundledProductSpecification",
      "lifecycleStatus": "Active"
    },
    {
      "id": "64",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/64",
      "name": "Malware Protector",
      "@type": "BundledProductSpecification",
      "lifecycleStatus": "Active"
    }
  ],
  "targetProductSchema": {
    "@type": "Firewall",
    "@schemaLocation": "https://mycsp.com:8080/tmf-api/schema/Product/Firewall.schema.json"
  },
  "productSpecificationRelationship": [
    {
      "id": "23",
      "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/23",
      "relationshipType": "OptionalFor",
      "validFor": {
        "startDateTime": "2020-09-23T16:42:23Z"
      },
      "name": "DataPlan",
      "role": "A-Item",
      "@referredType": "ProductSpecification",
      "@type": "ProductSpecificationRelationship"
    }
  ],
  "serviceSpecification": [
    "urn:ngsi-ld:ServiceSpecification:22"
  ],
  "resourceSpecification": [
    "urn:ngsi-ld:ResourceSpecification:63"
  ],
  "productSpecCharacteristic": [
    {
      "name": "Number of Ports",
      "description": "The total Number of Ports for this product",
      "valueType": "number",
      "configurable": true,
      "minCardinality": 1,
      "maxCardinality": 1,
      "isUnique": true,
      "@type": "CharacteristicSpecification",
      "charSpecRelationship": [
        {
          "parentSpecificationId": "43",
          "parentSpecificationHref": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/43",
          "characteristicSpecificationId": "2",
          "relationshipType": "Dependency",
          "name": "Bandwidth",
          "validFor": {
            "startDateTime": "2020-09-23T16:42:23-04:00"
          },
          "@type": "CharacteristicSpecificationRelationship"
        }
      ],
      "characteristicValueSpecification": [
        {
          "isDefault": true,
          "valueType": "number",
          "validFor": {
            "startDateTime": "2020-09-23T00:00:00Z",
            "endDateTime": "2022-11-24T00:00:00Z"
          },
          "value": 8,
          "@type": "NumberCharacteristicValueSpecification"
        },
        {
          "isDefault": false,
          "valueType": "number",
          "validFor": {
            "startDateTime": "2020-09-23T00:00:00Z",
            "endDateTime": "2022-11-24T00:00:00Z"
          },
          "value": 16,
          "@type": "NumberCharacteristicValueSpecification"
        },
        {
          "isDefault": false,
          "valueType": "number",
          "validFor": {
            "startDateTime": "2020-09-23T00:00:00Z",
            "endDateTime": "2022-11-24T00:00:00Z"
          },
          "value": 24,
          "@type": "NumberCharacteristicValueSpecification"
        }
      ],
      "validFor": {
        "startDateTime": "2020-09-23T16:42:23Z"
      }
    },
    {
      "name": "Color",
      "description": "Color of the Firewall housing",
      "valueType": "string",
      "configurable": true,
      "minCardinality": 1,
      "maxCardinality": 1,
      "extensible": true,
      "isUnique": true,
      "@type": "CharacteristicSpecification",
      "characteristicValueSpecification": [
        {
          "isDefault": true,
          "valueType": "string",
          "value": "Black",
          "@type": "StringCharacteristicValueSpecification"
        },
        {
          "isDefault": false,
          "valueType": "string",
          "value": "White",
          "@type": "StringCharacteristicValueSpecification"
        }
      ],
      "validFor": {
        "startDateTime": "2020-09-23T16:42:23Z"
      }
    }
  ],
  "tmfType": "ProductSpecification",
  "source": "Adapted from the example payload 'ProductSpecification_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductSpecification/context.jsonld"
  ]
}
```

</details>

#### ProductSpecification NGSI-LD normalized Example

Here is an example of a ProductSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductSpecification:9881",
  "type": "ProductSpecification",
  "tmfId": {
    "type": "Property",
    "value": "9881"
  },
  "name": {
    "type": "Property",
    "value": "Cisco Firepower NGFW"
  },
  "brand": {
    "type": "Property",
    "value": "Cisco"
  },
  "productNumber": {
    "type": "Property",
    "value": "CSC-340-NGFW"
  },
  "description": {
    "type": "Property",
    "value": "Powerful product that integrates with a firewall, including intrusion prevention, advanced malware protection, cloud-based sandboxing, URL filtering, endpoint protection, web gateway, email security, network traffic analysis, network access control and CASB."
  },
  "isBundle": {
    "type": "Property",
    "value": true
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2020-09-23T16:42:23Z"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "Active"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2020-09-23T00:00:00Z",
      "endDateTime": "2022-11-24T16:42:23Z"
    }
  },
  "version": {
    "type": "Property",
    "value": "2.0"
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "Owner",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "1234",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/partyRole/1234",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "attachment": {
    "type": "Property",
    "value": [
      {
        "id": "22",
        "href": "https://mycsp.com:8080/tmf-api/documentManagement/v5/attachment/22",
        "name": "Product Picture",
        "mimeType": "image/jpeg",
        "url": "https://mycsp.com:7070/docloader?docnum=774451234",
        "@referredType": "Attachment",
        "@type": "AttachmentRefOrValue"
      },
      {
        "id": "33",
        "href": "https://mycsp.com:8080/tmf-api/documentManagement/v5/attachment/22",
        "name": "Product Manual",
        "mimeType": "application/pdf",
        "url": "https://mycsp.com:7070/docloader?docnum=774454321",
        "@referredType": "Attachment",
        "@type": "AttachmentRefOrValue"
      }
    ]
  },
  "bundledProductSpecification": {
    "type": "Property",
    "value": [
      {
        "id": "15",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/15",
        "name": "URL Filter",
        "@type": "BundledProductSpecification",
        "lifecycleStatus": "Active"
      },
      {
        "id": "64",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/64",
        "name": "Malware Protector",
        "@type": "BundledProductSpecification",
        "lifecycleStatus": "Active"
      }
    ]
  },
  "targetProductSchema": {
    "type": "Property",
    "value": {
      "@type": "Firewall",
      "@schemaLocation": "https://mycsp.com:8080/tmf-api/schema/Product/Firewall.schema.json"
    }
  },
  "productSpecificationRelationship": {
    "type": "Property",
    "value": [
      {
        "id": "23",
        "href": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/23",
        "relationshipType": "OptionalFor",
        "validFor": {
          "startDateTime": "2020-09-23T16:42:23Z"
        },
        "name": "DataPlan",
        "role": "A-Item",
        "@referredType": "ProductSpecification",
        "@type": "ProductSpecificationRelationship"
      }
    ]
  },
  "serviceSpecification": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ServiceSpecification:22"
    ]
  },
  "resourceSpecification": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ResourceSpecification:63"
    ]
  },
  "productSpecCharacteristic": {
    "type": "Property",
    "value": [
      {
        "name": "Number of Ports",
        "description": "The total Number of Ports for this product",
        "valueType": "number",
        "configurable": true,
        "minCardinality": 1,
        "maxCardinality": 1,
        "isUnique": true,
        "@type": "CharacteristicSpecification",
        "charSpecRelationship": [
          {
            "parentSpecificationId": "43",
            "parentSpecificationHref": "https://mycsp.com:8080/tmf-api/productCatalogManagement/v5/productSpecification/43",
            "characteristicSpecificationId": "2",
            "relationshipType": "Dependency",
            "name": "Bandwidth",
            "validFor": {
              "startDateTime": "2020-09-23T16:42:23-04:00"
            },
            "@type": "CharacteristicSpecificationRelationship"
          }
        ],
        "characteristicValueSpecification": [
          {
            "isDefault": true,
            "valueType": "number",
            "validFor": {
              "startDateTime": "2020-09-23T00:00:00Z",
              "endDateTime": "2022-11-24T00:00:00Z"
            },
            "value": 8,
            "@type": "NumberCharacteristicValueSpecification"
          },
          {
            "isDefault": false,
            "valueType": "number",
            "validFor": {
              "startDateTime": "2020-09-23T00:00:00Z",
              "endDateTime": "2022-11-24T00:00:00Z"
            },
            "value": 16,
            "@type": "NumberCharacteristicValueSpecification"
          },
          {
            "isDefault": false,
            "valueType": "number",
            "validFor": {
              "startDateTime": "2020-09-23T00:00:00Z",
              "endDateTime": "2022-11-24T00:00:00Z"
            },
            "value": 24,
            "@type": "NumberCharacteristicValueSpecification"
          }
        ],
        "validFor": {
          "startDateTime": "2020-09-23T16:42:23Z"
        }
      },
      {
        "name": "Color",
        "description": "Color of the Firewall housing",
        "valueType": "string",
        "configurable": true,
        "minCardinality": 1,
        "maxCardinality": 1,
        "extensible": true,
        "isUnique": true,
        "@type": "CharacteristicSpecification",
        "characteristicValueSpecification": [
          {
            "isDefault": true,
            "valueType": "string",
            "value": "Black",
            "@type": "StringCharacteristicValueSpecification"
          },
          {
            "isDefault": false,
            "valueType": "string",
            "value": "White",
            "@type": "StringCharacteristicValueSpecification"
          }
        ],
        "validFor": {
          "startDateTime": "2020-09-23T16:42:23Z"
        }
      }
    ]
  },
  "tmfType": {
    "type": "Property",
    "value": "ProductSpecification"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'ProductSpecification_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductSpecification/context.jsonld"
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

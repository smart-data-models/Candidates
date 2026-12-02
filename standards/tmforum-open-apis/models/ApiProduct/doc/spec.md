<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ApiProduct
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **ApiProduct is a specialization of a Product being an instance of an atomic ProductOffering or a ProductSpecification that is realized by an API (the Service). (TM Forum TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1, OpenAPI component ApiProduct; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ApiProduct:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ApiProduct'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ApiProduct' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ApiProduct:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: Name of the product. It could be the same as the name of the product offering. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/name](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/name)
- `description[string]`: Is the description of the product. It could be same description than Product Offering one. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/description](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/description)
- `productOffering[uri]`: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information. In TMF this is a ProductOfferingRef object; here the NGSI-LD id of the referenced ProductOffering entity (urn:ngsi-ld:ProductOffering:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/productOffering](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/productOffering)
- `productSpecification[uri]`: ProductSpecification reference. A product Specification represents entities that are orderable from the provider of the catalog. In TMF this is a ProductSpecificationRef object; here the NGSI-LD id of the referenced ProductSpecification entity (urn:ngsi-ld:ProductSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/productSpecification](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/productSpecification)
- `productRelationship[array]`: Collection of product relationships. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/productRelationship](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/productRelationship)
- `apiName[string]`: Standardized name of the API. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/apiName](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/apiName)
- `apiVersionDetails[array]`: A set of ApiProduct characteristics grouped together by API major version. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/apiVersionDetails](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/apiVersionDetails)
- `purpose[string]`: Valid values for the purpose based on W3C Data Privacy Vocabulary v2 https://w3c.github.io/dpv/2.0/dpv/. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/purpose](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/purpose)
- `countryCode[array]`: One or several countries where API is operated. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/countryCode](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/countryCode)
- `productOrderItem[array]`: A reference to the Product Order items that involved this Product. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/productOrderItem](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/productOrderItem)
- `approvedProductOfferingTermOrCondition[array]`: Approved Terms or Conditions of the ProductOffering. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/approvedProductOfferingTermOrCondition](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/approvedProductOfferingTermOrCondition)
- `status[string]`: Possible values for the status of the product. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/status](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/status)
- `creationDate[date-time]`: Date and time when the product was created. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/creationDate](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/creationDate)
- `startDate[date-time]`: Is the date from which the product starts. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/startDate](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/startDate)
- `orderDate[date-time]`: Is the date when the product was ordered. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/orderDate](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/orderDate)
- `terminationDate[date-time]`: Is the date when the product was terminated. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/terminationDate](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/terminationDate)
- `channelPartner[uri]`: Party role reference. A party role represents the part played by a party in a given context. In TMF this is a PartyRoleRef object; here the NGSI-LD id of the referenced PartyRole entity (urn:ngsi-ld:PartyRole:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/channelPartner](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/channelPartner)
- `agreementItem[array]`: Collection of agreement items that involves this Product. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/agreementItem](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/agreementItem)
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
ApiProduct:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ApiProduct:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ApiProduct
      description: NGSI-LD Entity type. It must be equal to 'ApiProduct'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ApiProduct'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ApiProduct:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      description: Name of the product. It could be the same as the name of the product offering
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/name
    description:
      type: string
      description: Is the description of the product. It could be same description than Product Offering one.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/description
    productOffering:
      type: string
      format: uri
      description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information. In TMF this is a ProductOfferingRef object; here the NGSI-LD id of the referenced ProductOffering entity (urn:ngsi-ld:ProductOffering:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/productOffering
    productSpecification:
      type: string
      format: uri
      description: ProductSpecification reference. A product Specification represents entities that are orderable from the provider of the catalog. In TMF this is a ProductSpecificationRef object; here the NGSI-LD id of the referenced ProductSpecification entity (urn:ngsi-ld:ProductSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/productSpecification
    productRelationship:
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
          - id:
              type: string
              description: Id of the related product
            relationshipType:
              type: string
              description: Relationship type as relies on, bundles, etc...
        - relationshipType:
            type: string
            description: Relationship in the Open Gateway context. bundles is used when the id in the productRelationship is the id of a product bundled into the main product. appliesOn is used when the id in the productRelationship is the id of a product to which the main product applies on (like a usage volume product applies on an API product).
            enum:
            - bundles
            - appliesOn
      description: Collection of product relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/productRelationship
    apiName:
      type: string
      description: Standardized name of the API.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/apiName
    apiVersionDetails:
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
        - apiMajorVersion:
            type: integer
            description: Major version of the API standard specification.
          basePath:
            type: string
            description: Base path of the API.
          countryCode:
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
              description: The corresponding identification of the resource in different standard, regulatory definitions. The standard specification identifier (e.g., ISO 3166-1 Alpha-2) and the corresponding value (e.g., BE) relevant to a particular resource.
              properties:
                value:
                  type: string
                  description: The value of the resource in the ISO 3166-1 Alpha 2 standard
                  pattern: '[A-Z]{2}'
                  examples:
                  - GB
          apiGrantInformation:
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
              - purpose:
                  enum:
                  - dpv:AcademicResearch
                  - dpv:AccountManagement
                  - dpv:Advertising
                  - dpv:AgeVerification
                  - dpv:CombatClimateChange
                  - dpv:CommercialPurpose
                  - dpv:CommercialResearch
                  - dpv:CommunicationForCustomerCare
                  - dpv:CommunicationManagement
                  - dpv:CounterMoneyLaundering
                  - dpv:Counterterrorism
                  - dpv:CreditChecking
                  - dpv:CustomerCare
                  - dpv:CustomerClaimsManagement
                  - dpv:CustomerManagement
                  - dpv:CustomerOrderManagement
                  - dpv:CustomerRelationshipManagement
                  - dpv:CustomerSolvencyMonitoring
                  - dpv:DataAltruism
                  - dpv:DeliveryOfGoods
                  - dpv:DirectMarketing
                  - dpv:DisputeManagement
                  - dpv:EnforceAccessControl
                  - dpv:EnforceSecurity
                  - dpv:EstablishContractualAgreement
                  - dpv:FraudPreventionAndDetection
                  - dpv:FulfilmentOfContractualObligation
                  - dpv:FulfilmentOfObligation
                  - dpv:HumanResourceManagement
                  - dpv:IdentityAuthentication
                  - dpv:IdentityVerification
                  - dpv:ImproveExistingProductsAndServices
                  - dpv:ImproveHealthcare
                  - dpv:ImproveInternalCRMProcesses
                  - dpv:ImprovePublicServices
                  - dpv:ImproveTransportMobility
                  - dpv:IncreaseServiceRobustness
                  - dpv:InternalResourceOptimisation
                  - dpv:LegalCompliance
                  - dpv:MaintainCreditCheckingDatabase
                  - dpv:MaintainCreditRatingDatabase
                  - dpv:MaintainFraudDatabase
                  - dpv:Marketing
                  - dpv:MemberPartnerManagement
                  - dpv:MisusePreventionAndDetection
                  - dpv:NonCommercialPurpose
                  - dpv:NonCommercialResearch
                  - dpv:OptimisationForConsumer
                  - dpv:OptimisationForController
                  - dpv:OptimiseUserInterface
                  - dpv:OrganisationComplianceManagement
                  - dpv:OrganisationGovernance
                  - dpv:OrganisationRiskManagement
                  - dpv:PaymentManagement
                  - dpv:Personalisation
                  - dpv:PersonalisedAdvertising
                  - dpv:PersonalisedBenefits
                  - dpv:PersonnelHiring
                  - dpv:PersonnelManagement
                  - dpv:PersonnelPayment
                  - dpv:ProtectionOfIPR
                  - dpv:ProtectionOfNationalSecurity
                  - dpv:ProtectionOfPublicSecurity
                  - dpv:ProvideEventRecommendations
                  - dpv:ProvideOfficialStatistics
                  - dpv:ProvidePersonalisedRecommendations
                  - dpv:ProvideProductRecommendations
                  - dpv:PublicBenefit
                  - dpv:PublicPolicyMaking
                  - dpv:PublicRelations
                  - dpv:RecordManagement
                  - dpv:RepairImpairments
                  - dpv:RequestedServiceProvision
                  - dpv:ResearchAndDevelopment
                  - dpv:RightsFulfillment
                  - dpv:ScientificResearch
                  - dpv:SearchFunctionalities
                  - dpv:SellDataToThirdParties
                  - dpv:SellInsightsFromData
                  - dpv:SellProducts
                  - dpv:SellProductsToDataSubject
                  - dpv:ServiceOptimisation
                  - dpv:ServicePersonalisation
                  - dpv:ServiceProvision
                  - dpv:ServiceRegistration
                  - dpv:ServiceUsageAnalytics
                  - dpv:SocialMediaMarketing
                  - dpv:TargetedAdvertising
                  - dpv:TechnicalServiceProvision
                  - dpv:UserInterfacePersonalisation
                  - dpv:VendorManagement
                  - dpv:VendorPayment
                  - dpv:VendorRecordsManagement
                  - dpv:VendorSelectionAssessment
                  - dpv:Verification
                  type: string
                  description: Valid values for the purpose based on W3C Data Privacy Vocabulary v2 https://w3c.github.io/dpv/2.0/dpv/
                scope:
                  type: array
                  items: {}
                  description: 'One or several scopes of the API, as stated in the API that has been purchased. Examples: sim-swap:retrieve-date'
                grantType:
                  type: array
                  items: {}
                  description: 'One or several grantType of the API, as stated in the API that has been purchased. Examples: authorization_code client_credentials urn:ietf:params:oauth:grant-type:token-exchange urn:ietf:params:oauth:grant-type:jwt-bearer urn:ietf:params:oauth:grant-type:saml2-bearer urn:ietf:params:oauth:grant-type:device_code urn:openid:params:grant-type:ciba'
                legalBasis:
                  enum:
                  - dpv:Consent
                  - dpv:Contract
                  - dpv:ContractPerformance
                  - dpv:DataTransferLegalBasis
                  - dpv:EnterIntoContract
                  - dpv:LegalBasis
                  - dpv:LegalObligation
                  - dpv:LegitimateInterest
                  - dpv:LegitimateInterestOfController
                  - dpv:LegitimateInterestOfDataSubject
                  - dpv:LegitimateInterestOfThirdParty
                  - dpv:OfficialAuthorityOfController
                  - dpv:PublicInterest
                  - dpv:VitalInterest
                  - dpv:VitalInterestOfDataSubject
                  - dpv:VitalInterestOfNaturalPerson
                  - dpv:InformedConsent
                  - dpv:DataControllerContract
                  - dpv:ImpliedConsent
                  - dpv:DataSubjectContract
                  - dpv:ExplicitlyExpressedConsent
                  - dpv:UninformedConsent
                  - dpv:DataProcessorContract
                  - dpv:ExpressedConsent
                  - dpv:ThirdPartyContract
                  type: string
                  description: Valid values for Legal Basis based on W3C Data Privacy Vocabulary v2 https://w3c.github.io/dpv/2.0/dpv/
            description: Collection of API grant information that describe the Product. ApiGrantInformation is a structured set of information regarding the grant of access to an API product, detailing its purpose, scope, grant type, and legal basis for usage.
      description: A set of ApiProduct characteristics grouped together by API major version.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/apiVersionDetails
    purpose:
      enum:
      - dpv:AcademicResearch
      - dpv:AccountManagement
      - dpv:Advertising
      - dpv:AgeVerification
      - dpv:CombatClimateChange
      - dpv:CommercialPurpose
      - dpv:CommercialResearch
      - dpv:CommunicationForCustomerCare
      - dpv:CommunicationManagement
      - dpv:CounterMoneyLaundering
      - dpv:Counterterrorism
      - dpv:CreditChecking
      - dpv:CustomerCare
      - dpv:CustomerClaimsManagement
      - dpv:CustomerManagement
      - dpv:CustomerOrderManagement
      - dpv:CustomerRelationshipManagement
      - dpv:CustomerSolvencyMonitoring
      - dpv:DataAltruism
      - dpv:DeliveryOfGoods
      - dpv:DirectMarketing
      - dpv:DisputeManagement
      - dpv:EnforceAccessControl
      - dpv:EnforceSecurity
      - dpv:EstablishContractualAgreement
      - dpv:FraudPreventionAndDetection
      - dpv:FulfilmentOfContractualObligation
      - dpv:FulfilmentOfObligation
      - dpv:HumanResourceManagement
      - dpv:IdentityAuthentication
      - dpv:IdentityVerification
      - dpv:ImproveExistingProductsAndServices
      - dpv:ImproveHealthcare
      - dpv:ImproveInternalCRMProcesses
      - dpv:ImprovePublicServices
      - dpv:ImproveTransportMobility
      - dpv:IncreaseServiceRobustness
      - dpv:InternalResourceOptimisation
      - dpv:LegalCompliance
      - dpv:MaintainCreditCheckingDatabase
      - dpv:MaintainCreditRatingDatabase
      - dpv:MaintainFraudDatabase
      - dpv:Marketing
      - dpv:MemberPartnerManagement
      - dpv:MisusePreventionAndDetection
      - dpv:NonCommercialPurpose
      - dpv:NonCommercialResearch
      - dpv:OptimisationForConsumer
      - dpv:OptimisationForController
      - dpv:OptimiseUserInterface
      - dpv:OrganisationComplianceManagement
      - dpv:OrganisationGovernance
      - dpv:OrganisationRiskManagement
      - dpv:PaymentManagement
      - dpv:Personalisation
      - dpv:PersonalisedAdvertising
      - dpv:PersonalisedBenefits
      - dpv:PersonnelHiring
      - dpv:PersonnelManagement
      - dpv:PersonnelPayment
      - dpv:ProtectionOfIPR
      - dpv:ProtectionOfNationalSecurity
      - dpv:ProtectionOfPublicSecurity
      - dpv:ProvideEventRecommendations
      - dpv:ProvideOfficialStatistics
      - dpv:ProvidePersonalisedRecommendations
      - dpv:ProvideProductRecommendations
      - dpv:PublicBenefit
      - dpv:PublicPolicyMaking
      - dpv:PublicRelations
      - dpv:RecordManagement
      - dpv:RepairImpairments
      - dpv:RequestedServiceProvision
      - dpv:ResearchAndDevelopment
      - dpv:RightsFulfillment
      - dpv:ScientificResearch
      - dpv:SearchFunctionalities
      - dpv:SellDataToThirdParties
      - dpv:SellInsightsFromData
      - dpv:SellProducts
      - dpv:SellProductsToDataSubject
      - dpv:ServiceOptimisation
      - dpv:ServicePersonalisation
      - dpv:ServiceProvision
      - dpv:ServiceRegistration
      - dpv:ServiceUsageAnalytics
      - dpv:SocialMediaMarketing
      - dpv:TargetedAdvertising
      - dpv:TechnicalServiceProvision
      - dpv:UserInterfacePersonalisation
      - dpv:VendorManagement
      - dpv:VendorPayment
      - dpv:VendorRecordsManagement
      - dpv:VendorSelectionAssessment
      - dpv:Verification
      type: string
      description: Valid values for the purpose based on W3C Data Privacy Vocabulary v2 https://w3c.github.io/dpv/2.0/dpv/
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/purpose
    countryCode:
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
        - value:
            type: string
            description: The value of the resource in the ISO 3166-1 Alpha 2 standard
            pattern: '[A-Z]{2}'
            examples:
            - GB
      description: One or several countries where API is operated.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/countryCode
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
          orderId:
            type: string
            description: Unique identifier of a related Order.
          orderItemId:
            type: string
            description: Id of an item of a product order
      description: A reference to the Product Order items that involved this Product.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/productOrderItem
    approvedProductOfferingTermOrCondition:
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
            description: Identifier of the ProductOfferingTermOrCondition.
          name:
            type: string
            description: Identifier of the ProductOfferingTermOrCondition.
          productOfferingTermOrConditionSpecRef:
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
              description: Reference to the ProductOfferingTermOrCondition specification.
              properties:
                version:
                  type: string
                  description: Version of the ProductOfferingTermOrCondition specification.
          productOfferingTermOrConditionApproval:
            type: object
            description: Approval entity for the ProductOfferingTermOrCondition. Exists when Terms or Conditions are approved.
            properties:
              approvalDate:
                type: string
                format: date-time
                description: Date of the approval.
          product:
            type: object
            description: A Product reference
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
          applicationLegalBasisForInputData:
            enum:
            - dpv:Consent
            - dpv:Contract
            - dpv:ContractPerformance
            - dpv:DataTransferLegalBasis
            - dpv:EnterIntoContract
            - dpv:LegalBasis
            - dpv:LegalObligation
            - dpv:LegitimateInterest
            - dpv:LegitimateInterestOfController
            - dpv:LegitimateInterestOfDataSubject
            - dpv:LegitimateInterestOfThirdParty
            - dpv:OfficialAuthorityOfController
            - dpv:PublicInterest
            - dpv:VitalInterest
            - dpv:VitalInterestOfDataSubject
            - dpv:VitalInterestOfNaturalPerson
            - dpv:InformedConsent
            - dpv:DataControllerContract
            - dpv:ImpliedConsent
            - dpv:DataSubjectContract
            - dpv:ExplicitlyExpressedConsent
            - dpv:UninformedConsent
            - dpv:DataProcessorContract
            - dpv:ExpressedConsent
            - dpv:ThirdPartyContract
            type: string
            description: Valid values for Legal Basis based on W3C Data Privacy Vocabulary v2 https://w3c.github.io/dpv/2.0/dpv/
          process:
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
              - processingOperation:
                  type: array
                  items: {}
                  description: operations of the data processing of the API.
                context:
                  allOf:
                  - {}
                  - {}
                dataExportTransitCountry:
                  type: array
                  description: Field to contain all the traceability of the data until the last storage site.
                  items: {}
                dataExportStorageCountry:
                  type: array
                  description: Field to contain all the information related the last data storage site.
                  items: {}
            description: Lists all the operations or 'processing' performed on data by the data consumer.
          purposeReason:
            type: string
            description: Explain the reason justifying the purpose, indicating specifically which is the reason why the API is employed as part of the application's use case.
          userConsentScreenshot:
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
              description: Complements the description of an element (for instance a product) through video, pictures...
              properties:
                content:
                  type: string
                  format: base64
                  description: The actual contents of the attachment object, if embedded, encoded as base64
                mimeType:
                  type: string
                  enum:
                  - application/pdf
                  description: a technical characterization of the attachment content format using IETF Mime Types
                url:
                  type: string
                  description: Uniform Resource Locator, is a web page address (a subset of URI)
      description: Approved Terms or Conditions of the ProductOffering.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/approvedProductOfferingTermOrCondition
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
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/status
    creationDate:
      type: string
      format: date-time
      description: Date and time when the product was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/creationDate
    startDate:
      type: string
      format: date-time
      description: Is the date from which the product starts
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/startDate
    orderDate:
      type: string
      format: date-time
      description: Is the date when the product was ordered
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/orderDate
    terminationDate:
      type: string
      format: date-time
      description: Is the date when the product was terminated
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/terminationDate
    channelPartner:
      type: string
      format: uri
      description: Party role reference. A party role represents the part played by a party in a given context. In TMF this is a PartyRoleRef object; here the NGSI-LD id of the referenced PartyRole entity (urn:ngsi-ld:PartyRole:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/channelPartner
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
      description: Collection of agreement items that involves this Product.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProduct/properties/agreementItem
  type: object
  description: ApiProduct is a specialization of a Product being an instance of an atomic ProductOffering or a ProductSpecification that is realized by an API (the Service). (TM Forum TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1, OpenAPI component ApiProduct; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ApiProduct/schema.json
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

#### ApiProduct NGSI-v2 key-values Example

Here is an example of a ApiProduct in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ApiProduct:33944716-d86f-4122-827b-307d74e6ca50",
  "type": "ApiProduct",
  "tmfType": "ApiProduct",
  "tmfId": "33944716-d86f-4122-827b-307d74e6ca50",
  "creationDate": "2025-01-01T10:02:00.00Z",
  "startDate": "2025-01-01T10:03:00.00Z",
  "status": "active",
  "productOffering": "urn:ngsi-ld:ProductOffering:5e9b10e5-d707-4a16-89d1-687c7f0bf81a",
  "productOrderItem": [
    {
      "@type": "RelatedOrderItem",
      "orderId": "c5c005c5-34f9-4e7d-99df-8a30da246f8b",
      "orderHref": "https://mycsp.com/tmf-api/openGatewayOperateAPIOnboardingAndOrdering/v5/apiProductOrder/c5c005c5-34f9-4e7d-99df-8a30da246f8b",
      "orderItemId": "1",
      "orderItemAction": "add"
    }
  ],
  "productRelationship": [
    {
      "@type": "OpenGatewayProductRelationship",
      "id": "3be31371-2755-43f7-a6f6-380234910b9b",
      "relationshipType": "bundles"
    },
    {
      "@type": "OpenGatewayProductRelationship",
      "id": "fea0c794-d62d-40bb-a9a4-934336194dca",
      "relationshipType": "bundles"
    }
  ],
  "apiName": "",
  "approvedProductOfferingTermOrCondition": [
    {
      "@type": "ProductOfferingTermOrCondition",
      "productOfferingTermOrConditionSpecRef": {
        "@type": "ProductOfferingTermOrConditionSpecRef",
        "id": "5e9b10e5-d707-4a16-89d1-687c7f0bf81a_terms_1",
        "@referredType": "OpenGatewayProductOfferingTermOrConditionSpecification"
      },
      "productOfferingTermOrConditionApproval": {
        "approvalDate": "2023-11-20T00:00:00.000Z"
      }
    }
  ],
  "channelPartner": "urn:ngsi-ld:PartyRole:15",
  "source": "Adapted from the example payload 'Retrieve_an_API_Product_location_verification_bundle_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ApiProduct NGSI-v2 normalized Example

Here is an example of a ApiProduct in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ApiProduct:33944716-d86f-4122-827b-307d74e6ca50",
  "type": "ApiProduct",
  "tmfType": {
    "type": "Text",
    "value": "ApiProduct"
  },
  "tmfId": {
    "type": "Text",
    "value": "33944716-d86f-4122-827b-307d74e6ca50"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2025-01-01T10:02:00.00Z"
  },
  "startDate": {
    "type": "DateTime",
    "value": "2025-01-01T10:03:00.00Z"
  },
  "status": {
    "type": "Text",
    "value": "active"
  },
  "productOffering": {
    "type": "URL",
    "value": "urn:ngsi-ld:ProductOffering:5e9b10e5-d707-4a16-89d1-687c7f0bf81a"
  },
  "productOrderItem": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "RelatedOrderItem",
        "orderId": "c5c005c5-34f9-4e7d-99df-8a30da246f8b",
        "orderHref": "https://mycsp.com/tmf-api/openGatewayOperateAPIOnboardingAndOrdering/v5/apiProductOrder/c5c005c5-34f9-4e7d-99df-8a30da246f8b",
        "orderItemId": "1",
        "orderItemAction": "add"
      }
    ]
  },
  "productRelationship": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "OpenGatewayProductRelationship",
        "id": "3be31371-2755-43f7-a6f6-380234910b9b",
        "relationshipType": "bundles"
      },
      {
        "@type": "OpenGatewayProductRelationship",
        "id": "fea0c794-d62d-40bb-a9a4-934336194dca",
        "relationshipType": "bundles"
      }
    ]
  },
  "apiName": {
    "type": "Text",
    "value": ""
  },
  "approvedProductOfferingTermOrCondition": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "ProductOfferingTermOrCondition",
        "productOfferingTermOrConditionSpecRef": {
          "@type": "ProductOfferingTermOrConditionSpecRef",
          "id": "5e9b10e5-d707-4a16-89d1-687c7f0bf81a_terms_1",
          "@referredType": "OpenGatewayProductOfferingTermOrConditionSpecification"
        },
        "productOfferingTermOrConditionApproval": {
          "approvalDate": "2023-11-20T00:00:00.000Z"
        }
      }
    ]
  },
  "channelPartner": {
    "type": "URL",
    "value": "urn:ngsi-ld:PartyRole:15"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Retrieve_an_API_Product_location_verification_bundle_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ApiProduct NGSI-LD key-values Example

Here is an example of a ApiProduct in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ApiProduct:33944716-d86f-4122-827b-307d74e6ca50",
  "type": "ApiProduct",
  "tmfType": "ApiProduct",
  "tmfId": "33944716-d86f-4122-827b-307d74e6ca50",
  "creationDate": "2025-01-01T10:02:00.00Z",
  "startDate": "2025-01-01T10:03:00.00Z",
  "status": "active",
  "productOffering": "urn:ngsi-ld:ProductOffering:5e9b10e5-d707-4a16-89d1-687c7f0bf81a",
  "productOrderItem": [
    {
      "@type": "RelatedOrderItem",
      "orderId": "c5c005c5-34f9-4e7d-99df-8a30da246f8b",
      "orderHref": "https://mycsp.com/tmf-api/openGatewayOperateAPIOnboardingAndOrdering/v5/apiProductOrder/c5c005c5-34f9-4e7d-99df-8a30da246f8b",
      "orderItemId": "1",
      "orderItemAction": "add"
    }
  ],
  "productRelationship": [
    {
      "@type": "OpenGatewayProductRelationship",
      "id": "3be31371-2755-43f7-a6f6-380234910b9b",
      "relationshipType": "bundles"
    },
    {
      "@type": "OpenGatewayProductRelationship",
      "id": "fea0c794-d62d-40bb-a9a4-934336194dca",
      "relationshipType": "bundles"
    }
  ],
  "apiName": "",
  "approvedProductOfferingTermOrCondition": [
    {
      "@type": "ProductOfferingTermOrCondition",
      "productOfferingTermOrConditionSpecRef": {
        "@type": "ProductOfferingTermOrConditionSpecRef",
        "id": "5e9b10e5-d707-4a16-89d1-687c7f0bf81a_terms_1",
        "@referredType": "OpenGatewayProductOfferingTermOrConditionSpecification"
      },
      "productOfferingTermOrConditionApproval": {
        "approvalDate": "2023-11-20T00:00:00.000Z"
      }
    }
  ],
  "channelPartner": "urn:ngsi-ld:PartyRole:15",
  "source": "Adapted from the example payload 'Retrieve_an_API_Product_location_verification_bundle_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ApiProduct/context.jsonld"
  ]
}
```

</details>

#### ApiProduct NGSI-LD normalized Example

Here is an example of a ApiProduct in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ApiProduct:33944716-d86f-4122-827b-307d74e6ca50",
  "type": "ApiProduct",
  "tmfType": {
    "type": "Property",
    "value": "ApiProduct"
  },
  "tmfId": {
    "type": "Property",
    "value": "33944716-d86f-4122-827b-307d74e6ca50"
  },
  "creationDate": {
    "type": "Property",
    "value": "2025-01-01T10:02:00.00Z"
  },
  "startDate": {
    "type": "Property",
    "value": "2025-01-01T10:03:00.00Z"
  },
  "status": {
    "type": "Property",
    "value": "active"
  },
  "productOffering": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ProductOffering:5e9b10e5-d707-4a16-89d1-687c7f0bf81a"
  },
  "productOrderItem": {
    "type": "Property",
    "value": [
      {
        "@type": "RelatedOrderItem",
        "orderId": "c5c005c5-34f9-4e7d-99df-8a30da246f8b",
        "orderHref": "https://mycsp.com/tmf-api/openGatewayOperateAPIOnboardingAndOrdering/v5/apiProductOrder/c5c005c5-34f9-4e7d-99df-8a30da246f8b",
        "orderItemId": "1",
        "orderItemAction": "add"
      }
    ]
  },
  "productRelationship": {
    "type": "Property",
    "value": [
      {
        "@type": "OpenGatewayProductRelationship",
        "id": "3be31371-2755-43f7-a6f6-380234910b9b",
        "relationshipType": "bundles"
      },
      {
        "@type": "OpenGatewayProductRelationship",
        "id": "fea0c794-d62d-40bb-a9a4-934336194dca",
        "relationshipType": "bundles"
      }
    ]
  },
  "apiName": {
    "type": "Property",
    "value": ""
  },
  "approvedProductOfferingTermOrCondition": {
    "type": "Property",
    "value": [
      {
        "@type": "ProductOfferingTermOrCondition",
        "productOfferingTermOrConditionSpecRef": {
          "@type": "ProductOfferingTermOrConditionSpecRef",
          "id": "5e9b10e5-d707-4a16-89d1-687c7f0bf81a_terms_1",
          "@referredType": "OpenGatewayProductOfferingTermOrConditionSpecification"
        },
        "productOfferingTermOrConditionApproval": {
          "approvalDate": "2023-11-20T00:00:00.000Z"
        }
      }
    ]
  },
  "channelPartner": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PartyRole:15"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Retrieve_an_API_Product_location_verification_bundle_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ApiProduct/context.jsonld"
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

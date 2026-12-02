<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CheckProductConfiguration
=================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **CheckProductConfiguration is is used to create a task that check validity of product configuration(s). (TM Forum TMF760 ProductConfiguration 5.0.0, OpenAPI component CheckProductConfiguration; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:CheckProductConfiguration:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CheckProductConfiguration'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'CheckProductConfiguration' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:CheckProductConfiguration:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `channel[object]`: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc. Model: [https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/channel](https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/channel)
- `relatedParty[array]`: Party playing a role for this configuration, e.g. a customer, prospect, employee. Model: [https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/relatedParty](https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/relatedParty)
- `contextEntity[*]`: Entity reference schema to be use for all entityRef class. Model: [https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/contextEntity](https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/contextEntity)
- `contextCharacteristic[array]`: contextCharacteristic is a list of characteristics providing additional contextual information required to check validity of product configurations(s) and are not included in channel and relatedParty. Model: [https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/contextCharacteristic](https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/contextCharacteristic)
- `instantSync[boolean]`: An indicator which when the value is true means that requester expects to get configuration result immediately in the response. If the indicator is true then the response code of 200 indicates the operation is successful otherwise a task is created with a response 201. Model: [https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/instantSync](https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/instantSync)
- `provideAlternatives[boolean]`: An indicator which when the value is true means that alternative solutions should be provided. Model: [https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/provideAlternatives](https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/provideAlternatives)
- `state[string]`: Possible values for the state of a task. Model: [https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/state](https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/state)
- `checkProductConfigurationItem[array]`: CheckProductConfigurationItem is a list of product configuration items representing the input and the output of the check product configuration API. Model: [https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/checkProductConfigurationItem](https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/checkProductConfigurationItem)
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
CheckProductConfiguration:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:CheckProductConfiguration:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - CheckProductConfiguration
      description: NGSI-LD Entity type. It must be equal to 'CheckProductConfiguration'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''CheckProductConfiguration'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:CheckProductConfiguration:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    channel:
      type: object
      description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/channel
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
      description: Party playing a role for this configuration, e.g. a customer, prospect, employee.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/relatedParty
    contextEntity:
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
      description: Entity reference schema to be use for all entityRef class.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/contextEntity
    contextCharacteristic:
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
      description: contextCharacteristic is a list of characteristics providing additional contextual information required to check validity of product configurations(s) and are not included in channel and relatedParty.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/contextCharacteristic
    instantSync:
      type: boolean
      description: An indicator which when the value is true means that requester expects to get configuration result immediately in the response. If the indicator is true then the response code of 200 indicates the operation is successful otherwise a task is created with a response 201.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/instantSync
    provideAlternatives:
      type: boolean
      description: An indicator which when the value is true means that alternative solutions should be provided.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/provideAlternatives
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
        model: https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/state
    checkProductConfigurationItem:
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
            description: Identifier of the ProductConfigurationItem (generally it is a sequence number 01, 02, 03,...)
          state:
            type: string
            description: 'State of the CheckProductConfiguration item (e.g.: accepted, rejected).'
          stateReason:
            type: array
            description: 'List of human readable reasons fot the current state of the check product configuration computation (e.g.: Configured product is missing a characteristic value ''Bandwidh'').'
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
              - code:
                  type: string
                  description: State reason code.
                label:
                  type: string
                  description: State reason label.
          contextItem:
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
              description: Describes a specific item contained in a parent element
              properties:
                name:
                  type: string
                  description: Name of the related entity.
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
                entityHref:
                  type: string
                  description: Hypertext Reference of the parent element.
                entityId:
                  type: string
                  description: Unique identifier of the parent element.
                itemId:
                  type: string
                  description: Unique identifier of the considered item.
          productConfigurationItemRelationship:
            type: array
            description: ProductConfigurationItemRelationship is a list of product configuration item(s) related to the ProductConfigurationItem from the same CheckProductConfiguration. Relationship may represent a bundle, an add-on etc.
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
                  description: Id of the related ProductConfiguration item (must be in the same CheckProductConfiguration or QueryProductConfiguration)
                relationshipType:
                  type: string
                  description: Relationship type as relies on, bundles, etc...
          productConfigurationItem:
            type: array
            description: ProductConfigurationItem is a list of product configuration items contained in the ProductConfigurationItem.
            items:
              $ref: '#/$defs/CheckProductConfigurationItem'
          productConfiguration:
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
              description: A product configuration is used to drive the configuration of a selected product offering or product in a given context (cart, quote, product order etc.).
              properties:
                id:
                  type: string
                  description: Either an index or a unique identifier for a ProductConfiguration.
                version:
                  type: string
                  description: Used only in the case of id being a unique identifier.
                quantity:
                  type: number
                  description: Quantity of identical Product Configuration chosen by API client.
                isSelectable:
                  type: boolean
                  description: A flag indicating whether the Product Configuration (associated with product/productOffering) can be selected - configured by the client
                isSelected:
                  type: boolean
                  description: A flag indicating whether the Product Configuration is selected by API client
                isVisible:
                  type: boolean
                  description: A flag indicating whether the Product Configuration is visible by API client and presented to the end-user.
                productOffering:
                  allOf:
                  - $ref: '#/$defs/EntityRef'
                  - type: object
                    description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information.
                    properties:
                      version:
                        type: string
                        description: Version of the product offering
                productSpecification:
                  allOf:
                  - $ref: '#/$defs/EntityRef'
                  - type: object
                    description: ProductSpecification reference. A product Specification represents entities that are orderable from the provider of the catalog.
                    properties:
                      version:
                        type: string
                        description: Version of the product specification
                      targetProductSchema:
                        $ref: '#/$defs/TargetProductSchema'
                product:
                  type: object
                  description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Product entity and not the ProductRefOrValue class itself
                  anyOf:
                  - $ref: '#/$defs/Product'
                  - $ref: '#/$defs/ProductRef'
                bundledProductOfferingOption:
                  allOf:
                  - $ref: '#/$defs/Extensible'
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
                bundledGroupProductOffering:
                  allOf:
                  - $ref: '#/$defs/Extensible'
                  - type: object
                    description: A group of product offerings that can be chosen for instantiation of children of the parent product offering, for example a list of channels for selection under a TV offering. Sometimes known as Selection Group. The group can also hierarchically contain other groups
                    properties:
                      id:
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
                        items: {}
                        description: Child offerings, from which instances can be created as direct or hierarchically indirect children of the parent offering.
                      bundledGroupProductOffering:
                        type: array
                        items: {}
                        description: Child groups of product offerings, to enable hierarchical sub-grouping.
                      bundledGroupProductOfferingOption:
                        $ref: '#/$defs/BundledGroupProductOfferingOption'
                policy:
                  type: array
                  description: Relevant policies used to compute the product configuration.
                  items:
                    allOf:
                    - {}
                    - {}
                configurationAction:
                  type: array
                  description: A list of allowed actions or a list of selected actions.
                  items:
                    allOf:
                    - {}
                    - {}
                configurationTerm:
                  type: array
                  description: A list of allowed terms or a list of selected terms.
                  items:
                    allOf:
                    - {}
                    - {}
                configurationPrice:
                  type: array
                  description: List of prices of the product configuration. Prices are computed based on product configuration, selected characteristic values, selected bundled offerings, terms etc.
                  items:
                    allOf:
                    - {}
                    - {}
                configurationCharacteristic:
                  type: array
                  description: List of characteristics of the product configuration. Each may correspond 1-1 to product/productSpecification characteristics.
                  items:
                    allOf:
                    - {}
                    - {}
                productConfiguration:
                  type: array
                  description: List of the child product configurations. The list may include product configurations computed based on bundled product specifications.
                  items:
                    $ref: '#/$defs/ProductConfiguration'
          alternateProductConfigurationProposal:
            type: array
            description: A list of alternative product configurations proposed to the requester of the check product configuration operation. The list may be populated in case product configuration was rejected.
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
                  description: Either an index or a unique identifier for a ProductConfiguration.
                version:
                  type: string
                  description: Used only in the case of id being a unique identifier.
                quantity:
                  type: number
                  description: Quantity of identical Product Configuration chosen by API client.
                isSelectable:
                  type: boolean
                  description: A flag indicating whether the Product Configuration (associated with product/productOffering) can be selected - configured by the client
                isSelected:
                  type: boolean
                  description: A flag indicating whether the Product Configuration is selected by API client
                isVisible:
                  type: boolean
                  description: A flag indicating whether the Product Configuration is visible by API client and presented to the end-user.
                productOffering:
                  allOf:
                  - {}
                  - {}
                productSpecification:
                  allOf:
                  - {}
                  - {}
                product:
                  type: object
                  description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Product entity and not the ProductRefOrValue class itself
                  anyOf:
                  - {}
                  - {}
                bundledProductOfferingOption:
                  allOf:
                  - {}
                  - {}
                bundledGroupProductOffering:
                  allOf:
                  - {}
                  - {}
                policy:
                  type: array
                  description: Relevant policies used to compute the product configuration.
                  items: {}
                configurationAction:
                  type: array
                  description: A list of allowed actions or a list of selected actions.
                  items: {}
                configurationTerm:
                  type: array
                  description: A list of allowed terms or a list of selected terms.
                  items: {}
                configurationPrice:
                  type: array
                  description: List of prices of the product configuration. Prices are computed based on product configuration, selected characteristic values, selected bundled offerings, terms etc.
                  items: {}
                configurationCharacteristic:
                  type: array
                  description: List of characteristics of the product configuration. Each may correspond 1-1 to product/productSpecification characteristics.
                  items: {}
                productConfiguration:
                  type: array
                  description: List of the child product configurations. The list may include product configurations computed based on bundled product specifications.
                  items: {}
      description: CheckProductConfigurationItem is a list of product configuration items representing the input and the output of the check product configuration API.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF760_ProductConfigurationManagement/blob/v5.0.0/TMF760-ProductConfiguration-v5.0.0.oas.yaml#/components/schemas/CheckProductConfiguration/properties/checkProductConfigurationItem
  type: object
  description: CheckProductConfiguration is is used to create a task that check validity of product configuration(s). (TM Forum TMF760 ProductConfiguration 5.0.0, OpenAPI component CheckProductConfiguration; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CheckProductConfiguration/schema.json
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

#### CheckProductConfiguration NGSI-v2 key-values Example

Here is an example of a CheckProductConfiguration in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CheckProductConfiguration:456",
  "type": "CheckProductConfiguration",
  "tmfType": "CheckProductConfiguration",
  "tmfId": "456",
  "state": "done",
  "channel": {
    "id": "4407",
    "href": "https://host:port/tmf-api/salesChannelManagement/v5/channel/4407",
    "name": "Assisted Channel",
    "@referredType": "SalesChannel",
    "@type": "ChannelRef"
  },
  "relatedParty": [
    {
      "role": "prospect",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "id": "456",
        "href": "https://host:port/partyManagement/v5/party/456",
        "@referredType": "Individual"
      }
    }
  ],
  "contextEntity": {
    "id": "3472",
    "href": "https://host:port/quoteManagement/v5/quote/3472",
    "name": "March 2019 Order",
    "@type": "EntityRef",
    "@referredType": "Quote"
  },
  "contextCharacteristic": [
    {
      "name": "salesModel",
      "valueType": "string",
      "value": "B2C",
      "@type": "StringCharacteristic"
    }
  ],
  "checkProductConfigurationItem": [
    {
      "@type": "CheckProductConfigurationItem",
      "id": "01",
      "state": "approved",
      "contextItem": {
        "name": "Quote item 01",
        "itemId": "01",
        "entityId": "3472",
        "entityHref": "https://host:port/quoteManagement/v5/quote/3472",
        "@type": "ItemRef",
        "@referredType": "QuoteItem"
      },
      "productConfiguration": {
        "@type": "ProductConfiguration",
        "productOffering": {
          "id": "14305",
          "href": "https://host:port/productCatalogManagement/v5/productOffering/14305",
          "name": "Mobile Handset",
          "@type": "ProductOfferingRef"
        },
        "configurationAction": [
          {
            "@type": "ConfigurationAction",
            "action": "add",
            "description": "Add new product",
            "isSelected": true
          }
        ],
        "configurationTerm": [
          {
            "@type": "ConfigurationTerm",
            "name": "12 month contract",
            "isSelectable": true,
            "isSelected": false
          },
          {
            "@type": "ConfigurationTerm",
            "name": "24 month contract",
            "isSelectable": true,
            "isSelected": false
          }
        ],
        "configurationCharacteristic": [
          {
            "@type": "ConfigurationCharacteristic",
            "id": "77",
            "name": "Color",
            "valueType": "string",
            "minCardinality": 1,
            "maxCardinality": 1,
            "isConfigurable": true,
            "isVisible": true,
            "configurationCharacteristicValue": [
              {
                "@type": "ConfigurationCharacteristicValue",
                "isSelectable": true,
                "isSelected": true,
                "isVisible": true,
                "characteristicValue": {
                  "name": "Color",
                  "value": "Blue",
                  "@type": "StringCharacteristic"
                }
              },
              {
                "@type": "ConfigurationCharacteristicValue",
                "isSelectable": true,
                "isSelected": false,
                "isVisible": true,
                "characteristicValue": {
                  "name": "Color",
                  "value": "Red",
                  "@type": "StringCharacteristic"
                }
              }
            ]
          }
        ],
        "configurationPrice": [
          {
            "@type": "ConfigurationPrice",
            "name": "Blue phone price",
            "priceType": "oneTimeCharge",
            "productOfferingPrice": {
              "id": "1747",
              "href": "https://host:port/tmf-api/productCatalogManagement/v5/productOfferingPrice/1747",
              "name": "One time charge for Blue Mobile Handset",
              "@referredType": "ProductOfferingPrice",
              "@type": "ProductOfferingPrice"
            },
            "price": {
              "taxRate": 22,
              "@type": "Price",
              "dutyFreeAmount": {
                "unit": "EUR",
                "value": 100,
                "@type": "Money"
              },
              "taxIncludedAmount": {
                "unit": "EUR",
                "value": 122,
                "@type": "Money"
              }
            }
          }
        ],
        "product": {
          "@type": "Product",
          "productOffering": {
            "id": "14305",
            "href": "https://host:port/productCatalogManagement/v5/productOffering/14305",
            "name": "Mobile Handset",
            "@type": "ProductOfferingRef"
          },
          "productCharacteristic": [
            {
              "name": "Color",
              "value": "Blue",
              "@type": "StringCharacteristic"
            }
          ],
          "productPrice": [
            {
              "name": "Blue phone price",
              "priceType": "oneTimeCharge",
              "productOfferingPrice": {
                "id": "1747",
                "href": "https://host:port/tmf-api/productCatalogManagement/v5/productOfferingPrice/1747",
                "name": "One time charge for Blue Mobile Handset",
                "@referredType": "ProductOfferingPrice",
                "@type": "ProductOfferingPrice"
              },
              "price": {
                "taxRate": 22,
                "@type": "Price",
                "dutyFreeAmount": {
                  "unit": "EUR",
                  "value": 100,
                  "@type": "Money"
                },
                "taxIncludedAmount": {
                  "unit": "EUR",
                  "value": 122,
                  "@type": "Money"
                }
              },
              "@type": "ProductPrice"
            }
          ]
        }
      }
    }
  ],
  "source": "Adapted from the example payload 'CheckProductConfiguration_retrieve_example_response' of the TMF760 ProductConfiguration 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### CheckProductConfiguration NGSI-v2 normalized Example

Here is an example of a CheckProductConfiguration in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CheckProductConfiguration:456",
  "type": "CheckProductConfiguration",
  "tmfType": {
    "type": "Text",
    "value": "CheckProductConfiguration"
  },
  "tmfId": {
    "type": "Text",
    "value": "456"
  },
  "state": {
    "type": "Text",
    "value": "done"
  },
  "channel": {
    "type": "StructuredValue",
    "value": {
      "id": "4407",
      "href": "https://host:port/tmf-api/salesChannelManagement/v5/channel/4407",
      "name": "Assisted Channel",
      "@referredType": "SalesChannel",
      "@type": "ChannelRef"
    }
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "prospect",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "id": "456",
          "href": "https://host:port/partyManagement/v5/party/456",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "contextEntity": {
    "type": "StructuredValue",
    "value": {
      "id": "3472",
      "href": "https://host:port/quoteManagement/v5/quote/3472",
      "name": "March 2019 Order",
      "@type": "EntityRef",
      "@referredType": "Quote"
    }
  },
  "contextCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "salesModel",
        "valueType": "string",
        "value": "B2C",
        "@type": "StringCharacteristic"
      }
    ]
  },
  "checkProductConfigurationItem": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "CheckProductConfigurationItem",
        "id": "01",
        "state": "approved",
        "contextItem": {
          "name": "Quote item 01",
          "itemId": "01",
          "entityId": "3472",
          "entityHref": "https://host:port/quoteManagement/v5/quote/3472",
          "@type": "ItemRef",
          "@referredType": "QuoteItem"
        },
        "productConfiguration": {
          "@type": "ProductConfiguration",
          "productOffering": {
            "id": "14305",
            "href": "https://host:port/productCatalogManagement/v5/productOffering/14305",
            "name": "Mobile Handset",
            "@type": "ProductOfferingRef"
          },
          "configurationAction": [
            {
              "@type": "ConfigurationAction",
              "action": "add",
              "description": "Add new product",
              "isSelected": true
            }
          ],
          "configurationTerm": [
            {
              "@type": "ConfigurationTerm",
              "name": "12 month contract",
              "isSelectable": true,
              "isSelected": false
            },
            {
              "@type": "ConfigurationTerm",
              "name": "24 month contract",
              "isSelectable": true,
              "isSelected": false
            }
          ],
          "configurationCharacteristic": [
            {
              "@type": "ConfigurationCharacteristic",
              "id": "77",
              "name": "Color",
              "valueType": "string",
              "minCardinality": 1,
              "maxCardinality": 1,
              "isConfigurable": true,
              "isVisible": true,
              "configurationCharacteristicValue": [
                {
                  "@type": "ConfigurationCharacteristicValue",
                  "isSelectable": true,
                  "isSelected": true,
                  "isVisible": true,
                  "characteristicValue": {
                    "name": "Color",
                    "value": "Blue",
                    "@type": "StringCharacteristic"
                  }
                },
                {
                  "@type": "ConfigurationCharacteristicValue",
                  "isSelectable": true,
                  "isSelected": false,
                  "isVisible": true,
                  "characteristicValue": {
                    "name": "Color",
                    "value": "Red",
                    "@type": "StringCharacteristic"
                  }
                }
              ]
            }
          ],
          "configurationPrice": [
            {
              "@type": "ConfigurationPrice",
              "name": "Blue phone price",
              "priceType": "oneTimeCharge",
              "productOfferingPrice": {
                "id": "1747",
                "href": "https://host:port/tmf-api/productCatalogManagement/v5/productOfferingPrice/1747",
                "name": "One time charge for Blue Mobile Handset",
                "@referredType": "ProductOfferingPrice",
                "@type": "ProductOfferingPrice"
              },
              "price": {
                "taxRate": 22,
                "@type": "Price",
                "dutyFreeAmount": {
                  "unit": "EUR",
                  "value": 100,
                  "@type": "Money"
                },
                "taxIncludedAmount": {
                  "unit": "EUR",
                  "value": 122,
                  "@type": "Money"
                }
              }
            }
          ],
          "product": {
            "@type": "Product",
            "productOffering": {
              "id": "14305",
              "href": "https://host:port/productCatalogManagement/v5/productOffering/14305",
              "name": "Mobile Handset",
              "@type": "ProductOfferingRef"
            },
            "productCharacteristic": [
              {
                "name": "Color",
                "value": "Blue",
                "@type": "StringCharacteristic"
              }
            ],
            "productPrice": [
              {
                "name": "Blue phone price",
                "priceType": "oneTimeCharge",
                "productOfferingPrice": {
                  "id": "1747",
                  "href": "https://host:port/tmf-api/productCatalogManagement/v5/productOfferingPrice/1747",
                  "name": "One time charge for Blue Mobile Handset",
                  "@referredType": "ProductOfferingPrice",
                  "@type": "ProductOfferingPrice"
                },
                "price": {
                  "taxRate": 22,
                  "@type": "Price",
                  "dutyFreeAmount": {
                    "unit": "EUR",
                    "value": 100,
                    "@type": "Money"
                  },
                  "taxIncludedAmount": {
                    "unit": "EUR",
                    "value": 122,
                    "@type": "Money"
                  }
                },
                "@type": "ProductPrice"
              }
            ]
          }
        }
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'CheckProductConfiguration_retrieve_example_response' of the TMF760 ProductConfiguration 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### CheckProductConfiguration NGSI-LD key-values Example

Here is an example of a CheckProductConfiguration in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CheckProductConfiguration:456",
  "type": "CheckProductConfiguration",
  "tmfType": "CheckProductConfiguration",
  "tmfId": "456",
  "state": "done",
  "channel": {
    "id": "4407",
    "href": "https://host:port/tmf-api/salesChannelManagement/v5/channel/4407",
    "name": "Assisted Channel",
    "@referredType": "SalesChannel",
    "@type": "ChannelRef"
  },
  "relatedParty": [
    {
      "role": "prospect",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "id": "456",
        "href": "https://host:port/partyManagement/v5/party/456",
        "@referredType": "Individual"
      }
    }
  ],
  "contextEntity": {
    "id": "3472",
    "href": "https://host:port/quoteManagement/v5/quote/3472",
    "name": "March 2019 Order",
    "@type": "EntityRef",
    "@referredType": "Quote"
  },
  "contextCharacteristic": [
    {
      "name": "salesModel",
      "valueType": "string",
      "value": "B2C",
      "@type": "StringCharacteristic"
    }
  ],
  "checkProductConfigurationItem": [
    {
      "@type": "CheckProductConfigurationItem",
      "id": "01",
      "state": "approved",
      "contextItem": {
        "name": "Quote item 01",
        "itemId": "01",
        "entityId": "3472",
        "entityHref": "https://host:port/quoteManagement/v5/quote/3472",
        "@type": "ItemRef",
        "@referredType": "QuoteItem"
      },
      "productConfiguration": {
        "@type": "ProductConfiguration",
        "productOffering": {
          "id": "14305",
          "href": "https://host:port/productCatalogManagement/v5/productOffering/14305",
          "name": "Mobile Handset",
          "@type": "ProductOfferingRef"
        },
        "configurationAction": [
          {
            "@type": "ConfigurationAction",
            "action": "add",
            "description": "Add new product",
            "isSelected": true
          }
        ],
        "configurationTerm": [
          {
            "@type": "ConfigurationTerm",
            "name": "12 month contract",
            "isSelectable": true,
            "isSelected": false
          },
          {
            "@type": "ConfigurationTerm",
            "name": "24 month contract",
            "isSelectable": true,
            "isSelected": false
          }
        ],
        "configurationCharacteristic": [
          {
            "@type": "ConfigurationCharacteristic",
            "id": "77",
            "name": "Color",
            "valueType": "string",
            "minCardinality": 1,
            "maxCardinality": 1,
            "isConfigurable": true,
            "isVisible": true,
            "configurationCharacteristicValue": [
              {
                "@type": "ConfigurationCharacteristicValue",
                "isSelectable": true,
                "isSelected": true,
                "isVisible": true,
                "characteristicValue": {
                  "name": "Color",
                  "value": "Blue",
                  "@type": "StringCharacteristic"
                }
              },
              {
                "@type": "ConfigurationCharacteristicValue",
                "isSelectable": true,
                "isSelected": false,
                "isVisible": true,
                "characteristicValue": {
                  "name": "Color",
                  "value": "Red",
                  "@type": "StringCharacteristic"
                }
              }
            ]
          }
        ],
        "configurationPrice": [
          {
            "@type": "ConfigurationPrice",
            "name": "Blue phone price",
            "priceType": "oneTimeCharge",
            "productOfferingPrice": {
              "id": "1747",
              "href": "https://host:port/tmf-api/productCatalogManagement/v5/productOfferingPrice/1747",
              "name": "One time charge for Blue Mobile Handset",
              "@referredType": "ProductOfferingPrice",
              "@type": "ProductOfferingPrice"
            },
            "price": {
              "taxRate": 22,
              "@type": "Price",
              "dutyFreeAmount": {
                "unit": "EUR",
                "value": 100,
                "@type": "Money"
              },
              "taxIncludedAmount": {
                "unit": "EUR",
                "value": 122,
                "@type": "Money"
              }
            }
          }
        ],
        "product": {
          "@type": "Product",
          "productOffering": {
            "id": "14305",
            "href": "https://host:port/productCatalogManagement/v5/productOffering/14305",
            "name": "Mobile Handset",
            "@type": "ProductOfferingRef"
          },
          "productCharacteristic": [
            {
              "name": "Color",
              "value": "Blue",
              "@type": "StringCharacteristic"
            }
          ],
          "productPrice": [
            {
              "name": "Blue phone price",
              "priceType": "oneTimeCharge",
              "productOfferingPrice": {
                "id": "1747",
                "href": "https://host:port/tmf-api/productCatalogManagement/v5/productOfferingPrice/1747",
                "name": "One time charge for Blue Mobile Handset",
                "@referredType": "ProductOfferingPrice",
                "@type": "ProductOfferingPrice"
              },
              "price": {
                "taxRate": 22,
                "@type": "Price",
                "dutyFreeAmount": {
                  "unit": "EUR",
                  "value": 100,
                  "@type": "Money"
                },
                "taxIncludedAmount": {
                  "unit": "EUR",
                  "value": 122,
                  "@type": "Money"
                }
              },
              "@type": "ProductPrice"
            }
          ]
        }
      }
    }
  ],
  "source": "Adapted from the example payload 'CheckProductConfiguration_retrieve_example_response' of the TMF760 ProductConfiguration 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CheckProductConfiguration/context.jsonld"
  ]
}
```

</details>

#### CheckProductConfiguration NGSI-LD normalized Example

Here is an example of a CheckProductConfiguration in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CheckProductConfiguration:456",
  "type": "CheckProductConfiguration",
  "tmfType": {
    "type": "Property",
    "value": "CheckProductConfiguration"
  },
  "tmfId": {
    "type": "Property",
    "value": "456"
  },
  "state": {
    "type": "Property",
    "value": "done"
  },
  "channel": {
    "type": "Property",
    "value": {
      "id": "4407",
      "href": "https://host:port/tmf-api/salesChannelManagement/v5/channel/4407",
      "name": "Assisted Channel",
      "@referredType": "SalesChannel",
      "@type": "ChannelRef"
    }
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "prospect",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "id": "456",
          "href": "https://host:port/partyManagement/v5/party/456",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "contextEntity": {
    "type": "Property",
    "value": {
      "id": "3472",
      "href": "https://host:port/quoteManagement/v5/quote/3472",
      "name": "March 2019 Order",
      "@type": "EntityRef",
      "@referredType": "Quote"
    }
  },
  "contextCharacteristic": {
    "type": "Property",
    "value": [
      {
        "name": "salesModel",
        "valueType": "string",
        "value": "B2C",
        "@type": "StringCharacteristic"
      }
    ]
  },
  "checkProductConfigurationItem": {
    "type": "Property",
    "value": [
      {
        "@type": "CheckProductConfigurationItem",
        "id": "01",
        "state": "approved",
        "contextItem": {
          "name": "Quote item 01",
          "itemId": "01",
          "entityId": "3472",
          "entityHref": "https://host:port/quoteManagement/v5/quote/3472",
          "@type": "ItemRef",
          "@referredType": "QuoteItem"
        },
        "productConfiguration": {
          "@type": "ProductConfiguration",
          "productOffering": {
            "id": "14305",
            "href": "https://host:port/productCatalogManagement/v5/productOffering/14305",
            "name": "Mobile Handset",
            "@type": "ProductOfferingRef"
          },
          "configurationAction": [
            {
              "@type": "ConfigurationAction",
              "action": "add",
              "description": "Add new product",
              "isSelected": true
            }
          ],
          "configurationTerm": [
            {
              "@type": "ConfigurationTerm",
              "name": "12 month contract",
              "isSelectable": true,
              "isSelected": false
            },
            {
              "@type": "ConfigurationTerm",
              "name": "24 month contract",
              "isSelectable": true,
              "isSelected": false
            }
          ],
          "configurationCharacteristic": [
            {
              "@type": "ConfigurationCharacteristic",
              "id": "77",
              "name": "Color",
              "valueType": "string",
              "minCardinality": 1,
              "maxCardinality": 1,
              "isConfigurable": true,
              "isVisible": true,
              "configurationCharacteristicValue": [
                {
                  "@type": "ConfigurationCharacteristicValue",
                  "isSelectable": true,
                  "isSelected": true,
                  "isVisible": true,
                  "characteristicValue": {
                    "name": "Color",
                    "value": "Blue",
                    "@type": "StringCharacteristic"
                  }
                },
                {
                  "@type": "ConfigurationCharacteristicValue",
                  "isSelectable": true,
                  "isSelected": false,
                  "isVisible": true,
                  "characteristicValue": {
                    "name": "Color",
                    "value": "Red",
                    "@type": "StringCharacteristic"
                  }
                }
              ]
            }
          ],
          "configurationPrice": [
            {
              "@type": "ConfigurationPrice",
              "name": "Blue phone price",
              "priceType": "oneTimeCharge",
              "productOfferingPrice": {
                "id": "1747",
                "href": "https://host:port/tmf-api/productCatalogManagement/v5/productOfferingPrice/1747",
                "name": "One time charge for Blue Mobile Handset",
                "@referredType": "ProductOfferingPrice",
                "@type": "ProductOfferingPrice"
              },
              "price": {
                "taxRate": 22,
                "@type": "Price",
                "dutyFreeAmount": {
                  "unit": "EUR",
                  "value": 100,
                  "@type": "Money"
                },
                "taxIncludedAmount": {
                  "unit": "EUR",
                  "value": 122,
                  "@type": "Money"
                }
              }
            }
          ],
          "product": {
            "@type": "Product",
            "productOffering": {
              "id": "14305",
              "href": "https://host:port/productCatalogManagement/v5/productOffering/14305",
              "name": "Mobile Handset",
              "@type": "ProductOfferingRef"
            },
            "productCharacteristic": [
              {
                "name": "Color",
                "value": "Blue",
                "@type": "StringCharacteristic"
              }
            ],
            "productPrice": [
              {
                "name": "Blue phone price",
                "priceType": "oneTimeCharge",
                "productOfferingPrice": {
                  "id": "1747",
                  "href": "https://host:port/tmf-api/productCatalogManagement/v5/productOfferingPrice/1747",
                  "name": "One time charge for Blue Mobile Handset",
                  "@referredType": "ProductOfferingPrice",
                  "@type": "ProductOfferingPrice"
                },
                "price": {
                  "taxRate": 22,
                  "@type": "Price",
                  "dutyFreeAmount": {
                    "unit": "EUR",
                    "value": 100,
                    "@type": "Money"
                  },
                  "taxIncludedAmount": {
                    "unit": "EUR",
                    "value": 122,
                    "@type": "Money"
                  }
                },
                "@type": "ProductPrice"
              }
            ]
          }
        }
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'CheckProductConfiguration_retrieve_example_response' of the TMF760 ProductConfiguration 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CheckProductConfiguration/context.jsonld"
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

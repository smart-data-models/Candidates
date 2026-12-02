<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ResourceSpecification
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Resources are physical or non-physical components (or some combination of these) within an enterprise's infrastructure or inventory. They are typically consumed or used by services (for example a physical port assigned to a service) or contribute to the realization of a Product (for example, a SIM card). They can be drawn from the Application, Computing and Network domains, and include, for example, Network Elements, software, IT systems, content and information, and technology components. A ResourceSpecification is a base class that represents a generic means for implementing a particular type of Resource. In essence, a ResourceSpecification defines the common attributes and relationships of a set of related Resources, while Resource defines a specific instance that is based on a particular ResourceSpecification. (TM Forum TMF634 Resource Catalog Management 5.0.0, OpenAPI component ResourceSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ResourceSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ResourceSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ResourceSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourceSpecification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Description of this REST resource. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/description](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/description)
- `version[string]`: Resource Specification version. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/version](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/version)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/validFor](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `isBundle[boolean]`: A flag indicates that if this resource specification is a bundled specification (true) or single (false). Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/isBundle](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/isBundle)
- `lastUpdate[date-time]`: Date and time of the last update of this REST resource. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/lastUpdate](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status of the resource specification. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/lifecycleStatus)
- `name[string]`: Name given to this REST resource. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/name](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/name)
- `category[string]`: Category of the target resource like NetworkConnectivity, PhysicalLinks, Generic, L2Network and so on. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/category](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/category)
- `targetResourceSchema[object]`: The reference object to the schema and type of target resource which is described by resource specification. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/targetResourceSchema](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/targetResourceSchema)
  - `@type[string]`: Class type of the target resource
  - `@schemaLocation[uri]`: This field provides a link to the schema describing the target resource
- `featureSpecification[array]`: A list of Features for this specification. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/featureSpecification](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/featureSpecification)
- `attachment[array]`: Complements the description of an element (for instance a resource) through video, pictures. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/attachment](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/attachment)
- `relatedParty[array]`: A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/relatedParty](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/relatedParty)
- `resourceSpecCharacteristic[array]`: A characteristic quality or distinctive feature of a ResourceSpecification. The characteristic can be take on a discrete value, such as color, can take on a range of values, (for example, sensitivity of 100-240 mV), or can be derived from a formula (for example, usage time (hrs) = 30 - talk time *3). Certain characteristics, such as color, may be configured during the ordering or some other process. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/resourceSpecCharacteristic](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/resourceSpecCharacteristic)
- `resourceSpecRelationship[array]`: A migration, substitution, dependency or exclusivity relationship between/among resource specifications. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/resourceSpecRelationship](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/resourceSpecRelationship)
- `intentSpecification[uri]`: In TMF this is a IntentSpecificationRef object; here the NGSI-LD id of the referenced IntentSpecification entity (urn:ngsi-ld:IntentSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/intentSpecification](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/intentSpecification)
- `externalIdentifier[array]`: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/externalIdentifier](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/externalIdentifier)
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
ResourceSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ResourceSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ResourceSpecification
      description: NGSI-LD Entity type. It must be equal to 'ResourceSpecification'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ResourceSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourceSpecification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: Description of this REST resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/description
    version:
      type: string
      description: Resource Specification version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/version
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/validFor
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
    isBundle:
      type: boolean
      description: A flag indicates that if this resource specification is a bundled specification (true) or single (false).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/isBundle
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update of this REST resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status of the resource specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/lifecycleStatus
    name:
      type: string
      description: Name given to this REST resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/name
    category:
      type: string
      description: Category of the target resource like NetworkConnectivity, PhysicalLinks, Generic, L2Network and so on.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/category
    targetResourceSchema:
      type: object
      description: The reference object to the schema and type of target resource which is described by resource specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/targetResourceSchema
      properties:
        '@type':
          type: string
          description: Class type of the target resource
        '@schemaLocation':
          type: string
          format: uri
          description: This field provides a link to the schema describing the target resource
    featureSpecification:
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
        - version:
            type: string
            description: Version of the feature specification
          id:
            description: feature identifier
            type: string
          isBundle:
            type: boolean
            description: A flag indicating if this is a feature group (true) or not (false)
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
          featureSpecRelationship:
            description: A dependency, exclusivity or aggratation relationship between/among feature specifications.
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
                  description: This is the type of the feature specification relationship.
                  type: string
                  enum:
                  - excluded
                  - includes
                  - may include
                  - requires
                featureId:
                  description: Unique identifier of the target feature specification.
                  type: string
                parentSpecificationId:
                  type: string
                  description: Unique identifier of the parent specification containing the target feature
                parentSpecificationHref:
                  type: string
                  format: uri
                  description: Hyperlink reference to the parent specification containing the target feature
                name:
                  description: This is the name of the target feature specification.
                  type: string
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties: {}
          policyConstraint:
            description: Reference to mangage a list of feature specification policy constraints
            type: array
            items:
              allOf:
              - allOf:
                - {}
                - {}
                - {}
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
          isEnabled:
            type: boolean
            description: A flag indicating if the feature is enabled (true) or not (false)
          featureSpecCharacteristic:
            description: This is a list of characteristics for a particular feature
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
          name:
            description: This is the name for the feature.
            type: string
      description: A list of Features for this specification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/featureSpecification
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
      description: Complements the description of an element (for instance a resource) through video, pictures ...
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/attachment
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
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/relatedParty
    resourceSpecCharacteristic:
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
      description: A characteristic quality or distinctive feature of a ResourceSpecification. The characteristic can be take on a discrete value, such as color, can take on a range of values, (for example, sensitivity of 100-240 mV), or can be derived from a formula (for example, usage time (hrs) = 30 - talk time *3). Certain characteristics, such as color, may be configured during the ordering or some other process.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/resourceSpecCharacteristic
    resourceSpecRelationship:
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
            description: Type of relationship such as migration, substitution, dependency, exclusivity
          role:
            type: string
            description: The association role for this resource specification
          id:
            type: string
            description: Unique identifier of target ResourceSpecification
          href:
            type: string
            format: uri
            description: Reference of the target ResourceSpecification
          name:
            type: string
            description: The name given to the target resource specification instance
          defaultQuantity:
            type: integer
            description: The default number of the related resource that should be instantiated, for example a rack would typically have 4 cards, although it could support more.
          maximumQuantity:
            type: integer
            description: The maximum number of the related resource that should be instantiated, for example a rack supports a maximum of 16 cards
          minimumQuantity:
            type: integer
            description: The minimum number of the related resource that should be instantiated, for example a rack must have at least 1 card
          characteristic:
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
            description: A characteristic that refines the relationship. For example, consider the relationship between a slot and a card. For a half-height card it is important to know the position at which the card is inserted, so a characteristic Position might be defined on the relationship to allow capturing of this in the inventory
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
      description: A migration, substitution, dependency or exclusivity relationship between/among resource specifications.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/resourceSpecRelationship
    intentSpecification:
      type: string
      format: uri
      description: In TMF this is a IntentSpecificationRef object; here the NGSI-LD id of the referenced IntentSpecification entity (urn:ngsi-ld:IntentSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/intentSpecification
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
      description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceSpecification/properties/externalIdentifier
  type: object
  description: Resources are physical or non-physical components (or some combination of these) within an enterprise's infrastructure or inventory. They are typically consumed or used by services (for example a physical port assigned to a service) or contribute to the realization of a Product (for example, a SIM card). They can be drawn from the Application, Computing and Network domains, and include, for example, Network Elements, software, IT systems, content and information, and technology components. A ResourceSpecification is a base class that represents a generic means for implementing a particular type of Resource. In essence, a ResourceSpecification defines the common attributes and relationships of a set of related Resources, while Resource defines a specific instance that is based on a particular ResourceSpecification. (TM Forum TMF634 Resource Catalog Management 5.0.0, OpenAPI component ResourceSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceSpecification/schema.json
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

#### ResourceSpecification NGSI-v2 key-values Example

Here is an example of a ResourceSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceSpecification:42",
  "type": "ResourceSpecification",
  "tmfId": "42",
  "name": "Virtual Storage Medium",
  "description": "This resource specification defines the virtual storage medium",
  "tmfType": "ResourceSpecification",
  "version": "3.2",
  "validFor": {
    "startDateTime": "2017-08-12T00:00:00.000Z",
    "endDateTime": "2018-03-07T00:00:00.000Z"
  },
  "lastUpdate": "2017-08-09T00:00:00.000Z",
  "lifecycleStatus": "Active",
  "isBundle": false,
  "category": "Cloud resource",
  "attachment": [
    {
      "id": "25552",
      "href": "https://mycsp.com:8080/tmf-api/document/v5/attachment/25552",
      "name": "Configuration Instructions",
      "mimeType": "application/pdf",
      "url": "https://mycsp.com:7070/docloader?docnum=9567457677",
      "@type": "Attachment"
    }
  ],
  "relatedParty": [
    {
      "role": "Supplier",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "5858",
        "href": "https://mycsp.com:8080/tmf-api/partyRole/v5/supplier/5858",
        "name": "Jane Doe",
        "@referredType": "Supplier",
        "@type": "PartyRoleRef"
      }
    }
  ],
  "resourceSpecCharacteristic": [
    {
      "name": "Maximum Allowed Storage",
      "description": "The storage limit in the virtual storage medium, ",
      "valueType": "integer",
      "configurable": true,
      "minCardinality": 1,
      "maxCardinality": 1,
      "isUnique": true,
      "@type": "CharacteristicSpecification",
      "characteristicValueSpecification": [
        {
          "value": 1024000,
          "@type": "IntegerCharacteristicValueSpecification"
        },
        {
          "value": 2048000,
          "@type": "IntegerCharacteristicValueSpecification"
        }
      ]
    }
  ],
  "resourceSpecRelationship": [
    {
      "id": "556788",
      "href": "https://mycsp.com:8080/tmf-api/resourceCatalog/v5/resourceSpecification/556788",
      "name": "Underlying Physical Disk",
      "relationshipType": "dependency",
      "@type": "ResourceSpecificationRelationship"
    }
  ],
  "targetResourceSchema": {
    "@type": "VirtualStorage",
    "@schemaLocation": "https://mycsp.com:8080/tmf-api/schema/Resource/VirtualStorage.schema.json"
  },
  "source": "Adapted from the example payload 'ResourceSpecification_retrieve_example_response' of the TMF634 Resource Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ResourceSpecification NGSI-v2 normalized Example

Here is an example of a ResourceSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceSpecification:42",
  "type": "ResourceSpecification",
  "tmfId": {
    "type": "Text",
    "value": "42"
  },
  "name": {
    "type": "Text",
    "value": "Virtual Storage Medium"
  },
  "description": {
    "type": "Text",
    "value": "This resource specification defines the virtual storage medium"
  },
  "tmfType": {
    "type": "Text",
    "value": "ResourceSpecification"
  },
  "version": {
    "type": "Text",
    "value": "3.2"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2017-08-12T00:00:00.000Z",
      "endDateTime": "2018-03-07T00:00:00.000Z"
    }
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2017-08-09T00:00:00.000Z"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "Active"
  },
  "isBundle": {
    "type": "Boolean",
    "value": false
  },
  "category": {
    "type": "Text",
    "value": "Cloud resource"
  },
  "attachment": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "25552",
        "href": "https://mycsp.com:8080/tmf-api/document/v5/attachment/25552",
        "name": "Configuration Instructions",
        "mimeType": "application/pdf",
        "url": "https://mycsp.com:7070/docloader?docnum=9567457677",
        "@type": "Attachment"
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "Supplier",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "5858",
          "href": "https://mycsp.com:8080/tmf-api/partyRole/v5/supplier/5858",
          "name": "Jane Doe",
          "@referredType": "Supplier",
          "@type": "PartyRoleRef"
        }
      }
    ]
  },
  "resourceSpecCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "Maximum Allowed Storage",
        "description": "The storage limit in the virtual storage medium, ",
        "valueType": "integer",
        "configurable": true,
        "minCardinality": 1,
        "maxCardinality": 1,
        "isUnique": true,
        "@type": "CharacteristicSpecification",
        "characteristicValueSpecification": [
          {
            "value": 1024000,
            "@type": "IntegerCharacteristicValueSpecification"
          },
          {
            "value": 2048000,
            "@type": "IntegerCharacteristicValueSpecification"
          }
        ]
      }
    ]
  },
  "resourceSpecRelationship": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "556788",
        "href": "https://mycsp.com:8080/tmf-api/resourceCatalog/v5/resourceSpecification/556788",
        "name": "Underlying Physical Disk",
        "relationshipType": "dependency",
        "@type": "ResourceSpecificationRelationship"
      }
    ]
  },
  "targetResourceSchema": {
    "type": "StructuredValue",
    "value": {
      "@type": "VirtualStorage",
      "@schemaLocation": "https://mycsp.com:8080/tmf-api/schema/Resource/VirtualStorage.schema.json"
    }
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'ResourceSpecification_retrieve_example_response' of the TMF634 Resource Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ResourceSpecification NGSI-LD key-values Example

Here is an example of a ResourceSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceSpecification:42",
  "type": "ResourceSpecification",
  "tmfId": "42",
  "name": "Virtual Storage Medium",
  "description": "This resource specification defines the virtual storage medium",
  "tmfType": "ResourceSpecification",
  "version": "3.2",
  "validFor": {
    "startDateTime": "2017-08-12T00:00:00.000Z",
    "endDateTime": "2018-03-07T00:00:00.000Z"
  },
  "lastUpdate": "2017-08-09T00:00:00.000Z",
  "lifecycleStatus": "Active",
  "isBundle": false,
  "category": "Cloud resource",
  "attachment": [
    {
      "id": "25552",
      "href": "https://mycsp.com:8080/tmf-api/document/v5/attachment/25552",
      "name": "Configuration Instructions",
      "mimeType": "application/pdf",
      "url": "https://mycsp.com:7070/docloader?docnum=9567457677",
      "@type": "Attachment"
    }
  ],
  "relatedParty": [
    {
      "role": "Supplier",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "5858",
        "href": "https://mycsp.com:8080/tmf-api/partyRole/v5/supplier/5858",
        "name": "Jane Doe",
        "@referredType": "Supplier",
        "@type": "PartyRoleRef"
      }
    }
  ],
  "resourceSpecCharacteristic": [
    {
      "name": "Maximum Allowed Storage",
      "description": "The storage limit in the virtual storage medium, ",
      "valueType": "integer",
      "configurable": true,
      "minCardinality": 1,
      "maxCardinality": 1,
      "isUnique": true,
      "@type": "CharacteristicSpecification",
      "characteristicValueSpecification": [
        {
          "value": 1024000,
          "@type": "IntegerCharacteristicValueSpecification"
        },
        {
          "value": 2048000,
          "@type": "IntegerCharacteristicValueSpecification"
        }
      ]
    }
  ],
  "resourceSpecRelationship": [
    {
      "id": "556788",
      "href": "https://mycsp.com:8080/tmf-api/resourceCatalog/v5/resourceSpecification/556788",
      "name": "Underlying Physical Disk",
      "relationshipType": "dependency",
      "@type": "ResourceSpecificationRelationship"
    }
  ],
  "targetResourceSchema": {
    "@type": "VirtualStorage",
    "@schemaLocation": "https://mycsp.com:8080/tmf-api/schema/Resource/VirtualStorage.schema.json"
  },
  "source": "Adapted from the example payload 'ResourceSpecification_retrieve_example_response' of the TMF634 Resource Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceSpecification/context.jsonld"
  ]
}
```

</details>

#### ResourceSpecification NGSI-LD normalized Example

Here is an example of a ResourceSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceSpecification:42",
  "type": "ResourceSpecification",
  "tmfId": {
    "type": "Property",
    "value": "42"
  },
  "name": {
    "type": "Property",
    "value": "Virtual Storage Medium"
  },
  "description": {
    "type": "Property",
    "value": "This resource specification defines the virtual storage medium"
  },
  "tmfType": {
    "type": "Property",
    "value": "ResourceSpecification"
  },
  "version": {
    "type": "Property",
    "value": "3.2"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2017-08-12T00:00:00.000Z",
      "endDateTime": "2018-03-07T00:00:00.000Z"
    }
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2017-08-09T00:00:00.000Z"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "Active"
  },
  "isBundle": {
    "type": "Property",
    "value": false
  },
  "category": {
    "type": "Property",
    "value": "Cloud resource"
  },
  "attachment": {
    "type": "Property",
    "value": [
      {
        "id": "25552",
        "href": "https://mycsp.com:8080/tmf-api/document/v5/attachment/25552",
        "name": "Configuration Instructions",
        "mimeType": "application/pdf",
        "url": "https://mycsp.com:7070/docloader?docnum=9567457677",
        "@type": "Attachment"
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "Supplier",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "5858",
          "href": "https://mycsp.com:8080/tmf-api/partyRole/v5/supplier/5858",
          "name": "Jane Doe",
          "@referredType": "Supplier",
          "@type": "PartyRoleRef"
        }
      }
    ]
  },
  "resourceSpecCharacteristic": {
    "type": "Property",
    "value": [
      {
        "name": "Maximum Allowed Storage",
        "description": "The storage limit in the virtual storage medium, ",
        "valueType": "integer",
        "configurable": true,
        "minCardinality": 1,
        "maxCardinality": 1,
        "isUnique": true,
        "@type": "CharacteristicSpecification",
        "characteristicValueSpecification": [
          {
            "value": 1024000,
            "@type": "IntegerCharacteristicValueSpecification"
          },
          {
            "value": 2048000,
            "@type": "IntegerCharacteristicValueSpecification"
          }
        ]
      }
    ]
  },
  "resourceSpecRelationship": {
    "type": "Property",
    "value": [
      {
        "id": "556788",
        "href": "https://mycsp.com:8080/tmf-api/resourceCatalog/v5/resourceSpecification/556788",
        "name": "Underlying Physical Disk",
        "relationshipType": "dependency",
        "@type": "ResourceSpecificationRelationship"
      }
    ]
  },
  "targetResourceSchema": {
    "type": "Property",
    "value": {
      "@type": "VirtualStorage",
      "@schemaLocation": "https://mycsp.com:8080/tmf-api/schema/Resource/VirtualStorage.schema.json"
    }
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'ResourceSpecification_retrieve_example_response' of the TMF634 Resource Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceSpecification/context.jsonld"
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

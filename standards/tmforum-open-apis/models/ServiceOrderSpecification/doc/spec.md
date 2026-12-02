<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ServiceOrderSpecification
=================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **ServiceOrderSpecification is a class that offers common properties to describe an order. The service order specification acts as a template by which orders may be instantiated and described. By sharing the same specification, these orders would therefore share the same set of behavior. (TM Forum TMF641 API ServiceOrdering 4.2.0, Swagger definition ServiceOrderSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ServiceOrderSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ServiceOrderSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceOrderSpecification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/id](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/href](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/href)
- `description[string]`: Description of the specification. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/description](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/description)
- `isAutoResumeAllowed[boolean]`: A flag indicating if auto-resume an order after certain time in a suspend state is allowed or not. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/isAutoResumeAllowed](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/isAutoResumeAllowed)
- `isAutoUnlockAllowed[boolean]`: A flag indicating if auto-unlock for an order in an editing mode or by a service agent after certain time is allowed or not. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/isAutoUnlockAllowed](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/isAutoUnlockAllowed)
- `isBundle[boolean]`: isBundle determines whether specification represents a single specification (false), or a bundle of specifications (true). Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/isBundle](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/isBundle)
- `isSyncModeEnabled[boolean]`: A flag indicating if order processing is handled in a synchronous manner or not. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/isSyncModeEnabled](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/isSyncModeEnabled)
- `lastUpdate[date-time]`: Date and time of the last update of the specification. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/lastUpdate](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status of this catalog item. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/lifecycleStatus)
- `name[string]`: Name given to the specification. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/name](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/name)
- `version[string]`: specification version. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/version](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/version)
- `attachment[array]`: Attachments that may be of relevance to this specification, such as picture, document, media. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/attachment](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/attachment)
- `constraint[array]`: This is a list of constraint references applied to this specification. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/constraint](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/constraint)
- `entitySpecRelationship[array]`: Relationship to another specification. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/entitySpecRelationship](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/entitySpecRelationship)
- `externalIdentifier[array]`: A list of external identifiers associated with this order specification. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/externalIdentifier](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/externalIdentifier)
- `failurePolicy[string]`: In failure scenarios where some order items of an order failing, the order management system should act based on the directives provided by this attribute: Halt – Halt on first failure and complete the Parent order (order item) HaltAndRollback – Halt on first failure and rollback all the completed order items Continue – Ignore the failure and try to process the remaining order items. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/failurePolicy](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/failurePolicy)
- `relatedParty[array]`: Parties who manage or otherwise have an interest in this specification. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/relatedParty](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/relatedParty)
- `sequencingPolicy[string]`: This directive attribute represents the user expectation on how to handle sequencing of order items. It should be noted that explicit dependency of order items will always override this directive. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/sequencingPolicy](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/sequencingPolicy)
- `serviceOrderItemSpecification[array]`: A list of service order items to be processed by this order. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/serviceOrderItemSpecification](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/serviceOrderItemSpecification)
- `specCharacteristic[array]`: List of characteristics that the entity can take. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/specCharacteristic](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/specCharacteristic)
- `targetEntitySchema[object]`: Pointer to a schema that defines the target entity. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/targetEntitySchema](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/targetEntitySchema)
  - `@schemaLocation[string]`: This field provides a link to the schema describing the target entity
  - `@type[string]`: Class type of the target entity
- `validFor[object]`: The period for which this REST resource is valid. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/validFor](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
- `workflow[object]`: A reference to ProcessFlowSpecification. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/workflow](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/workflow)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `name[string]`: Name of the related entity.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/@baseType](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/@schemaLocation](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ServiceOrderSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/@type](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/@type)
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
ServiceOrderSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ServiceOrderSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ServiceOrderSpecification
      description: NGSI-LD Entity type. It must be equal to 'ServiceOrderSpecification'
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
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceOrderSpecification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/href
    description:
      type: string
      description: Description of the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/description
    isAutoResumeAllowed:
      default: true
      type: boolean
      description: A flag indicating if auto-resume an order after certain time in a suspend state is allowed or not.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/isAutoResumeAllowed
    isAutoUnlockAllowed:
      default: true
      type: boolean
      description: A flag indicating if auto-unlock for an order in an editing mode or by a service agent after certain time is allowed or not.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/isAutoUnlockAllowed
    isBundle:
      type: boolean
      description: isBundle determines whether specification represents a single specification (false), or a bundle of specifications (true).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/isBundle
    isSyncModeEnabled:
      default: false
      type: boolean
      description: A flag indicating if order processing is handled in a synchronous manner or not.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/isSyncModeEnabled
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update of the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status of this catalog item
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/lifecycleStatus
    name:
      type: string
      description: Name given to the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/name
    version:
      type: string
      description: specification version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/version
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
            examples:
            - video/mp4
            type: string
            description: Attachment mime type such as extension file for video, picture and document
          name:
            examples:
            - iPhone 14 video
            type: string
            description: The name of the attachment
          url:
            examples:
            - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
            type: string
            format: uri
            description: Remote reference to the content if web-addressable
          size:
            type: object
            description: The size of the attachment
            properties:
              amount:
                default: 1
                type: number
                format: float
                description: Numeric value in a given unit
              units:
                type: string
                description: Unit
          validFor:
            type: object
            description: The period of time for which the attachment is valid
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
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: Attachments that may be of relevance to this specification, such as picture, document, media
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/attachment
    constraint:
      type: array
      items:
        type: object
        description: Constraint reference. The Constraint resource represents a policy/rule applied to an entity or entity spec.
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
          version:
            type: string
            description: constraint version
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
      description: This is a list of constraint references applied to this specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/constraint
    entitySpecRelationship:
      type: array
      items:
        type: object
        description: A migration, substitution, dependency or exclusivity relationship between/among entity specifications.
        required:
        - id
        - relationshipType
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
          relationshipType:
            type: string
            description: Type of relationship such as migration, substitution, dependency, exclusivity
          role:
            type: string
            description: The association role for this entity specification
          associationSpec:
            type: object
            description: A specification for an association used by this relationship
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
          validFor:
            type: object
            description: The period for which the entitySpecRelationship is valid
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
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: Relationship to another specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/entitySpecRelationship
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
      description: A list of external identifiers associated with this order specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/externalIdentifier
    failurePolicy:
      type: string
      enum:
      - HaltAndRollback
      - Halt
      - Continue
      description: 'In failure scenarios where some order items of an order failing, the order management system should act based on the directives provided by this attribute: Halt – Halt on first failure and complete the Parent order (order item) HaltAndRollback – Halt on first failure and rollback all the completed order items Continue – Ignore the failure and try to process the remaining order items'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/failurePolicy
    relatedParty:
      type: array
      items:
        type: object
        description: Related Entity reference. A related party defines party or party role linked to a specific entity.
        required:
        - '@referredType'
        - id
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
      description: Parties who manage or otherwise have an interest in this specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/relatedParty
    sequencingPolicy:
      type: string
      enum:
      - Parallel
      - Sequential
      - Any
      description: This directive attribute represents the user expectation on how to handle sequencing of order items. It should be noted that explicit dependency of order items will always override this directive
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/sequencingPolicy
    serviceOrderItemSpecification:
      type: array
      items:
        type: object
        description: ServiceOrderItemSpecification is a class that offers common properties to describe an order item. The order item specification acts as a template by which order items may be instantiated and described. By sharing the same specification, these orders would therefore share the same set of behavior.
        properties:
          id:
            type: string
            description: unique identifier within the scope of parent
          description:
            type: string
            description: Description of the specification
          name:
            type: string
            description: name of the order item
          otherAction:
            type: string
            description: The action when action type is 'other'
          actionType:
            type: string
            description: 'The action to be carried out on the entity. Can be: add, modify, delete, noChange, other'
            enum:
            - add
            - modify
            - delete
            - noChange
            - other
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
                  examples:
                  - video/mp4
                  type: string
                  description: Attachment mime type such as extension file for video, picture and document
                name:
                  examples:
                  - iPhone 14 video
                  type: string
                  description: The name of the attachment
                url:
                  examples:
                  - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
                  type: string
                  format: uri
                  description: Remote reference to the content if web-addressable
                size:
                  type: object
                  description: The size of the attachment
                  properties:
                    amount:
                      default: 1
                      type: number
                      format: float
                      description: Numeric value in a given unit
                    units:
                      type: string
                      description: Unit
                validFor:
                  type: object
                  description: The period of time for which the attachment is valid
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
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
            description: Attachments that may be of relevance to this specification, such as picture, document, media
          constraint:
            type: array
            items:
              type: object
              description: Constraint reference. The Constraint resource represents a policy/rule applied to an entity or entity spec.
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
                version:
                  type: string
                  description: constraint version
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
            description: This is a list of constraint references applied to this Order Item specification
          orderItemSpecRelationship:
            type: array
            items:
              type: object
              description: Linked order item specification to the one containing this attribute
              required:
              - orderItemSpecificationId
              - relationshipType
              properties:
                orderItemSpecificationId:
                  type: string
                  description: Identifier for the Order Item Specification
                parentOrderSpecificationHref:
                  type: string
                  format: uri
                  description: Hyperlink reference to the parent Order specification containing the target Order Item Specification
                parentOrderSpecificationId:
                  type: string
                  description: Unique identifier of the parent Order specification containing the target Order Item Specification
                relationshipType:
                  type: string
                  description: 'The type of related order item, can be: dependency if the order item specification needs to be not started until another order item is complete'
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
            description: Relationship to another order item specifications
          serviceCategory:
            type: object
            description: The entity category in which an entity to be acted on by the order item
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
              version:
                type: string
                description: Category version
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
          serviceSpecification:
            type: object
            description: The entity to be acted on by the order item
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
              version:
                type: string
                description: Service specification version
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
          specCharacteristic:
            type: array
            items:
              type: object
              description: This class defines a characteristic specification.
              properties:
                id:
                  type: string
                  description: Unique ID for the characteristic
                configurable:
                  type: boolean
                  description: If true, the Boolean indicates that the target Characteristic is configurable
                description:
                  type: string
                  description: A narrative that explains the CharacteristicSpecification.
                extensible:
                  type: boolean
                  description: An indicator that specifies that the values for the characteristic can be extended by adding new values when instantiating a characteristic for a resource.
                isUnique:
                  type: boolean
                  description: Specifies if the value of this characteristic is unique across all entities instantiated from the specification that uses this characteristc. For example, consider a ProductSpecification for a set-top box, with a CharacteristicSpecification cardID. Each set-top box must have a different value for cardID, so this isUnique attribute would be set to true for the characteristic.
                maxCardinality:
                  type: integer
                  description: The maximum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where five is the value for the maxCardinality.
                minCardinality:
                  type: integer
                  description: The minimum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where zero is the value for the minCardinality.
                name:
                  type: string
                  description: A word, term, or phrase by which this characteristic specification is known and distinguished from other characteristic specifications.
                regex:
                  type: string
                  description: A rule or principle represented in regular JsonLdExpression used to derive the value of a characteristic value.
                valueType:
                  type: string
                  description: A kind of value that the characteristic can take on, such as numeric, text and so forth
                charSpecRelationship:
                  type: array
                  items:
                    type: object
                    description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Characteristic specifications. The specification characteristic is embedded within the specification whose ID and href are in this entity, and identified by its ID.
                    properties:
                      characteristicSpecificationId:
                        type: string
                        description: Unique identifier of the characteristic within the specification
                      name:
                        type: string
                        description: Name of the target characteristic within the specification
                      parentSpecificationHref:
                        type: string
                        format: uri
                        description: Hyperlink reference to the parent specification containing the target characteristic
                      parentSpecificationId:
                        type: string
                        description: Unique identifier of the parent specification containing the target characteristic
                      relationshipType:
                        type: string
                        description: Type of relationship such as aggregation, migration, substitution, dependency, exclusivity
                      validFor:
                        $ref: '#/$defs/TimePeriod'
                        description: The period for which the object is valid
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
                  description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Specification Characteristics.
                characteristicValueSpecification:
                  type: array
                  items:
                    type: object
                    description: specification of a value (number or text or an object) that can be assigned to a Characteristic.
                    properties:
                      isDefault:
                        type: boolean
                        description: If true, the Boolean Indicates if the value is the default value for a characteristic
                      rangeInterval:
                        type: string
                        description: An indicator that specifies the inclusion or exclusion of the valueFrom and valueTo attributes. If applicable, possible values are open, closed, closedBottom and closedTop.
                      regex:
                        type: string
                        description: A regular JsonLdExpression constraint for given value
                      unitOfMeasure:
                        type: string
                        description: A length, surface, volume, dry measure, liquid measure, money, weight, time, and the like. In general, a determinate quantity or magnitude of the kind designated, taken as a standard of comparison for others of the same kind, in assigning to them numerical values, as 1 foot, 1 yard, 1 mile, 1 square foot.
                      valueFrom:
                        type: integer
                        description: The low range value that a characteristic can take on
                      valueTo:
                        type: integer
                        description: The upper range value that a characteristic can take on
                      valueType:
                        type: string
                        description: A kind of value that the characteristic value can take on, such as numeric, text and so forth
                      validFor:
                        $ref: '#/$defs/TimePeriod'
                        description: The period of time for which a value is applicable.
                      value:
                        $ref: '#/$defs/Any'
                        description: A discrete value that the characteristic can take on, or the actual value of the characteristic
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
                  description: A CharacteristicValueSpecification object is used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a CharacteristicSpecification object. The values of the attributes in the CharacteristicValueSpecification object describe the values of the attributes that a corresponding Characteristic object can take on.
                validFor:
                  type: object
                  description: The period of time for which a characteristic is applicable.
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
                '@valueSchemaLocation':
                  type: string
                  description: This (optional) field provides a link to the schema describing the value type.
            description: List of characteristics that the entity can take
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
      description: A list of service order items to be processed by this order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/serviceOrderItemSpecification
    specCharacteristic:
      type: array
      items:
        type: object
        description: This class defines a characteristic specification.
        properties:
          id:
            type: string
            description: Unique ID for the characteristic
          configurable:
            type: boolean
            description: If true, the Boolean indicates that the target Characteristic is configurable
          description:
            type: string
            description: A narrative that explains the CharacteristicSpecification.
          extensible:
            type: boolean
            description: An indicator that specifies that the values for the characteristic can be extended by adding new values when instantiating a characteristic for a resource.
          isUnique:
            type: boolean
            description: Specifies if the value of this characteristic is unique across all entities instantiated from the specification that uses this characteristc. For example, consider a ProductSpecification for a set-top box, with a CharacteristicSpecification cardID. Each set-top box must have a different value for cardID, so this isUnique attribute would be set to true for the characteristic.
          maxCardinality:
            type: integer
            description: The maximum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where five is the value for the maxCardinality.
          minCardinality:
            type: integer
            description: The minimum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where zero is the value for the minCardinality.
          name:
            type: string
            description: A word, term, or phrase by which this characteristic specification is known and distinguished from other characteristic specifications.
          regex:
            type: string
            description: A rule or principle represented in regular JsonLdExpression used to derive the value of a characteristic value.
          valueType:
            type: string
            description: A kind of value that the characteristic can take on, such as numeric, text and so forth
          charSpecRelationship:
            type: array
            items:
              type: object
              description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Characteristic specifications. The specification characteristic is embedded within the specification whose ID and href are in this entity, and identified by its ID.
              properties:
                characteristicSpecificationId:
                  type: string
                  description: Unique identifier of the characteristic within the specification
                name:
                  type: string
                  description: Name of the target characteristic within the specification
                parentSpecificationHref:
                  type: string
                  format: uri
                  description: Hyperlink reference to the parent specification containing the target characteristic
                parentSpecificationId:
                  type: string
                  description: Unique identifier of the parent specification containing the target characteristic
                relationshipType:
                  type: string
                  description: Type of relationship such as aggregation, migration, substitution, dependency, exclusivity
                validFor:
                  type: object
                  description: The period for which the object is valid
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
            description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Specification Characteristics.
          characteristicValueSpecification:
            type: array
            items:
              type: object
              description: specification of a value (number or text or an object) that can be assigned to a Characteristic.
              properties:
                isDefault:
                  type: boolean
                  description: If true, the Boolean Indicates if the value is the default value for a characteristic
                rangeInterval:
                  type: string
                  description: An indicator that specifies the inclusion or exclusion of the valueFrom and valueTo attributes. If applicable, possible values are open, closed, closedBottom and closedTop.
                regex:
                  type: string
                  description: A regular JsonLdExpression constraint for given value
                unitOfMeasure:
                  type: string
                  description: A length, surface, volume, dry measure, liquid measure, money, weight, time, and the like. In general, a determinate quantity or magnitude of the kind designated, taken as a standard of comparison for others of the same kind, in assigning to them numerical values, as 1 foot, 1 yard, 1 mile, 1 square foot.
                valueFrom:
                  type: integer
                  description: The low range value that a characteristic can take on
                valueTo:
                  type: integer
                  description: The upper range value that a characteristic can take on
                valueType:
                  type: string
                  description: A kind of value that the characteristic value can take on, such as numeric, text and so forth
                validFor:
                  type: object
                  description: The period of time for which a value is applicable.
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
                value:
                  description: A discrete value that the characteristic can take on, or the actual value of the characteristic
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
            description: A CharacteristicValueSpecification object is used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a CharacteristicSpecification object. The values of the attributes in the CharacteristicValueSpecification object describe the values of the attributes that a corresponding Characteristic object can take on.
          validFor:
            type: object
            description: The period of time for which a characteristic is applicable.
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
          '@valueSchemaLocation':
            type: string
            description: This (optional) field provides a link to the schema describing the value type.
      description: List of characteristics that the entity can take
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/specCharacteristic
    targetEntitySchema:
      type: object
      description: Pointer to a schema that defines the target entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/targetEntitySchema
      required:
      - '@schemaLocation'
      - '@type'
      properties:
        '@schemaLocation':
          type: string
          description: This field provides a link to the schema describing the target entity
        '@type':
          type: string
          description: Class type of the target entity
    validFor:
      type: object
      description: The period for which this REST resource is valid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/validFor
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
    workflow:
      type: object
      description: A reference to ProcessFlowSpecification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/workflow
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
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ServiceOrderSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrderSpecification/properties/@type
  type: object
  description: ServiceOrderSpecification is a class that offers common properties to describe an order. The service order specification acts as a template by which orders may be instantiated and described. By sharing the same specification, these orders would therefore share the same set of behavior. (TM Forum TMF641 API ServiceOrdering 4.2.0, Swagger definition ServiceOrderSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceOrderSpecification/schema.json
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

#### ServiceOrderSpecification NGSI-v2 key-values Example

Here is an example of a ServiceOrderSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceOrderSpecification:5b750f5e-0000-4000-8000-134dfa4db1ca",
  "type": "ServiceOrderSpecification",
  "tmfId": "5b750f5e-0000-4000-8000-134dfa4db1ca",
  "tmfType": "ServiceOrderSpecification",
  "description": "Illustrative ServiceOrderSpecification (synthetic example generated from the TMF641 schema).",
  "isAutoResumeAllowed": true,
  "isAutoUnlockAllowed": true,
  "isBundle": true,
  "isSyncModeEnabled": true,
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example ServiceOrderSpecification",
  "version": "example version",
  "failurePolicy": "HaltAndRollback",
  "sequencingPolicy": "Parallel",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF641 API ServiceOrdering 4.2.0 Swagger schema (the specification has no example payload for ServiceOrderSpecification); values are placeholders, not real data."
}
```

</details>

#### ServiceOrderSpecification NGSI-v2 normalized Example

Here is an example of a ServiceOrderSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceOrderSpecification:5b750f5e-0000-4000-8000-134dfa4db1ca",
  "type": "ServiceOrderSpecification",
  "tmfId": {
    "type": "Text",
    "value": "5b750f5e-0000-4000-8000-134dfa4db1ca"
  },
  "tmfType": {
    "type": "Text",
    "value": "ServiceOrderSpecification"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative ServiceOrderSpecification (synthetic example generated from the TMF641 schema)."
  },
  "isAutoResumeAllowed": {
    "type": "Boolean",
    "value": true
  },
  "isAutoUnlockAllowed": {
    "type": "Boolean",
    "value": true
  },
  "isBundle": {
    "type": "Boolean",
    "value": true
  },
  "isSyncModeEnabled": {
    "type": "Boolean",
    "value": true
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "example lifecycleStatus"
  },
  "name": {
    "type": "Text",
    "value": "Example ServiceOrderSpecification"
  },
  "version": {
    "type": "Text",
    "value": "example version"
  },
  "failurePolicy": {
    "type": "Text",
    "value": "HaltAndRollback"
  },
  "sequencingPolicy": {
    "type": "Text",
    "value": "Parallel"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF641 API ServiceOrdering 4.2.0 Swagger schema (the specification has no example payload for ServiceOrderSpecification); values are placeholders, not real data."
  }
}
```

</details>

#### ServiceOrderSpecification NGSI-LD key-values Example

Here is an example of a ServiceOrderSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceOrderSpecification:5b750f5e-0000-4000-8000-134dfa4db1ca",
  "type": "ServiceOrderSpecification",
  "tmfId": "5b750f5e-0000-4000-8000-134dfa4db1ca",
  "tmfType": "ServiceOrderSpecification",
  "description": "Illustrative ServiceOrderSpecification (synthetic example generated from the TMF641 schema).",
  "isAutoResumeAllowed": true,
  "isAutoUnlockAllowed": true,
  "isBundle": true,
  "isSyncModeEnabled": true,
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example ServiceOrderSpecification",
  "version": "example version",
  "failurePolicy": "HaltAndRollback",
  "sequencingPolicy": "Parallel",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF641 API ServiceOrdering 4.2.0 Swagger schema (the specification has no example payload for ServiceOrderSpecification); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceOrderSpecification/context.jsonld"
  ]
}
```

</details>

#### ServiceOrderSpecification NGSI-LD normalized Example

Here is an example of a ServiceOrderSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceOrderSpecification:5b750f5e-0000-4000-8000-134dfa4db1ca",
  "type": "ServiceOrderSpecification",
  "tmfId": {
    "type": "Property",
    "value": "5b750f5e-0000-4000-8000-134dfa4db1ca"
  },
  "tmfType": {
    "type": "Property",
    "value": "ServiceOrderSpecification"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative ServiceOrderSpecification (synthetic example generated from the TMF641 schema)."
  },
  "isAutoResumeAllowed": {
    "type": "Property",
    "value": true
  },
  "isAutoUnlockAllowed": {
    "type": "Property",
    "value": true
  },
  "isBundle": {
    "type": "Property",
    "value": true
  },
  "isSyncModeEnabled": {
    "type": "Property",
    "value": true
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "example lifecycleStatus"
  },
  "name": {
    "type": "Property",
    "value": "Example ServiceOrderSpecification"
  },
  "version": {
    "type": "Property",
    "value": "example version"
  },
  "failurePolicy": {
    "type": "Property",
    "value": "HaltAndRollback"
  },
  "sequencingPolicy": {
    "type": "Property",
    "value": "Parallel"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF641 API ServiceOrdering 4.2.0 Swagger schema (the specification has no example payload for ServiceOrderSpecification); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceOrderSpecification/context.jsonld"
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

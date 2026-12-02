<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Intent
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An Intent instance is the formal description of all expectations including requirements, goals, and constraints given to a technical system (TM Forum TMF921 Intent Management 5.0.0, OpenAPI component Intent; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Intent:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Intent'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Intent' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Intent:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: The description of the intent. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/description](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/description)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/validFor](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `isBundle[boolean]`: isBundle determines whether an intent represents a single intent (false), or a bundle of intents(true). Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/isBundle](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/isBundle)
- `priority[string]`: Can be used by intent owner to prioritize intents in an intent management system. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/priority](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/priority)
- `statusChangeDate[date-time]`: A date time( DateTime). The date that the entity status changed to the current one. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/statusChangeDate](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/statusChangeDate)
- `context[string]`: A string used to give a context to the intent. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/context](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/context)
- `version[string]`: A field that identifies the specific version of an instance of an intent. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/version](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/version)
- `intentSpecification[*]`: Entity reference schema to be use for all entityRef class. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/intentSpecification](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/intentSpecification)
- `intentRelationship[array]`: A list of intents related to this intent. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/intentRelationship](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/intentRelationship)
- `characteristic[array]`: Describes a given characteristic of an object or entity through a name/value pair. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/characteristic](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/characteristic)
- `relatedParty[array]`: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/relatedParty](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/relatedParty)
- `attachment[array]`: Attachments that may be of relevance to this intent, such as picture, document, media. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/attachment](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/attachment)
- `name[string]`: The name of the intent. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/name](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/name)
- `expression[*]`: An Intent expression. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/expression](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/expression)
- `creationDate[date-time]`: Date and time of the creation of this REST resource. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/creationDate](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/creationDate)
- `lastUpdate[date-time]`: Date and time of the last update of this REST resource. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/lastUpdate](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status of this intent. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/lifecycleStatus)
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
Intent:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Intent:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Intent
      description: NGSI-LD Entity type. It must be equal to 'Intent'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Intent'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Intent:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: The description of the intent.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/description
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/validFor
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
      description: isBundle determines whether an intent represents a single intent (false), or a bundle of intents(true).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/isBundle
    priority:
      type: string
      description: Can be used by intent owner to prioritize intents in an intent management system
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/priority
    statusChangeDate:
      type: string
      format: date-time
      description: A date time( DateTime). The date that the entity status changed to the current one
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/statusChangeDate
    context:
      type: string
      description: A string used to give a context to the intent
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/context
    version:
      type: string
      description: A field that identifies the specific version of an instance of an intent.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/version
    intentSpecification:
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
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/intentSpecification
    intentRelationship:
      type: array
      items:
        type: object
        description: A uni-directionmal relationship from this entity to a target entity instance
        properties:
          href:
            type: string
          name:
            type: string
          role:
            type: string
            description: The association role for this entity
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
          associationSpec:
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
              description: Base schema for adressable entities
              properties:
                href:
                  type: string
                  description: Hyperlink reference
                id:
                  type: string
                  description: unique identifier
            - type: object
              description: Entity reference schema to be use for all entityRef class.
              properties:
                id:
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
              required:
              - id
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          relationshipType:
            type: string
            description: Type of relationship such as migration, substitution, dependency, exclusivity
          id:
            type: string
          '@referredType':
            type: string
          '@type':
            type: string
      description: A list of intents related to this intent
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/intentRelationship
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
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/characteristic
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
      description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/relatedParty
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
      description: Attachments that may be of relevance to this intent, such as picture, document, media
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/attachment
    name:
      type: string
      description: The name of the intent.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/name
    expression:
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
      - iri:
          type: string
          description: Internationalized Resource Identifier of the intent Expression
      description: An Intent expression
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/expression
    creationDate:
      type: string
      format: date-time
      description: Date and time of the creation of this REST resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/creationDate
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update of this REST resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status of this intent
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Intent/properties/lifecycleStatus
  type: object
  description: An Intent instance is the formal description of all expectations including requirements, goals, and constraints given to a technical system (TM Forum TMF921 Intent Management 5.0.0, OpenAPI component Intent; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Intent/schema.json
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

#### Intent NGSI-v2 key-values Example

Here is an example of a Intent in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Intent:20011",
  "type": "Intent",
  "tmfId": "20011",
  "creationDate": "2023-10-23T00:30:00.00Z",
  "description": "Intent for ordering live broadcast service for an event",
  "validFor": {
    "startDateTime": "2023-10-23T00:30:00.00Z",
    "endDateTime": "2024-10-19T23:30:00.00Z"
  },
  "name": "EventLiveBroadcast",
  "lastUpdate": "2023-10-23T00:30:00.00Z",
  "lifecycleStatus": "Created",
  "statusChangeDate": "2023-10-23T00:30:00.00Z",
  "version": "1.0",
  "priority": "1",
  "context": "Autonomous services",
  "intentSpecification": {
    "@type": "IntentSpecificationRef",
    "id": "EventLiveBroadcast_IntentSpec",
    "name": "EventLiveBroadcastIntentSpec",
    "@referredType": "IntentSpecification",
    "@href": "/intent/v5/IntentSpecification/EventLiveBroadcast_IntentSpec"
  },
  "characteristic": [
    {
      "id": "19997-pn",
      "name": "isTimeConstrained",
      "value": true,
      "valueType": "boolean",
      "@type": "BooleanCharacteristic"
    }
  ],
  "relatedParty": [
    {
      "role": "user",
      "partyOrPartyRole": {
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
        "id": "19993",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    }
  ],
  "expression": {
    "@type": "JsonLdExpression",
    "iri": "https://mycsp.com:8080/tmf-api/rdfs/expression-example-1",
    "expressionValue": {
      "@context": {
        "icm": "http://www.models.tmforum.org/tio/v1.0.0/IntentCommonModel#",
        "cat": "http://www.operator.com/Catalog#",
        "idan": "http://www.idan-tmforum-catalyst.org/IntentDrivenAutonomousNetworks#",
        "xsd": "http://www.w3.org/2001/XMLSchema#",
        "t": "http://www.w3.org/2006/time#",
        "elb": "http://www.operator.com/Catalog/EventWirelessAccess#",
        "app": "http://www.operator.com/Catalog/StreamingApplication#",
        "geo": "https://tmforum.org/2020/07/geographicPoint#"
      },
      "idan:EventLiveBroadcast000001": {
        "@type": "icm:Intent",
        "icm:intentOwner": "idan:Salesforce",
        "icm:hasExpectation": {
          "idan:Delivery_service": {
            "@type": "icm:DeliveryExpectation",
            "icm:target": "_:service",
            "icm:params": {
              "icm:targetDescription": "cat:EventWirelessAccess"
            }
          },
          "idan:Delivery_app": {
            "@type": "icm:DeliveryExpectation",
            "icm:target": "_:application",
            "icm:params": {
              "icm:targetDescription": "cat:StreamingApplication"
            }
          },
          "idan:Property_service": {
            "@type": "icm:PropertyExpectation",
            "icm:target": "_:service",
            "icm:params": {
              "elb:serviceQuality": [
                {
                  "icm:value": "4KUHD"
                }
              ],
              "elb:numberOfParticipants": [
                {
                  "icm:atMost": "200"
                }
              ],
              "elb:areaOfService": [
                {
                  "geo:geographicPoints": [
                    {
                      "geo:longitude": 90,
                      "geo:latitude": 44,
                      "geo:altitude": 84
                    },
                    {
                      "geo:longitude": 84,
                      "geo:latitude": -12,
                      "geo:altitude": 24
                    },
                    {
                      "geo:longitude": 131,
                      "geo:latitude": -36,
                      "geo:altitude": 29
                    },
                    {
                      "geo:longitude": 7,
                      "geo:latitude": 81,
                      "geo:altitude": -42
                    }
                  ]
                }
              ]
            }
          },
          "idan:Property_app": {
            "@type": "icm:PropertyExpectation",
            "icm:target": "_:application",
            "icm:params": {
              "app:appType": [
                {
                  "icm:value": "AWS MediaLive"
                },
                {
                  "icm:value": "Facebook Live"
                },
                {
                  "icm:value": "YouTube"
                }
              ]
            }
          },
          "idan:Reporting": {
            "@type": "icm:ReportingExpectation",
            "icm:target": "idan:EventLiveBroadcast",
            "icm:params": {
              "icm:reportingInterval": [
                {
                  "t:Duration": [
                    {
                      "t:numbericDuration": 10,
                      "t:temporalUnit": "unitMinute"
                    }
                  ]
                }
              ],
              "icm:reportingEvent": [
                "icm:StateComplies",
                "icm:StateDegrades"
              ]
            }
          }
        }
      }
    }
  },
  "tmfType": "Intent",
  "source": "Adapted from the example payload 'Intent_retrieve_example_response' of the TMF921 Intent Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### Intent NGSI-v2 normalized Example

Here is an example of a Intent in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Intent:20011",
  "type": "Intent",
  "tmfId": {
    "type": "Text",
    "value": "20011"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2023-10-23T00:30:00.00Z"
  },
  "description": {
    "type": "Text",
    "value": "Intent for ordering live broadcast service for an event"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2023-10-23T00:30:00.00Z",
      "endDateTime": "2024-10-19T23:30:00.00Z"
    }
  },
  "name": {
    "type": "Text",
    "value": "EventLiveBroadcast"
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2023-10-23T00:30:00.00Z"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "Created"
  },
  "statusChangeDate": {
    "type": "DateTime",
    "value": "2023-10-23T00:30:00.00Z"
  },
  "version": {
    "type": "Text",
    "value": "1.0"
  },
  "priority": {
    "type": "Text",
    "value": "1"
  },
  "context": {
    "type": "Text",
    "value": "Autonomous services"
  },
  "intentSpecification": {
    "type": "StructuredValue",
    "value": {
      "@type": "IntentSpecificationRef",
      "id": "EventLiveBroadcast_IntentSpec",
      "name": "EventLiveBroadcastIntentSpec",
      "@referredType": "IntentSpecification",
      "@href": "/intent/v5/IntentSpecification/EventLiveBroadcast_IntentSpec"
    }
  },
  "characteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "19997-pn",
        "name": "isTimeConstrained",
        "value": true,
        "valueType": "boolean",
        "@type": "BooleanCharacteristic"
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "user",
        "partyOrPartyRole": {
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
          "id": "19993",
          "@type": "PartyRef",
          "@referredType": "Individual"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      }
    ]
  },
  "expression": {
    "type": "StructuredValue",
    "value": {
      "@type": "JsonLdExpression",
      "iri": "https://mycsp.com:8080/tmf-api/rdfs/expression-example-1",
      "expressionValue": {
        "@context": {
          "icm": "http://www.models.tmforum.org/tio/v1.0.0/IntentCommonModel#",
          "cat": "http://www.operator.com/Catalog#",
          "idan": "http://www.idan-tmforum-catalyst.org/IntentDrivenAutonomousNetworks#",
          "xsd": "http://www.w3.org/2001/XMLSchema#",
          "t": "http://www.w3.org/2006/time#",
          "elb": "http://www.operator.com/Catalog/EventWirelessAccess#",
          "app": "http://www.operator.com/Catalog/StreamingApplication#",
          "geo": "https://tmforum.org/2020/07/geographicPoint#"
        },
        "idan:EventLiveBroadcast000001": {
          "@type": "icm:Intent",
          "icm:intentOwner": "idan:Salesforce",
          "icm:hasExpectation": {
            "idan:Delivery_service": {
              "@type": "icm:DeliveryExpectation",
              "icm:target": "_:service",
              "icm:params": {
                "icm:targetDescription": "cat:EventWirelessAccess"
              }
            },
            "idan:Delivery_app": {
              "@type": "icm:DeliveryExpectation",
              "icm:target": "_:application",
              "icm:params": {
                "icm:targetDescription": "cat:StreamingApplication"
              }
            },
            "idan:Property_service": {
              "@type": "icm:PropertyExpectation",
              "icm:target": "_:service",
              "icm:params": {
                "elb:serviceQuality": [
                  {
                    "icm:value": "4KUHD"
                  }
                ],
                "elb:numberOfParticipants": [
                  {
                    "icm:atMost": "200"
                  }
                ],
                "elb:areaOfService": [
                  {
                    "geo:geographicPoints": [
                      {
                        "geo:longitude": 90,
                        "geo:latitude": 44,
                        "geo:altitude": 84
                      },
                      {
                        "geo:longitude": 84,
                        "geo:latitude": -12,
                        "geo:altitude": 24
                      },
                      {
                        "geo:longitude": 131,
                        "geo:latitude": -36,
                        "geo:altitude": 29
                      },
                      {
                        "geo:longitude": 7,
                        "geo:latitude": 81,
                        "geo:altitude": -42
                      }
                    ]
                  }
                ]
              }
            },
            "idan:Property_app": {
              "@type": "icm:PropertyExpectation",
              "icm:target": "_:application",
              "icm:params": {
                "app:appType": [
                  {
                    "icm:value": "AWS MediaLive"
                  },
                  {
                    "icm:value": "Facebook Live"
                  },
                  {
                    "icm:value": "YouTube"
                  }
                ]
              }
            },
            "idan:Reporting": {
              "@type": "icm:ReportingExpectation",
              "icm:target": "idan:EventLiveBroadcast",
              "icm:params": {
                "icm:reportingInterval": [
                  {
                    "t:Duration": [
                      {
                        "t:numbericDuration": 10,
                        "t:temporalUnit": "unitMinute"
                      }
                    ]
                  }
                ],
                "icm:reportingEvent": [
                  "icm:StateComplies",
                  "icm:StateDegrades"
                ]
              }
            }
          }
        }
      }
    }
  },
  "tmfType": {
    "type": "Text",
    "value": "Intent"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Intent_retrieve_example_response' of the TMF921 Intent Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### Intent NGSI-LD key-values Example

Here is an example of a Intent in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Intent:20011",
  "type": "Intent",
  "tmfId": "20011",
  "creationDate": "2023-10-23T00:30:00.00Z",
  "description": "Intent for ordering live broadcast service for an event",
  "validFor": {
    "startDateTime": "2023-10-23T00:30:00.00Z",
    "endDateTime": "2024-10-19T23:30:00.00Z"
  },
  "name": "EventLiveBroadcast",
  "lastUpdate": "2023-10-23T00:30:00.00Z",
  "lifecycleStatus": "Created",
  "statusChangeDate": "2023-10-23T00:30:00.00Z",
  "version": "1.0",
  "priority": "1",
  "context": "Autonomous services",
  "intentSpecification": {
    "@type": "IntentSpecificationRef",
    "id": "EventLiveBroadcast_IntentSpec",
    "name": "EventLiveBroadcastIntentSpec",
    "@referredType": "IntentSpecification",
    "@href": "/intent/v5/IntentSpecification/EventLiveBroadcast_IntentSpec"
  },
  "characteristic": [
    {
      "id": "19997-pn",
      "name": "isTimeConstrained",
      "value": true,
      "valueType": "boolean",
      "@type": "BooleanCharacteristic"
    }
  ],
  "relatedParty": [
    {
      "role": "user",
      "partyOrPartyRole": {
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
        "id": "19993",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    }
  ],
  "expression": {
    "@type": "JsonLdExpression",
    "iri": "https://mycsp.com:8080/tmf-api/rdfs/expression-example-1",
    "expressionValue": {
      "@context": {
        "icm": "http://www.models.tmforum.org/tio/v1.0.0/IntentCommonModel#",
        "cat": "http://www.operator.com/Catalog#",
        "idan": "http://www.idan-tmforum-catalyst.org/IntentDrivenAutonomousNetworks#",
        "xsd": "http://www.w3.org/2001/XMLSchema#",
        "t": "http://www.w3.org/2006/time#",
        "elb": "http://www.operator.com/Catalog/EventWirelessAccess#",
        "app": "http://www.operator.com/Catalog/StreamingApplication#",
        "geo": "https://tmforum.org/2020/07/geographicPoint#"
      },
      "idan:EventLiveBroadcast000001": {
        "@type": "icm:Intent",
        "icm:intentOwner": "idan:Salesforce",
        "icm:hasExpectation": {
          "idan:Delivery_service": {
            "@type": "icm:DeliveryExpectation",
            "icm:target": "_:service",
            "icm:params": {
              "icm:targetDescription": "cat:EventWirelessAccess"
            }
          },
          "idan:Delivery_app": {
            "@type": "icm:DeliveryExpectation",
            "icm:target": "_:application",
            "icm:params": {
              "icm:targetDescription": "cat:StreamingApplication"
            }
          },
          "idan:Property_service": {
            "@type": "icm:PropertyExpectation",
            "icm:target": "_:service",
            "icm:params": {
              "elb:serviceQuality": [
                {
                  "icm:value": "4KUHD"
                }
              ],
              "elb:numberOfParticipants": [
                {
                  "icm:atMost": "200"
                }
              ],
              "elb:areaOfService": [
                {
                  "geo:geographicPoints": [
                    {
                      "geo:longitude": 90,
                      "geo:latitude": 44,
                      "geo:altitude": 84
                    },
                    {
                      "geo:longitude": 84,
                      "geo:latitude": -12,
                      "geo:altitude": 24
                    },
                    {
                      "geo:longitude": 131,
                      "geo:latitude": -36,
                      "geo:altitude": 29
                    },
                    {
                      "geo:longitude": 7,
                      "geo:latitude": 81,
                      "geo:altitude": -42
                    }
                  ]
                }
              ]
            }
          },
          "idan:Property_app": {
            "@type": "icm:PropertyExpectation",
            "icm:target": "_:application",
            "icm:params": {
              "app:appType": [
                {
                  "icm:value": "AWS MediaLive"
                },
                {
                  "icm:value": "Facebook Live"
                },
                {
                  "icm:value": "YouTube"
                }
              ]
            }
          },
          "idan:Reporting": {
            "@type": "icm:ReportingExpectation",
            "icm:target": "idan:EventLiveBroadcast",
            "icm:params": {
              "icm:reportingInterval": [
                {
                  "t:Duration": [
                    {
                      "t:numbericDuration": 10,
                      "t:temporalUnit": "unitMinute"
                    }
                  ]
                }
              ],
              "icm:reportingEvent": [
                "icm:StateComplies",
                "icm:StateDegrades"
              ]
            }
          }
        }
      }
    }
  },
  "tmfType": "Intent",
  "source": "Adapted from the example payload 'Intent_retrieve_example_response' of the TMF921 Intent Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Intent/context.jsonld"
  ]
}
```

</details>

#### Intent NGSI-LD normalized Example

Here is an example of a Intent in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Intent:20011",
  "type": "Intent",
  "tmfId": {
    "type": "Property",
    "value": "20011"
  },
  "creationDate": {
    "type": "Property",
    "value": "2023-10-23T00:30:00.00Z"
  },
  "description": {
    "type": "Property",
    "value": "Intent for ordering live broadcast service for an event"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2023-10-23T00:30:00.00Z",
      "endDateTime": "2024-10-19T23:30:00.00Z"
    }
  },
  "name": {
    "type": "Property",
    "value": "EventLiveBroadcast"
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2023-10-23T00:30:00.00Z"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "Created"
  },
  "statusChangeDate": {
    "type": "Property",
    "value": "2023-10-23T00:30:00.00Z"
  },
  "version": {
    "type": "Property",
    "value": "1.0"
  },
  "priority": {
    "type": "Property",
    "value": "1"
  },
  "context": {
    "type": "Property",
    "value": "Autonomous services"
  },
  "intentSpecification": {
    "type": "Property",
    "value": {
      "@type": "IntentSpecificationRef",
      "id": "EventLiveBroadcast_IntentSpec",
      "name": "EventLiveBroadcastIntentSpec",
      "@referredType": "IntentSpecification",
      "@href": "/intent/v5/IntentSpecification/EventLiveBroadcast_IntentSpec"
    }
  },
  "characteristic": {
    "type": "Property",
    "value": [
      {
        "id": "19997-pn",
        "name": "isTimeConstrained",
        "value": true,
        "valueType": "boolean",
        "@type": "BooleanCharacteristic"
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "user",
        "partyOrPartyRole": {
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
          "id": "19993",
          "@type": "PartyRef",
          "@referredType": "Individual"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      }
    ]
  },
  "expression": {
    "type": "Property",
    "value": {
      "@type": "JsonLdExpression",
      "iri": "https://mycsp.com:8080/tmf-api/rdfs/expression-example-1",
      "expressionValue": {
        "@context": {
          "icm": "http://www.models.tmforum.org/tio/v1.0.0/IntentCommonModel#",
          "cat": "http://www.operator.com/Catalog#",
          "idan": "http://www.idan-tmforum-catalyst.org/IntentDrivenAutonomousNetworks#",
          "xsd": "http://www.w3.org/2001/XMLSchema#",
          "t": "http://www.w3.org/2006/time#",
          "elb": "http://www.operator.com/Catalog/EventWirelessAccess#",
          "app": "http://www.operator.com/Catalog/StreamingApplication#",
          "geo": "https://tmforum.org/2020/07/geographicPoint#"
        },
        "idan:EventLiveBroadcast000001": {
          "@type": "icm:Intent",
          "icm:intentOwner": "idan:Salesforce",
          "icm:hasExpectation": {
            "idan:Delivery_service": {
              "@type": "icm:DeliveryExpectation",
              "icm:target": "_:service",
              "icm:params": {
                "icm:targetDescription": "cat:EventWirelessAccess"
              }
            },
            "idan:Delivery_app": {
              "@type": "icm:DeliveryExpectation",
              "icm:target": "_:application",
              "icm:params": {
                "icm:targetDescription": "cat:StreamingApplication"
              }
            },
            "idan:Property_service": {
              "@type": "icm:PropertyExpectation",
              "icm:target": "_:service",
              "icm:params": {
                "elb:serviceQuality": [
                  {
                    "icm:value": "4KUHD"
                  }
                ],
                "elb:numberOfParticipants": [
                  {
                    "icm:atMost": "200"
                  }
                ],
                "elb:areaOfService": [
                  {
                    "geo:geographicPoints": [
                      {
                        "geo:longitude": 90,
                        "geo:latitude": 44,
                        "geo:altitude": 84
                      },
                      {
                        "geo:longitude": 84,
                        "geo:latitude": -12,
                        "geo:altitude": 24
                      },
                      {
                        "geo:longitude": 131,
                        "geo:latitude": -36,
                        "geo:altitude": 29
                      },
                      {
                        "geo:longitude": 7,
                        "geo:latitude": 81,
                        "geo:altitude": -42
                      }
                    ]
                  }
                ]
              }
            },
            "idan:Property_app": {
              "@type": "icm:PropertyExpectation",
              "icm:target": "_:application",
              "icm:params": {
                "app:appType": [
                  {
                    "icm:value": "AWS MediaLive"
                  },
                  {
                    "icm:value": "Facebook Live"
                  },
                  {
                    "icm:value": "YouTube"
                  }
                ]
              }
            },
            "idan:Reporting": {
              "@type": "icm:ReportingExpectation",
              "icm:target": "idan:EventLiveBroadcast",
              "icm:params": {
                "icm:reportingInterval": [
                  {
                    "t:Duration": [
                      {
                        "t:numbericDuration": 10,
                        "t:temporalUnit": "unitMinute"
                      }
                    ]
                  }
                ],
                "icm:reportingEvent": [
                  "icm:StateComplies",
                  "icm:StateDegrades"
                ]
              }
            }
          }
        }
      }
    }
  },
  "tmfType": {
    "type": "Property",
    "value": "Intent"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Intent_retrieve_example_response' of the TMF921 Intent Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Intent/context.jsonld"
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

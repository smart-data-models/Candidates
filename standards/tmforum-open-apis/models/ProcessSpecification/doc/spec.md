<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ProcessSpecification
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **ProcessSpecification is a class that allow to describe a process design. A process instance will use a ProcessSpecification as reference. (TM Forum TMF701 Process Management 5.0.0, OpenAPI component ProcessSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ProcessSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ProcessSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ProcessSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProcessSpecification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Description of the process specification. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/description](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/description)
- `lastUpdate[date-time]`: Date and time of the last update of the process specification. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/lastUpdate](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/lastUpdate)
- `processSpecificationPolicy[array]`: A list of policies related to this process specification to dynamically reference and comply with predefined policies, for example for approval process, onboarding process or eligibility check tasks. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/processSpecificationPolicy](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/processSpecificationPolicy)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status of this process specification, for example: draft, underReview, inProduction, released, deprecated. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/lifecycleStatus)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/validFor](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETF-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETF-RFC-3339 format
- `version[string]`: the process specification version. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/version](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/version)
- `attachment[array]`: Attachments that are of relevance to this process specification, such as picture, document, media. This could be for example a how-to or a faq to explain this process specification. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/attachment](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/attachment)
- `taskSpecification[array]`: A list of task specifications that define the tasks that can potentially be instantiated within a process that is instantiated from this process specification. In TMF this is an array of TaskSpecificationRef objects; here the NGSI-LD ids of the referenced TaskSpecification entities (urn:ngsi-ld:TaskSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/taskSpecification](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/taskSpecification)
- `channel[array]`: A list of channels where Processes instantiated from this ProcessSpecification could be executed. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/channel](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/channel)
- `processSpecificationCharacteristic[array]`: List of characteristics that the process specification can take. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/processSpecificationCharacteristic](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/processSpecificationCharacteristic)
- `relatedParty[array]`: Parties who manage or otherwise have an interest in this process Specification. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/relatedParty](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/relatedParty)
- `processSpecificationRelationship[array]`: A list of design-time policy links from the current ProcessSpecification to other ProcessSpecifications, declaring which instance-level relationships are permitted or expected via relationshipType (e.g., Trigger/BeTriggeredBy, DelegateTo/BeDelegatedBy, DependOn/RequiredBy). Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/processSpecificationRelationship](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/processSpecificationRelationship)
- `name[string]`: Name given to the process specification. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/name](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/name)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `name`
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
ProcessSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ProcessSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ProcessSpecification
      description: NGSI-LD Entity type. It must be equal to 'ProcessSpecification'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ProcessSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProcessSpecification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: Description of the process specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/description
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update of the process specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/lastUpdate
    processSpecificationPolicy:
      type: array
      items:
        description: Reference to managed Policy object
        allOf:
        - description: Entity reference schema to be use for all entityRef class.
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
      description: A list of policies related to this process specification to dynamically reference and comply with predefined policies, for example for approval process, onboarding process or eligibility check tasks.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/processSpecificationPolicy
    lifecycleStatus:
      type: string
      description: 'Used to indicate the current lifecycle status of this process specification, for example: draft, underReview, inProduction, released, deprecated'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/lifecycleStatus
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/validFor
      properties:
        startDateTime:
          description: Start of the time period, using IETF-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
        endDateTime:
          description: End of the time period, using IETF-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
    version:
      type: string
      description: the process specification version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/version
    attachment:
      type: array
      items:
        type: object
        description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself
        anyOf:
        - description: Complements the description of an element (for instance a product) through video, pictures...
          allOf:
          - type: object
            description: Base entity schema for use in TM Forum Open APIs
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
              description: The URL pointing to the attachment content held in an external system, such as a content management system or document repository. Mutually exclusive with content.
              examples:
              - https://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
            content:
              type: string
              format: base64
              description: The actual contents of the attachment object, embedded inline and encoded as base64. Mutually exclusive with url.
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
              description: 'A technical characterization of the attachment content format using an IETF Media Type, for example application/pdf or image/png. Note: this property is named mimeType for historical reasons.'
        - description: Attachment reference. An attachment complements the description of an element (for instance a product) through video, pictures
          allOf:
          - description: Entity reference schema to be use for all entityRef class.
            allOf:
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
          - {}
      description: Attachments that are of relevance to this process specification, such as picture, document, media. This could be for example a how-to or a faq to explain this process specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/attachment
    taskSpecification:
      type: array
      items:
        type: string
        format: uri
      description: A list of task specifications that define the tasks that can potentially be instantiated within a process that is instantiated from this process specification. In TMF this is an array of TaskSpecificationRef objects; here the NGSI-LD ids of the referenced TaskSpecification entities (urn:ngsi-ld:TaskSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/taskSpecification
    channel:
      type: array
      items:
        type: object
        description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
        allOf:
        - description: Entity reference schema to be use for all entityRef class.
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
      description: A list of channels where Processes instantiated from this ProcessSpecification could be executed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/channel
    processSpecificationCharacteristic:
      type: array
      items:
        description: This class defines a characteristic specification.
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
        - modality:
            type: string
            description: modality of use of this characteristic specification
          characteristicSpecification:
            description: This class defines a characteristic specification.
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
              properties:
                id:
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
                    startDateTime: {}
                    endDateTime: {}
                minCardinality:
                  type: integer
                  description: The minimum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where zero is the value for the minCardinality.
                maxCardinality:
                  type: integer
                  description: The maximum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where five is the value for the maxCardinality.
                isUnique:
                  type: boolean
                  description: Specifies if the value of this characteristic is unique across all entities instantiated from the specification that uses this characteristic. For example, consider a ProductSpecification for a set-top box, with a CharacteristicSpecification cardID. Each set-top box must have a different value for cardID, so this isUnique attribute would be set to true for the characteristic.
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
                    description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Characteristic specifications. The specification characteristic is embedded within the specification whose ID and href are in this entity, and identified by its ID.
                    allOf:
                    - {}
                    - {}
                  description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Specification Characteristics.
                characteristicValueSpecification:
                  type: array
                  items:
                    description: 'specification of a value (number or text or an object) that can be assigned to a Characteristic. This is an abstract base class, the actual value is in one of the strongly-typed subclasses : BooleanArrayCharacteristicValueSpecification, BooleanCharacteristicValueSpecification, FloatArrayCharacteristicValueSpecification, FloatCharacteristicValueSpecification, IntegerArrayCharacteristicValueSpecification, IntegerCharacteristicValueSpecification, MapArrayCharacteristicValueSpecification, MapCharacteristicValueSpecification, NumberArrayCharacteristicValueSpecification, NumberCharacteristicValueSpecification, ObjectArrayCharacteristicValueSpecification, ObjectCharacteristicValueSpecification, StringArrayCharacteristicValueSpecification, StringCharacteristicValueSpecification...'
                    allOf:
                    - {}
                    - {}
                  description: A CharacteristicValueSpecification object is used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a CharacteristicSpecification object. The values of the attributes in the CharacteristicValueSpecification object describe the values of the attributes that a corresponding Characteristic object can take on.
              required:
              - name
              - valueType
      description: List of characteristics that the process specification can take
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/processSpecificationCharacteristic
    relatedParty:
      type: array
      items:
        description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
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
            - description: A Party reference
              allOf:
              - $ref: '#/$defs/EntityRef'
              - '@type':
                  type: string
                  enum:
                  - PartyRef
            - description: Party role reference. A party role represents the part played by a party in a given context.
              allOf:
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
      description: Parties who manage or otherwise have an interest in this process Specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/relatedParty
    processSpecificationRelationship:
      type: array
      items:
        description: A relationship (triggers, delegates, etc...) between/among process specifications.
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
            description: Type of relationship such as triggers, delegates, etc.
          processSpecification:
            description: A reference to a process specification defined on design time
            allOf:
            - description: Entity reference schema to be use for all entityRef class.
              allOf:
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
              properties:
                version:
                  type: string
                  description: The version of the referred process specification.
      description: A list of design-time policy links from the current ProcessSpecification to other ProcessSpecifications, declaring which instance-level relationships are permitted or expected via relationshipType (e.g., Trigger/BeTriggeredBy, DelegateTo/BeDelegatedBy, DependOn/RequiredBy).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/processSpecificationRelationship
    name:
      type: string
      description: Name given to the process specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/ProcessSpecification/properties/name
  type: object
  description: ProcessSpecification is a class that allow to describe a process design. A process instance will use a ProcessSpecification as reference. (TM Forum TMF701 Process Management 5.0.0, OpenAPI component ProcessSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  - name
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProcessSpecification/schema.json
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

#### ProcessSpecification NGSI-v2 key-values Example

Here is an example of a ProcessSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProcessSpecification:OC54",
  "type": "ProcessSpecification",
  "tmfId": "OC54",
  "lifecycleStatus": "onDesign",
  "version": "1",
  "lastUpdate": "2023-12-30T09:42:25.747Z",
  "name": "orderCapture",
  "description": "Description of the order capture process for all channels",
  "attachment": [
    {
      "attachmentType": "TaskDocumentation",
      "description": "description of the business process with examples",
      "mimeType": "application/pdf",
      "name": "pfs-1-doc",
      "url": "https://mycsp.com/content/4aafacbd-11ff-4dc8-b445-305f2215715f",
      "size": {
        "amount": 2423,
        "units": "Mb"
      },
      "validFor": {
        "startDateTime": "2030-04-10T23:20:50.52Z"
      },
      "@type": "Attachment"
    }
  ],
  "processSpecificationCharacteristic": [
    {
      "modality": "input",
      "@type": "FlowCharacteristicSpecification",
      "characteristicSpecification": {
        "configurable": true,
        "description": "product offering that the customer wishes to have",
        "extensible": false,
        "isUnique": false,
        "maxCardinality": 1,
        "minCardinality": 0,
        "valueType": "object",
        "name": "productOfferingRef",
        "@type": "CharacteristicSpecification",
        "@valueSchemaLocation": "https://www.mycsp.com/tmfapis/productCatalog/v5/schema/productOfferingRef.json"
      }
    }
  ],
  "relatedParty": [
    {
      "role": "designer",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "4cf-mg1",
        "href": "https://www.mycsp.com/tmfapis/partyManagement/v5/individual/4cf-mg1",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    },
    {
      "role": "approver",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "fp5-559",
        "href": "https://www.mycsp.com/tmfapis/partyManagement/v5/individual/fp5-559",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "taskSpecification": [
    "urn:ngsi-ld:TaskSpecification:tfs99",
    "urn:ngsi-ld:TaskSpecification:tfs0",
    "urn:ngsi-ld:TaskSpecification:tfs1",
    "urn:ngsi-ld:TaskSpecification:tfs2",
    "urn:ngsi-ld:TaskSpecification:tfs3"
  ],
  "tmfType": "ProcessSpecification",
  "source": "Adapted from the example payload 'retrieveProcessSpecificationById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ProcessSpecification NGSI-v2 normalized Example

Here is an example of a ProcessSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProcessSpecification:OC54",
  "type": "ProcessSpecification",
  "tmfId": {
    "type": "Text",
    "value": "OC54"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "onDesign"
  },
  "version": {
    "type": "Text",
    "value": "1"
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2023-12-30T09:42:25.747Z"
  },
  "name": {
    "type": "Text",
    "value": "orderCapture"
  },
  "description": {
    "type": "Text",
    "value": "Description of the order capture process for all channels"
  },
  "attachment": {
    "type": "StructuredValue",
    "value": [
      {
        "attachmentType": "TaskDocumentation",
        "description": "description of the business process with examples",
        "mimeType": "application/pdf",
        "name": "pfs-1-doc",
        "url": "https://mycsp.com/content/4aafacbd-11ff-4dc8-b445-305f2215715f",
        "size": {
          "amount": 2423,
          "units": "Mb"
        },
        "validFor": {
          "startDateTime": "2030-04-10T23:20:50.52Z"
        },
        "@type": "Attachment"
      }
    ]
  },
  "processSpecificationCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "modality": "input",
        "@type": "FlowCharacteristicSpecification",
        "characteristicSpecification": {
          "configurable": true,
          "description": "product offering that the customer wishes to have",
          "extensible": false,
          "isUnique": false,
          "maxCardinality": 1,
          "minCardinality": 0,
          "valueType": "object",
          "name": "productOfferingRef",
          "@type": "CharacteristicSpecification",
          "@valueSchemaLocation": "https://www.mycsp.com/tmfapis/productCatalog/v5/schema/productOfferingRef.json"
        }
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "designer",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "4cf-mg1",
          "href": "https://www.mycsp.com/tmfapis/partyManagement/v5/individual/4cf-mg1",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      },
      {
        "role": "approver",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "fp5-559",
          "href": "https://www.mycsp.com/tmfapis/partyManagement/v5/individual/fp5-559",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "taskSpecification": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:TaskSpecification:tfs99",
      "urn:ngsi-ld:TaskSpecification:tfs0",
      "urn:ngsi-ld:TaskSpecification:tfs1",
      "urn:ngsi-ld:TaskSpecification:tfs2",
      "urn:ngsi-ld:TaskSpecification:tfs3"
    ]
  },
  "tmfType": {
    "type": "Text",
    "value": "ProcessSpecification"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'retrieveProcessSpecificationById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ProcessSpecification NGSI-LD key-values Example

Here is an example of a ProcessSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProcessSpecification:OC54",
  "type": "ProcessSpecification",
  "tmfId": "OC54",
  "lifecycleStatus": "onDesign",
  "version": "1",
  "lastUpdate": "2023-12-30T09:42:25.747Z",
  "name": "orderCapture",
  "description": "Description of the order capture process for all channels",
  "attachment": [
    {
      "attachmentType": "TaskDocumentation",
      "description": "description of the business process with examples",
      "mimeType": "application/pdf",
      "name": "pfs-1-doc",
      "url": "https://mycsp.com/content/4aafacbd-11ff-4dc8-b445-305f2215715f",
      "size": {
        "amount": 2423,
        "units": "Mb"
      },
      "validFor": {
        "startDateTime": "2030-04-10T23:20:50.52Z"
      },
      "@type": "Attachment"
    }
  ],
  "processSpecificationCharacteristic": [
    {
      "modality": "input",
      "@type": "FlowCharacteristicSpecification",
      "characteristicSpecification": {
        "configurable": true,
        "description": "product offering that the customer wishes to have",
        "extensible": false,
        "isUnique": false,
        "maxCardinality": 1,
        "minCardinality": 0,
        "valueType": "object",
        "name": "productOfferingRef",
        "@type": "CharacteristicSpecification",
        "@valueSchemaLocation": "https://www.mycsp.com/tmfapis/productCatalog/v5/schema/productOfferingRef.json"
      }
    }
  ],
  "relatedParty": [
    {
      "role": "designer",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "4cf-mg1",
        "href": "https://www.mycsp.com/tmfapis/partyManagement/v5/individual/4cf-mg1",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    },
    {
      "role": "approver",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "fp5-559",
        "href": "https://www.mycsp.com/tmfapis/partyManagement/v5/individual/fp5-559",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "taskSpecification": [
    "urn:ngsi-ld:TaskSpecification:tfs99",
    "urn:ngsi-ld:TaskSpecification:tfs0",
    "urn:ngsi-ld:TaskSpecification:tfs1",
    "urn:ngsi-ld:TaskSpecification:tfs2",
    "urn:ngsi-ld:TaskSpecification:tfs3"
  ],
  "tmfType": "ProcessSpecification",
  "source": "Adapted from the example payload 'retrieveProcessSpecificationById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProcessSpecification/context.jsonld"
  ]
}
```

</details>

#### ProcessSpecification NGSI-LD normalized Example

Here is an example of a ProcessSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProcessSpecification:OC54",
  "type": "ProcessSpecification",
  "tmfId": {
    "type": "Property",
    "value": "OC54"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "onDesign"
  },
  "version": {
    "type": "Property",
    "value": "1"
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2023-12-30T09:42:25.747Z"
  },
  "name": {
    "type": "Property",
    "value": "orderCapture"
  },
  "description": {
    "type": "Property",
    "value": "Description of the order capture process for all channels"
  },
  "attachment": {
    "type": "Property",
    "value": [
      {
        "attachmentType": "TaskDocumentation",
        "description": "description of the business process with examples",
        "mimeType": "application/pdf",
        "name": "pfs-1-doc",
        "url": "https://mycsp.com/content/4aafacbd-11ff-4dc8-b445-305f2215715f",
        "size": {
          "amount": 2423,
          "units": "Mb"
        },
        "validFor": {
          "startDateTime": "2030-04-10T23:20:50.52Z"
        },
        "@type": "Attachment"
      }
    ]
  },
  "processSpecificationCharacteristic": {
    "type": "Property",
    "value": [
      {
        "modality": "input",
        "@type": "FlowCharacteristicSpecification",
        "characteristicSpecification": {
          "configurable": true,
          "description": "product offering that the customer wishes to have",
          "extensible": false,
          "isUnique": false,
          "maxCardinality": 1,
          "minCardinality": 0,
          "valueType": "object",
          "name": "productOfferingRef",
          "@type": "CharacteristicSpecification",
          "@valueSchemaLocation": "https://www.mycsp.com/tmfapis/productCatalog/v5/schema/productOfferingRef.json"
        }
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "designer",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "4cf-mg1",
          "href": "https://www.mycsp.com/tmfapis/partyManagement/v5/individual/4cf-mg1",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      },
      {
        "role": "approver",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "fp5-559",
          "href": "https://www.mycsp.com/tmfapis/partyManagement/v5/individual/fp5-559",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "taskSpecification": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:TaskSpecification:tfs99",
      "urn:ngsi-ld:TaskSpecification:tfs0",
      "urn:ngsi-ld:TaskSpecification:tfs1",
      "urn:ngsi-ld:TaskSpecification:tfs2",
      "urn:ngsi-ld:TaskSpecification:tfs3"
    ]
  },
  "tmfType": {
    "type": "Property",
    "value": "ProcessSpecification"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'retrieveProcessSpecificationById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProcessSpecification/context.jsonld"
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

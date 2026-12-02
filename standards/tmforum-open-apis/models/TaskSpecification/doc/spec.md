<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: TaskSpecification
=========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **TaskSpecification is a class that allow to describe a task design. A task design defines the tasks that can potentially be instantiated within a process that is instantiated from this process specification. (TM Forum TMF701 Process Management 5.0.0, OpenAPI component TaskSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:TaskSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'TaskSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'TaskSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:TaskSpecification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Description of the TaskSpecification. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/description](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/description)
- `taskType[string]`: The type of the task, the BPMN standard distinguish different types of tasks like sendTask, receiveTask, userTask, manualTask, scriptTask, businessRuleTask. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/taskType](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/taskType)
- `lastUpdate[date-time]`: Date and time of the last update of the TaskSpecification. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/lastUpdate](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status of this TaskSpecification, for example: onDesign, active, deprecated. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/lifecycleStatus)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/validFor](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETF-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETF-RFC-3339 format
- `version[string]`: taskSpecification version. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/version](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/version)
- `attachment[array]`: Attachments that are of relevance to this TaskSpecification, such as picture, document, media. This could be for example a how-to or a faq to explain this TaskSpecification. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/attachment](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/attachment)
- `taskSpecificationRelationship[array]`: A list of tasks related to this task, representing dependencies, sequencing, or logical associations. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/taskSpecificationRelationship](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/taskSpecificationRelationship)
- `channel[array]`: A list of channels where Tasks instantiated from this TaskSpecification could be executed. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/channel](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/channel)
- `taskSpecificationCharacteristic[array]`: List of characteristics that the TaskSpecification can take. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/taskSpecificationCharacteristic](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/taskSpecificationCharacteristic)
- `relatedParty[array]`: Parties who manage or otherwise have an interest in this TaskSpecification. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/relatedParty](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/relatedParty)
- `relatedProcessSpecification[array]`: A related ProcessSpecification (for example when the TaskSpecification completion requires another ProcessSpecification to be triggered & completed). Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/relatedProcessSpecification](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/relatedProcessSpecification)
- `taskSpecificationPolicy[array]`: A list of policies related to this taskSpecification. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/taskSpecificationPolicy](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/taskSpecificationPolicy)
- `name[string]`: Name given to the TaskSpecification. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/name](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/name)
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
TaskSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:TaskSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - TaskSpecification
      description: NGSI-LD Entity type. It must be equal to 'TaskSpecification'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''TaskSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:TaskSpecification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: Description of the TaskSpecification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/description
    taskType:
      type: string
      description: The type of the task, the BPMN standard distinguish different types of tasks like sendTask, receiveTask, userTask, manualTask, scriptTask, businessRuleTask.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/taskType
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update of the TaskSpecification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: 'Used to indicate the current lifecycle status of this TaskSpecification, for example: onDesign, active, deprecated'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/lifecycleStatus
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/validFor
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
      description: taskSpecification version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/version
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
      description: Attachments that are of relevance to this TaskSpecification, such as picture, document, media. This could be for example a how-to or a faq to explain this TaskSpecification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/attachment
    taskSpecificationRelationship:
      type: array
      items:
        description: A relationship (triggers, delegates, etc...) between/among task specifications.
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
          taskSpecification:
            description: A reference to a TaskSpecification defined on design-time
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
                  description: The version of the referred task specification.
      description: A list of tasks related to this task, representing dependencies, sequencing, or logical associations.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/taskSpecificationRelationship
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
      description: A list of channels where Tasks instantiated from this TaskSpecification could be executed.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/channel
    taskSpecificationCharacteristic:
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
      description: List of characteristics that the TaskSpecification can take
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/taskSpecificationCharacteristic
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
      description: Parties who manage or otherwise have an interest in this TaskSpecification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/relatedParty
    relatedProcessSpecification:
      type: array
      items:
        description: A reference to an external process specification which can be triggered, stopped or updated following this task design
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
            type: string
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
      description: A related ProcessSpecification (for example when the TaskSpecification completion requires another ProcessSpecification to be triggered & completed)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/relatedProcessSpecification
    taskSpecificationPolicy:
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
      description: A list of policies related to this taskSpecification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/taskSpecificationPolicy
    name:
      type: string
      description: Name given to the TaskSpecification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/TaskSpecification/properties/name
  type: object
  description: TaskSpecification is a class that allow to describe a task design. A task design defines the tasks that can potentially be instantiated within a process that is instantiated from this process specification. (TM Forum TMF701 Process Management 5.0.0, OpenAPI component TaskSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  - name
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TaskSpecification/schema.json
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

#### TaskSpecification NGSI-v2 key-values Example

Here is an example of a TaskSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TaskSpecification:tfs0",
  "type": "TaskSpecification",
  "tmfId": "tfs0",
  "description": "Check Offer Eligibility",
  "lastUpdate": "2024-04-30T13:03:57.839Z",
  "lifecycleStatus": "active",
  "name": "Eligibility Check",
  "taskType": "businessRuleTask",
  "version": "1",
  "attachment": [
    {
      "attachmentType": "TaskDocumentation",
      "description": "description of the business rules to apply in order to confirm or not the eligibility",
      "mimeType": "application/pdf",
      "name": "tfs-2-doc",
      "url": "http://host/content/dgpp5466-11ff-4dc8-pm55-4366ht7c43hl",
      "size": {
        "amount": 2105,
        "units": "Mb"
      },
      "validFor": {
        "startDateTime": "2024-04-12T23:20:50.52Z"
      },
      "@type": "Attachment"
    }
  ],
  "taskSpecificationCharacteristic": [
    {
      "modality": "input",
      "@type": "FlowCharacteristicSpecification",
      "characteristicSpecification": {
        "configurable": true,
        "description": "identification of product offering that the customer wishes to have",
        "extensible": false,
        "isUnique": false,
        "maxCardinality": 1,
        "minCardinality": 0,
        "name": "productOfferingRef",
        "valueType": "object",
        "@type": "CharacteristicSpecification",
        "@valueSchemaLocation": "https://www.mycsp.com/tmfapis/productCatalog/v5/schema/productOfferingRef.json"
      }
    },
    {
      "modality": "output",
      "@type": "FlowCharacteristicSpecification",
      "characteristicSpecification": {
        "configurable": true,
        "description": "the qualification result of the eligibility check",
        "extensible": false,
        "isUnique": false,
        "maxCardinality": 1,
        "minCardinality": 1,
        "name": "qualification result",
        "valueType": "string",
        "@type": "CharacteristicSpecification"
      }
    }
  ],
  "taskSpecificationRelationship": [
    {
      "relationshipType": "nextTask",
      "@type": "TaskSpecificationRelationship",
      "taskSpecification": {
        "id": "tfs1",
        "href": "https://www.mycsp.com/tmfapis/processManagement/v5/taskSpecification/tfs1",
        "name": "Initialize ShoppingCart",
        "@referredType": "TaskSpecification",
        "@type": "TaskSpecificationRef"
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
  "validFor": {
    "startDateTime": "2024-12-30T13:03:57.839Z"
  },
  "tmfType": "TaskSpecification",
  "source": "Adapted from the example payload 'retrieveTaskSpecificationById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### TaskSpecification NGSI-v2 normalized Example

Here is an example of a TaskSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TaskSpecification:tfs0",
  "type": "TaskSpecification",
  "tmfId": {
    "type": "Text",
    "value": "tfs0"
  },
  "description": {
    "type": "Text",
    "value": "Check Offer Eligibility"
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2024-04-30T13:03:57.839Z"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "active"
  },
  "name": {
    "type": "Text",
    "value": "Eligibility Check"
  },
  "taskType": {
    "type": "Text",
    "value": "businessRuleTask"
  },
  "version": {
    "type": "Text",
    "value": "1"
  },
  "attachment": {
    "type": "StructuredValue",
    "value": [
      {
        "attachmentType": "TaskDocumentation",
        "description": "description of the business rules to apply in order to confirm or not the eligibility",
        "mimeType": "application/pdf",
        "name": "tfs-2-doc",
        "url": "http://host/content/dgpp5466-11ff-4dc8-pm55-4366ht7c43hl",
        "size": {
          "amount": 2105,
          "units": "Mb"
        },
        "validFor": {
          "startDateTime": "2024-04-12T23:20:50.52Z"
        },
        "@type": "Attachment"
      }
    ]
  },
  "taskSpecificationCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "modality": "input",
        "@type": "FlowCharacteristicSpecification",
        "characteristicSpecification": {
          "configurable": true,
          "description": "identification of product offering that the customer wishes to have",
          "extensible": false,
          "isUnique": false,
          "maxCardinality": 1,
          "minCardinality": 0,
          "name": "productOfferingRef",
          "valueType": "object",
          "@type": "CharacteristicSpecification",
          "@valueSchemaLocation": "https://www.mycsp.com/tmfapis/productCatalog/v5/schema/productOfferingRef.json"
        }
      },
      {
        "modality": "output",
        "@type": "FlowCharacteristicSpecification",
        "characteristicSpecification": {
          "configurable": true,
          "description": "the qualification result of the eligibility check",
          "extensible": false,
          "isUnique": false,
          "maxCardinality": 1,
          "minCardinality": 1,
          "name": "qualification result",
          "valueType": "string",
          "@type": "CharacteristicSpecification"
        }
      }
    ]
  },
  "taskSpecificationRelationship": {
    "type": "StructuredValue",
    "value": [
      {
        "relationshipType": "nextTask",
        "@type": "TaskSpecificationRelationship",
        "taskSpecification": {
          "id": "tfs1",
          "href": "https://www.mycsp.com/tmfapis/processManagement/v5/taskSpecification/tfs1",
          "name": "Initialize ShoppingCart",
          "@referredType": "TaskSpecification",
          "@type": "TaskSpecificationRef"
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
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2024-12-30T13:03:57.839Z"
    }
  },
  "tmfType": {
    "type": "Text",
    "value": "TaskSpecification"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'retrieveTaskSpecificationById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### TaskSpecification NGSI-LD key-values Example

Here is an example of a TaskSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TaskSpecification:tfs0",
  "type": "TaskSpecification",
  "tmfId": "tfs0",
  "description": "Check Offer Eligibility",
  "lastUpdate": "2024-04-30T13:03:57.839Z",
  "lifecycleStatus": "active",
  "name": "Eligibility Check",
  "taskType": "businessRuleTask",
  "version": "1",
  "attachment": [
    {
      "attachmentType": "TaskDocumentation",
      "description": "description of the business rules to apply in order to confirm or not the eligibility",
      "mimeType": "application/pdf",
      "name": "tfs-2-doc",
      "url": "http://host/content/dgpp5466-11ff-4dc8-pm55-4366ht7c43hl",
      "size": {
        "amount": 2105,
        "units": "Mb"
      },
      "validFor": {
        "startDateTime": "2024-04-12T23:20:50.52Z"
      },
      "@type": "Attachment"
    }
  ],
  "taskSpecificationCharacteristic": [
    {
      "modality": "input",
      "@type": "FlowCharacteristicSpecification",
      "characteristicSpecification": {
        "configurable": true,
        "description": "identification of product offering that the customer wishes to have",
        "extensible": false,
        "isUnique": false,
        "maxCardinality": 1,
        "minCardinality": 0,
        "name": "productOfferingRef",
        "valueType": "object",
        "@type": "CharacteristicSpecification",
        "@valueSchemaLocation": "https://www.mycsp.com/tmfapis/productCatalog/v5/schema/productOfferingRef.json"
      }
    },
    {
      "modality": "output",
      "@type": "FlowCharacteristicSpecification",
      "characteristicSpecification": {
        "configurable": true,
        "description": "the qualification result of the eligibility check",
        "extensible": false,
        "isUnique": false,
        "maxCardinality": 1,
        "minCardinality": 1,
        "name": "qualification result",
        "valueType": "string",
        "@type": "CharacteristicSpecification"
      }
    }
  ],
  "taskSpecificationRelationship": [
    {
      "relationshipType": "nextTask",
      "@type": "TaskSpecificationRelationship",
      "taskSpecification": {
        "id": "tfs1",
        "href": "https://www.mycsp.com/tmfapis/processManagement/v5/taskSpecification/tfs1",
        "name": "Initialize ShoppingCart",
        "@referredType": "TaskSpecification",
        "@type": "TaskSpecificationRef"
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
  "validFor": {
    "startDateTime": "2024-12-30T13:03:57.839Z"
  },
  "tmfType": "TaskSpecification",
  "source": "Adapted from the example payload 'retrieveTaskSpecificationById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TaskSpecification/context.jsonld"
  ]
}
```

</details>

#### TaskSpecification NGSI-LD normalized Example

Here is an example of a TaskSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TaskSpecification:tfs0",
  "type": "TaskSpecification",
  "tmfId": {
    "type": "Property",
    "value": "tfs0"
  },
  "description": {
    "type": "Property",
    "value": "Check Offer Eligibility"
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2024-04-30T13:03:57.839Z"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "active"
  },
  "name": {
    "type": "Property",
    "value": "Eligibility Check"
  },
  "taskType": {
    "type": "Property",
    "value": "businessRuleTask"
  },
  "version": {
    "type": "Property",
    "value": "1"
  },
  "attachment": {
    "type": "Property",
    "value": [
      {
        "attachmentType": "TaskDocumentation",
        "description": "description of the business rules to apply in order to confirm or not the eligibility",
        "mimeType": "application/pdf",
        "name": "tfs-2-doc",
        "url": "http://host/content/dgpp5466-11ff-4dc8-pm55-4366ht7c43hl",
        "size": {
          "amount": 2105,
          "units": "Mb"
        },
        "validFor": {
          "startDateTime": "2024-04-12T23:20:50.52Z"
        },
        "@type": "Attachment"
      }
    ]
  },
  "taskSpecificationCharacteristic": {
    "type": "Property",
    "value": [
      {
        "modality": "input",
        "@type": "FlowCharacteristicSpecification",
        "characteristicSpecification": {
          "configurable": true,
          "description": "identification of product offering that the customer wishes to have",
          "extensible": false,
          "isUnique": false,
          "maxCardinality": 1,
          "minCardinality": 0,
          "name": "productOfferingRef",
          "valueType": "object",
          "@type": "CharacteristicSpecification",
          "@valueSchemaLocation": "https://www.mycsp.com/tmfapis/productCatalog/v5/schema/productOfferingRef.json"
        }
      },
      {
        "modality": "output",
        "@type": "FlowCharacteristicSpecification",
        "characteristicSpecification": {
          "configurable": true,
          "description": "the qualification result of the eligibility check",
          "extensible": false,
          "isUnique": false,
          "maxCardinality": 1,
          "minCardinality": 1,
          "name": "qualification result",
          "valueType": "string",
          "@type": "CharacteristicSpecification"
        }
      }
    ]
  },
  "taskSpecificationRelationship": {
    "type": "Property",
    "value": [
      {
        "relationshipType": "nextTask",
        "@type": "TaskSpecificationRelationship",
        "taskSpecification": {
          "id": "tfs1",
          "href": "https://www.mycsp.com/tmfapis/processManagement/v5/taskSpecification/tfs1",
          "name": "Initialize ShoppingCart",
          "@referredType": "TaskSpecification",
          "@type": "TaskSpecificationRef"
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
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2024-12-30T13:03:57.839Z"
    }
  },
  "tmfType": {
    "type": "Property",
    "value": "TaskSpecification"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'retrieveTaskSpecificationById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TaskSpecification/context.jsonld"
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

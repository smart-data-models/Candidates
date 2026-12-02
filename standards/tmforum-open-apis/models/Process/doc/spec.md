<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Process
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A standardized way to execute and monitor business or technical processes in a telco or digital service provider environment (TM Forum TMF701 Process Management 5.0.0, OpenAPI component Process; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Process:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Process'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Process' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Process:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `processCharacteristic[array]`: A list of characteristic(s) associated to this process, capturing contextual information such as parameters, conditions, or configuration values that may influence its execution, such us priority, retryLimit, or qualityRate. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/processCharacteristic](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/processCharacteristic)
- `processSpecification[uri]`: A reference to a process specification defined on design time. In TMF this is a ProcessSpecificationRef object; here the NGSI-LD id of the referenced ProcessSpecification entity (urn:ngsi-ld:ProcessSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/processSpecification](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/processSpecification)
- `processRelationship[array]`: A list of links connecting the current process to other process instances, with relationshipType specifying the nature of each relationship (e.g., triggers/triggeredBy, delegates/delegatedBy, dependsOn/requiredBy). Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/processRelationship](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/processRelationship)
- `task[array]`: A list of taskRef or task values related to this process. In TMF this is an array of TaskRefOrValue objects; here the NGSI-LD ids of the referenced Task entities (urn:ngsi-ld:Task:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/task](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/task)
- `name[string]`: The name of the process. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/name](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/name)
- `channel[object]`: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/channel](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/channel)
- `relatedEntity[array]`: A list of related entity(ies) to this process. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/relatedEntity](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/relatedEntity)
- `relatedParty[array]`: A list of related party(ies) to this process. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/relatedParty](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/relatedParty)
- `creationDate[date-time]`: Is the date when the process was created (timestamp). Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/creationDate](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/creationDate)
- `description[string]`: Description of the process. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/description](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/description)
- `state[string]`: Possible values for the state of the Flow. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/state](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/state)
- `externalIdentifier[*]`: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/externalIdentifier](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/externalIdentifier)
- `requestedCompletionDate[date-time]`: Requested completion date for this process. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/requestedCompletionDate](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/requestedCompletionDate)
- `completionDate[date-time]`: Effective completion date for this process. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/completionDate](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/completionDate)
- `requestedStartDate[date-time]`: Requested start date for this process. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/requestedStartDate](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/requestedStartDate)
- `startDate[date-time]`: Effective start date for this process. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/startDate](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/startDate)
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
Process:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Process:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Process
      description: NGSI-LD Entity type. It must be equal to 'Process'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Process'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Process:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    processCharacteristic:
      type: array
      items:
        description: 'Describes a given characteristic of a flow through a name/value pair. This is an abstract base class, the actual value is in one of the strongly-typed subclasses : StringCharacteristic, ObjectCharacteristic, FloatCharacteristic, BooleanCharacteristic, NumberCharacteristic, IntegerCharacteristic, StringArrayCharacteristic, ObjectArrayCharacteristic, BooleanArrayCharacteristic, NumberArrayCharacteristic, IntegerArrayCharacteristic...'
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
            description: modality of use of this characteristic, it could be for example input, output, informational or contextual
          isPopulated:
            type: boolean
            description: a boolean to indicate if the characteristic is populated or not
          characteristic:
            description: 'Describes a given characteristic of an object or entity through a name/value pair. This is an abstract base class, the actual value is in one of the strongly-typed subclasses : StringCharacteristic, ObjectCharacteristic, FloatCharacteristic, BooleanCharacteristic, NumberCharacteristic, IntegerCharacteristic, StringArrayCharacteristic, ObjectArrayCharacteristic, BooleanArrayCharacteristic, NumberArrayCharacteristic, IntegerArrayCharacteristic...'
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
                  description: Unique identifier of the characteristic
                name:
                  type: string
                  description: Name of the characteristic
                valueType:
                  type: string
                  description: Data type of the value of the characteristic
                characteristicRelationship:
                  type: array
                  description: Collection of characteristic relationships
                  items:
                    description: Another Characteristic that is related to the current Characteristic;
                    allOf:
                    - {}
                    - {}
              required:
              - name
      description: A list of characteristic(s) associated to this process, capturing contextual information such as parameters, conditions, or configuration values that may influence its execution, such us priority, retryLimit, or qualityRate.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/processCharacteristic
    processSpecification:
      type: string
      format: uri
      description: A reference to a process specification defined on design time. In TMF this is a ProcessSpecificationRef object; here the NGSI-LD id of the referenced ProcessSpecification entity (urn:ngsi-ld:ProcessSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/processSpecification
    processRelationship:
      type: array
      items:
        description: Describes links from the current Process to other Process instances by specifying a relationship type (e.g., triggers/triggeredBy, delegates/delegatedBy, dependsOn/requiredBy).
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
            description: Type of relationship between processes such as triggers/triggeredBy, delegates/delegatedBy, dependsOn/requiredBy, etc.
          process:
            type: object
            description: reference to a process object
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
      description: A list of links connecting the current process to other process instances, with relationshipType specifying the nature of each relationship (e.g., triggers/triggeredBy, delegates/delegatedBy, dependsOn/requiredBy).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/processRelationship
    task:
      type: array
      items:
        type: string
        format: uri
      description: A list of taskRef or task values related to this process. In TMF this is an array of TaskRefOrValue objects; here the NGSI-LD ids of the referenced Task entities (urn:ngsi-ld:Task:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/task
    name:
      type: string
      description: The name of the process
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/name
    channel:
      type: object
      description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/channel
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
    relatedEntity:
      type: array
      items:
        description: A reference to an entity, where the type of the entity is not known in advance.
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
          entity:
            description: Entity reference schema to be use for all entityRef class.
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
              description: Base schema for addressable entities
              properties:
                href:
                  type: string
                  description: Hyperlink reference
                id:
                  type: string
                  description: unique identifier
            - type: object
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
      description: A list of related entity(ies) to this process
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/relatedEntity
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
      description: A list of related party(ies) to this process
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/relatedParty
    creationDate:
      type: string
      format: date-time
      description: Is the date when the process was created (timestamp)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/creationDate
    description:
      type: string
      description: Description of the process
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/description
    state:
      enum:
      - ready
      - planned
      - active
      - withdrawn
      - terminated
      - failed
      - completed
      - other
      type: string
      description: Possible values for the state of the Flow
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/state
    externalIdentifier:
      description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/externalIdentifier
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
    requestedCompletionDate:
      type: string
      format: date-time
      description: Requested completion date for this process
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/requestedCompletionDate
    completionDate:
      type: string
      format: date-time
      description: Effective completion date for this process
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/completionDate
    requestedStartDate:
      type: string
      format: date-time
      description: Requested start date for this process
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/requestedStartDate
    startDate:
      type: string
      format: date-time
      description: Effective start date for this process
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Process/properties/startDate
  type: object
  description: A standardized way to execute and monitor business or technical processes in a telco or digital service provider environment (TM Forum TMF701 Process Management 5.0.0, OpenAPI component Process; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Process/schema.json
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

#### Process NGSI-v2 key-values Example

Here is an example of a Process in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Process:4fd-ty56-gg55",
  "type": "Process",
  "tmfId": "4fd-ty56-gg55",
  "creationDate": "2024-04-11T14:52:21.823Z",
  "state": "completed",
  "channel": {
    "id": "1",
    "href": "https://www.mycsp.com/tmfapis/channel/1",
    "name": "TMFWebStore",
    "@type": "ChannelRef",
    "@referredType": "Channel"
  },
  "processSpecification": "urn:ngsi-ld:ProcessSpecification:OC54",
  "relatedParty": [
    {
      "role": "Customer",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "456-f69",
        "href": "https://www.mycsp.com/tmfapis/partyManagement/v5/individual/456-f69",
        "@referredType": "Individual",
        "@type": "PartyRef"
      }
    }
  ],
  "processCharacteristic": [
    {
      "modality": "input",
      "@type": "FlowCharacteristic",
      "characteristic": {
        "valueType": "object",
        "name": "Offer name",
        "@type": "ObjectCharacteristic",
        "value": {
          "name": "productOfferingRef",
          "id": "TMFMobile20",
          "href": "https://www.mycsp.com/tmfapis/productCatalog/v5/productOffering/TMFMobile20",
          "@type": "ProductOfferingRef",
          "@referredType": "ProductOffering"
        }
      }
    }
  ],
  "task": [
    "urn:ngsi-ld:Task:4fd-ty56-gg55-2",
    "urn:ngsi-ld:Task:4fd-ty56-gg55-3",
    "urn:ngsi-ld:Task:4fd-ty56-gg55-4",
    "urn:ngsi-ld:Task:4fd-ty56-gg55-5"
  ],
  "relatedEntity": [
    {
      "role": "created shopping Cart",
      "@type": "RelatedEntity",
      "entity": {
        "id": "1203",
        "href": "https://www.mycsp.com/tmfapis/shoppingCartManagement/v5/shoppingCart/1203",
        "@referredType": "ShoppingCart",
        "@type": "EntityRef"
      }
    }
  ],
  "tmfType": "Process",
  "source": "Adapted from the example payload 'retrieveProcessById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### Process NGSI-v2 normalized Example

Here is an example of a Process in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Process:4fd-ty56-gg55",
  "type": "Process",
  "tmfId": {
    "type": "Text",
    "value": "4fd-ty56-gg55"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2024-04-11T14:52:21.823Z"
  },
  "state": {
    "type": "Text",
    "value": "completed"
  },
  "channel": {
    "type": "StructuredValue",
    "value": {
      "id": "1",
      "href": "https://www.mycsp.com/tmfapis/channel/1",
      "name": "TMFWebStore",
      "@type": "ChannelRef",
      "@referredType": "Channel"
    }
  },
  "processSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:ProcessSpecification:OC54"
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "Customer",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "456-f69",
          "href": "https://www.mycsp.com/tmfapis/partyManagement/v5/individual/456-f69",
          "@referredType": "Individual",
          "@type": "PartyRef"
        }
      }
    ]
  },
  "processCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "modality": "input",
        "@type": "FlowCharacteristic",
        "characteristic": {
          "valueType": "object",
          "name": "Offer name",
          "@type": "ObjectCharacteristic",
          "value": {
            "name": "productOfferingRef",
            "id": "TMFMobile20",
            "href": "https://www.mycsp.com/tmfapis/productCatalog/v5/productOffering/TMFMobile20",
            "@type": "ProductOfferingRef",
            "@referredType": "ProductOffering"
          }
        }
      }
    ]
  },
  "task": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Task:4fd-ty56-gg55-2",
      "urn:ngsi-ld:Task:4fd-ty56-gg55-3",
      "urn:ngsi-ld:Task:4fd-ty56-gg55-4",
      "urn:ngsi-ld:Task:4fd-ty56-gg55-5"
    ]
  },
  "relatedEntity": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "created shopping Cart",
        "@type": "RelatedEntity",
        "entity": {
          "id": "1203",
          "href": "https://www.mycsp.com/tmfapis/shoppingCartManagement/v5/shoppingCart/1203",
          "@referredType": "ShoppingCart",
          "@type": "EntityRef"
        }
      }
    ]
  },
  "tmfType": {
    "type": "Text",
    "value": "Process"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'retrieveProcessById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### Process NGSI-LD key-values Example

Here is an example of a Process in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Process:4fd-ty56-gg55",
  "type": "Process",
  "tmfId": "4fd-ty56-gg55",
  "creationDate": "2024-04-11T14:52:21.823Z",
  "state": "completed",
  "channel": {
    "id": "1",
    "href": "https://www.mycsp.com/tmfapis/channel/1",
    "name": "TMFWebStore",
    "@type": "ChannelRef",
    "@referredType": "Channel"
  },
  "processSpecification": "urn:ngsi-ld:ProcessSpecification:OC54",
  "relatedParty": [
    {
      "role": "Customer",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "456-f69",
        "href": "https://www.mycsp.com/tmfapis/partyManagement/v5/individual/456-f69",
        "@referredType": "Individual",
        "@type": "PartyRef"
      }
    }
  ],
  "processCharacteristic": [
    {
      "modality": "input",
      "@type": "FlowCharacteristic",
      "characteristic": {
        "valueType": "object",
        "name": "Offer name",
        "@type": "ObjectCharacteristic",
        "value": {
          "name": "productOfferingRef",
          "id": "TMFMobile20",
          "href": "https://www.mycsp.com/tmfapis/productCatalog/v5/productOffering/TMFMobile20",
          "@type": "ProductOfferingRef",
          "@referredType": "ProductOffering"
        }
      }
    }
  ],
  "task": [
    "urn:ngsi-ld:Task:4fd-ty56-gg55-2",
    "urn:ngsi-ld:Task:4fd-ty56-gg55-3",
    "urn:ngsi-ld:Task:4fd-ty56-gg55-4",
    "urn:ngsi-ld:Task:4fd-ty56-gg55-5"
  ],
  "relatedEntity": [
    {
      "role": "created shopping Cart",
      "@type": "RelatedEntity",
      "entity": {
        "id": "1203",
        "href": "https://www.mycsp.com/tmfapis/shoppingCartManagement/v5/shoppingCart/1203",
        "@referredType": "ShoppingCart",
        "@type": "EntityRef"
      }
    }
  ],
  "tmfType": "Process",
  "source": "Adapted from the example payload 'retrieveProcessById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Process/context.jsonld"
  ]
}
```

</details>

#### Process NGSI-LD normalized Example

Here is an example of a Process in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Process:4fd-ty56-gg55",
  "type": "Process",
  "tmfId": {
    "type": "Property",
    "value": "4fd-ty56-gg55"
  },
  "creationDate": {
    "type": "Property",
    "value": "2024-04-11T14:52:21.823Z"
  },
  "state": {
    "type": "Property",
    "value": "completed"
  },
  "channel": {
    "type": "Property",
    "value": {
      "id": "1",
      "href": "https://www.mycsp.com/tmfapis/channel/1",
      "name": "TMFWebStore",
      "@type": "ChannelRef",
      "@referredType": "Channel"
    }
  },
  "processSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ProcessSpecification:OC54"
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "Customer",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "456-f69",
          "href": "https://www.mycsp.com/tmfapis/partyManagement/v5/individual/456-f69",
          "@referredType": "Individual",
          "@type": "PartyRef"
        }
      }
    ]
  },
  "processCharacteristic": {
    "type": "Property",
    "value": [
      {
        "modality": "input",
        "@type": "FlowCharacteristic",
        "characteristic": {
          "valueType": "object",
          "name": "Offer name",
          "@type": "ObjectCharacteristic",
          "value": {
            "name": "productOfferingRef",
            "id": "TMFMobile20",
            "href": "https://www.mycsp.com/tmfapis/productCatalog/v5/productOffering/TMFMobile20",
            "@type": "ProductOfferingRef",
            "@referredType": "ProductOffering"
          }
        }
      }
    ]
  },
  "task": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Task:4fd-ty56-gg55-2",
      "urn:ngsi-ld:Task:4fd-ty56-gg55-3",
      "urn:ngsi-ld:Task:4fd-ty56-gg55-4",
      "urn:ngsi-ld:Task:4fd-ty56-gg55-5"
    ]
  },
  "relatedEntity": {
    "type": "Property",
    "value": [
      {
        "role": "created shopping Cart",
        "@type": "RelatedEntity",
        "entity": {
          "id": "1203",
          "href": "https://www.mycsp.com/tmfapis/shoppingCartManagement/v5/shoppingCart/1203",
          "@referredType": "ShoppingCart",
          "@type": "EntityRef"
        }
      }
    ]
  },
  "tmfType": {
    "type": "Property",
    "value": "Process"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'retrieveProcessById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Process/context.jsonld"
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

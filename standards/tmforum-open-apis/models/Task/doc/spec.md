<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Task
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A task is an atomic or composite activity that represents a unit of work, that could be stand alone or belonging to a process, manual or automated, performed by a person, system, or external entity. (TM Forum TMF701 Process Management 5.0.0, OpenAPI component Task; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Task:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Task'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Task' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Task:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Indicated the description of the task: atomic or composite, stand alone or belonging to a process, manual or automated, and any relevant information. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/description](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/description)
- `taskCharacteristic[array]`: A list of characteristic(s) associated to this task. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/taskCharacteristic](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/taskCharacteristic)
- `startDate[date-time]`: Effective start date for this process. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/startDate](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/startDate)
- `completionDate[date-time]`: Effective completion date for this process. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/completionDate](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/completionDate)
- `isMandatory[boolean]`: Indicates whether the task must be completed before the process can continue, as defined by the process logic or engine. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/isMandatory](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/isMandatory)
- `taskRelationship[array]`: A list of tasks related to this task, relationships between tasks could be: triggers, isParallelWith, dependsOn,. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/taskRelationship](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/taskRelationship)
- `relatedProcess[array]`: A relationship to an external process other than the process that contains this task, the relationship could be: triggers, isUpdatedBy, synchronizedWith, monitors, dependsOn, associatedTo,. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/relatedProcess](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/relatedProcess)
- `parentProcess[uri]`: reference to a process object. In TMF this is a ProcessRef object; here the NGSI-LD id of the referenced Process entity (urn:ngsi-ld:Process:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/parentProcess](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/parentProcess)
- `taskSpecification[uri]`: A reference to a TaskSpecification defined on design-time. In TMF this is a TaskSpecificationRef object; here the NGSI-LD id of the referenced TaskSpecification entity (urn:ngsi-ld:TaskSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/taskSpecification](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/taskSpecification)
- `name[string]`: The name of the task. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/name](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/name)
- `channel[object]`: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/channel](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/channel)
- `taskType[string]`: The type of the task, the BPMN standard distinguish different types of tasks like sendTask, receiveTask, userTask, manualTask, scriptTask, businessRuleTask. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/taskType](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/taskType)
- `priority[integer]`: Indicates task urgency level for execution order and resource allocation; may be defined and interpreted by internal process logic or orchestration engines. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/priority](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/priority)
- `relatedEntity[array]`: A list of related entity(ies) to this task, for example entity(ies) that have been created or updated by this task (a shoppingCart, a productOrder, an individual). Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/relatedEntity](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/relatedEntity)
- `relatedParty[array]`: A list of related party(ies) to this task. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/relatedParty](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/relatedParty)
- `state[string]`: Possible values for the state of the Flow. Model: [https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/state](https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/state)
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
Task:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Task:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Task
      description: NGSI-LD Entity type. It must be equal to 'Task'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Task'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Task:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: 'Indicated the description of the task: atomic or composite, stand alone or belonging to a process, manual or automated, and any relevant information.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/description
    taskCharacteristic:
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
      description: A list of characteristic(s) associated to this task
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/taskCharacteristic
    startDate:
      type: string
      format: date-time
      description: Effective start date for this process
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/startDate
    completionDate:
      type: string
      format: date-time
      description: Effective completion date for this process
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/completionDate
    isMandatory:
      type: boolean
      description: Indicates whether the task must be completed before the process can continue, as defined by the process logic or engine.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/isMandatory
    taskRelationship:
      type: array
      items:
        description: Describes relationship between tasks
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
        - relationshipType:
            type: string
            description: The type of tasks relationship (requires, triggers, etc.)
      description: 'A list of tasks related to this task, relationships between tasks could be: triggers, isParallelWith, dependsOn, ...'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/taskRelationship
    relatedProcess:
      type: array
      items:
        description: A reference to an external process which can be triggered, stopped or updated by the current task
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
      description: 'A relationship to an external process other than the process that contains this task, the relationship could be: triggers, isUpdatedBy, synchronizedWith, monitors, dependsOn, associatedTo, ...'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/relatedProcess
    parentProcess:
      type: string
      format: uri
      description: reference to a process object. In TMF this is a ProcessRef object; here the NGSI-LD id of the referenced Process entity (urn:ngsi-ld:Process:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/parentProcess
    taskSpecification:
      type: string
      format: uri
      description: A reference to a TaskSpecification defined on design-time. In TMF this is a TaskSpecificationRef object; here the NGSI-LD id of the referenced TaskSpecification entity (urn:ngsi-ld:TaskSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/taskSpecification
    name:
      type: string
      description: The name of the task
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/name
    channel:
      type: object
      description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/channel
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
    taskType:
      type: string
      description: The type of the task, the BPMN standard distinguish different types of tasks like sendTask, receiveTask, userTask, manualTask, scriptTask, businessRuleTask.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/taskType
    priority:
      type: integer
      description: Indicates task urgency level for execution order and resource allocation; may be defined and interpreted by internal process logic or orchestration engines.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/priority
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
      description: A list of related entity(ies) to this task, for example entity(ies) that have been created or updated by this task (a shoppingCart, a productOrder, an individual)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/relatedEntity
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
      description: A list of related party(ies) to this task
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/relatedParty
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
        model: https://github.com/tmforum-apis/TMF701_ProcessFlow/blob/v5.0.0/TMF701-Process_Management-v5.0.0.oas.yaml#/components/schemas/Task/properties/state
  type: object
  description: A task is an atomic or composite activity that represents a unit of work, that could be stand alone or belonging to a process, manual or automated, performed by a person, system, or external entity. (TM Forum TMF701 Process Management 5.0.0, OpenAPI component Task; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Task/schema.json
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

#### Task NGSI-v2 key-values Example

Here is an example of a Task in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Task:4fd-ty56-gg55-3",
  "type": "Task",
  "tmfId": "4fd-ty56-gg55-3",
  "isMandatory": true,
  "state": "active",
  "taskType": "businessRuleTask",
  "name": "Initialize ShoppingCart",
  "taskSpecification": "urn:ngsi-ld:TaskSpecification:tfs1",
  "parentProcess": "urn:ngsi-ld:Process:4fd-ty56-gg55",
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
  "taskCharacteristic": [
    {
      "modality": "input",
      "@type": "FlowCharacteristic",
      "characteristic": {
        "valueType": "string",
        "name": "Eligibility result",
        "@type": "StringCharacteristic",
        "value": "Qualified"
      }
    }
  ],
  "tmfType": "Task",
  "source": "Adapted from the example payload 'retrieve_task_ById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### Task NGSI-v2 normalized Example

Here is an example of a Task in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Task:4fd-ty56-gg55-3",
  "type": "Task",
  "tmfId": {
    "type": "Text",
    "value": "4fd-ty56-gg55-3"
  },
  "isMandatory": {
    "type": "Boolean",
    "value": true
  },
  "state": {
    "type": "Text",
    "value": "active"
  },
  "taskType": {
    "type": "Text",
    "value": "businessRuleTask"
  },
  "name": {
    "type": "Text",
    "value": "Initialize ShoppingCart"
  },
  "taskSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:TaskSpecification:tfs1"
  },
  "parentProcess": {
    "type": "URL",
    "value": "urn:ngsi-ld:Process:4fd-ty56-gg55"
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
  "taskCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "modality": "input",
        "@type": "FlowCharacteristic",
        "characteristic": {
          "valueType": "string",
          "name": "Eligibility result",
          "@type": "StringCharacteristic",
          "value": "Qualified"
        }
      }
    ]
  },
  "tmfType": {
    "type": "Text",
    "value": "Task"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'retrieve_task_ById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### Task NGSI-LD key-values Example

Here is an example of a Task in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Task:4fd-ty56-gg55-3",
  "type": "Task",
  "tmfId": "4fd-ty56-gg55-3",
  "isMandatory": true,
  "state": "active",
  "taskType": "businessRuleTask",
  "name": "Initialize ShoppingCart",
  "taskSpecification": "urn:ngsi-ld:TaskSpecification:tfs1",
  "parentProcess": "urn:ngsi-ld:Process:4fd-ty56-gg55",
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
  "taskCharacteristic": [
    {
      "modality": "input",
      "@type": "FlowCharacteristic",
      "characteristic": {
        "valueType": "string",
        "name": "Eligibility result",
        "@type": "StringCharacteristic",
        "value": "Qualified"
      }
    }
  ],
  "tmfType": "Task",
  "source": "Adapted from the example payload 'retrieve_task_ById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Task/context.jsonld"
  ]
}
```

</details>

#### Task NGSI-LD normalized Example

Here is an example of a Task in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Task:4fd-ty56-gg55-3",
  "type": "Task",
  "tmfId": {
    "type": "Property",
    "value": "4fd-ty56-gg55-3"
  },
  "isMandatory": {
    "type": "Property",
    "value": true
  },
  "state": {
    "type": "Property",
    "value": "active"
  },
  "taskType": {
    "type": "Property",
    "value": "businessRuleTask"
  },
  "name": {
    "type": "Property",
    "value": "Initialize ShoppingCart"
  },
  "taskSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TaskSpecification:tfs1"
  },
  "parentProcess": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Process:4fd-ty56-gg55"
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
  "taskCharacteristic": {
    "type": "Property",
    "value": [
      {
        "modality": "input",
        "@type": "FlowCharacteristic",
        "characteristic": {
          "valueType": "string",
          "name": "Eligibility result",
          "@type": "StringCharacteristic",
          "value": "Qualified"
        }
      }
    ]
  },
  "tmfType": {
    "type": "Property",
    "value": "Task"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'retrieve_task_ById_response' of the TMF701 Process Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Task/context.jsonld"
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

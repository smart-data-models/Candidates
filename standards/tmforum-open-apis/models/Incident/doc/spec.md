<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Incident
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An Incident is a record of an event that has altered the operational state of a entity (Resource, Service or Customers Product). An incident represents an issue that needs to be diagnosed and resolved. (TM Forum TMF724 Incident 4.0.1, Swagger definition Incident; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Incident:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Incident'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Incident:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/id](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/id)
- `href[string]`: Hyperlink, a reference to the incident entity. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/href](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/href)
- `ackTime[date-time]`: The ackTime or acknowledgeTime of the incident. An acknowledged incident is being worked on, but is not yet resolved. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/ackTime](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/ackTime)
- `category[string]`: The category of the incident (category is the term used by ITU). Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/category](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/category)
- `clearTime[date-time]`: The clear time of the incident. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/clearTime](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/clearTime)
- `domain[string]`: The domain of the incident, for example RAN, PON, OTN, Cross-Domain etc. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/domain](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/domain)
- `incidentDetail[string]`: A textual succinct description of the nature, symptoms, cause, or effect of the incident. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/incidentDetail](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/incidentDetail)
- `incidentResolutionSuggestion[string]`: Incident resolution suggestion or tip to resolve the incident. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/incidentResolutionSuggestion](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/incidentResolutionSuggestion)
- `name[string]`: The name of the incident. A short-form string that provides succinct, important information about the incident. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/name](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/name)
- `occurTime[date-time]`: Indicates the time (as a date + time) at which the incident occurred at its source. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/occurTime](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/occurTime)
- `updateTime[string]`: The last update time of the incident. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/updateTime](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/updateTime)
- `ackState[string]`: Provides the Acknowledgement State of the incident (unacknowledged | acknowledged). Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/ackState](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/ackState)
- `affectedEntity[array]`: List of affected entities. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/affectedEntity](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/affectedEntity)
- `eventId[array]`: The correlation event object such as alarm, externalAlarm, performance, etc. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/eventId](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/eventId)
- `extensionInfo[array]`: This is used for extend the incident with attributes. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/extensionInfo](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/extensionInfo)
- `externalIdentifier[array]`: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/externalIdentifier](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/externalIdentifier)
- `impact[string]`: Impact which indicates the degree of impact on affected services or users. This field is optional. The options are extensive, significant, moderate, and minor. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/impact](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/impact)
- `priority[string]`: The priority of the incident, priority critical/high/medium/low. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/priority](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/priority)
- `rootCause[array]`: A root cause is a fundamental or underlying reason behind why an incident occurred that identifies one or more failures. An incident many have multiple rootCauses. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/rootCause](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/rootCause)
- `rootEventId[array]`: The root event object such as alarm, externalAlarm, performance, etc. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/rootEventId](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/rootEventId)
- `sourceObject[array]`: The objects show the incident, it may be part of Network Equipment. Fault object, which may be an NE or a port. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/sourceObject](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/sourceObject)
- `state[string]`: Incident state. The options are raised | updated | cleared. Cleared means Resolved). Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/state](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/state)
- `urgency[string]`: Urgency is the speed required for resolving the service issues. A measure of how long it will be until an incident has a significant impact on the business. This field is optional. The options are critical, high, medium, and low. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/urgency](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/urgency)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/@baseType](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/@schemaLocation](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Incident' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/@type](https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/@type)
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
Incident:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Incident:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Incident
      description: NGSI-LD Entity type. It must be equal to 'Incident'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Incident:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/id
    href:
      type: string
      description: Hyperlink, a reference to the incident entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/href
    ackTime:
      examples:
      - '2022-03-10T04:01:12Z'
      type: string
      format: date-time
      description: The ackTime or acknowledgeTime of the incident. An acknowledged incident is being worked on, but is not yet resolved
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/ackTime
    category:
      examples:
      - BTS Software Fault
      type: string
      description: The category of the incident (category is the term used by ITU)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/category
    clearTime:
      examples:
      - '2022-03-10T04:01:12Z'
      type: string
      format: date-time
      description: The clear time of the incident
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/clearTime
    domain:
      type: string
      description: The domain of the incident, for example RAN, PON, OTN, Cross-Domain etc
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/domain
    incidentDetail:
      type: string
      description: A textual succinct description of the nature, symptoms, cause, or effect of the incident.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/incidentDetail
    incidentResolutionSuggestion:
      type: string
      description: Incident resolution suggestion or tip to resolve the incident
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/incidentResolutionSuggestion
    name:
      type: string
      description: The name of the incident. A short-form string that provides succinct, important information about the incident
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/name
    occurTime:
      examples:
      - '2022-03-10T04:01:12Z'
      type: string
      format: date-time
      description: Indicates the time (as a date + time) at which the incident occurred at its source
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/occurTime
    updateTime:
      examples:
      - '2022-03-10T04:01:12Z'
      type: string
      description: The last update time of the incident
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/updateTime
    ackState:
      type: string
      enum:
      - acknowledged
      - unacknowledged
      description: Provides the Acknowledgement State of the incident (unacknowledged | acknowledged).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/ackState
    affectedEntity:
      examples:
      - e.g  a ref to a service or resource
      type: array
      items:
        type: object
        description: Entity reference schema to be use for all entityRef class.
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
      description: List of affected entities
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/affectedEntity
    eventId:
      type: array
      items:
        type: object
        description: Base schema for REST Resources
        properties:
          id:
            examples:
            - aac9969d-219d-4ff1-b256-1765dcf9b342
            type: string
            description: ID created by the implementing service
          href:
            examples:
            - http://myservice.com/resource-path
            type: string
            description: Hyperlink to access the test resource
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
      description: The correlation event object such as alarm, externalAlarm, performance, etc.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/eventId
    extensionInfo:
      type: array
      items:
        type: object
        description: Describes a given characteristic of an object or entity through a name/value pair.
        required:
        - name
        - value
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
            items:
              type: object
              description: Another Characteristic that is related to the current Characteristic.
              properties:
                id:
                  type: string
                  description: Unique identifier of the characteristic
                href:
                  type: string
                  format: uri
                  description: Hyperlink reference
                relationshipType:
                  type: string
                  description: The type of relationship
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
          value:
            description: The value of the characteristic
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
      description: This is used for extend the incident with attributes
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/extensionInfo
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
      description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/externalIdentifier
    impact:
      type: string
      enum:
      - extensive
      - significant
      - moderate
      - minor
      description: Impact which indicates the degree of impact on affected services or users. This field is optional. The options are extensive, significant, moderate, and minor
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/impact
    priority:
      type: string
      enum:
      - critical
      - high
      - medium
      - low
      description: The priority of the incident, priority critical/high/medium/low
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/priority
    rootCause:
      type: array
      items:
        type: object
        description: The name of RootCause, for example:Power Down
        required:
        - location
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          location:
            examples:
            - Ne Name=cc_lte1, Cabinet No.=0, Subrack No.=0, Slot No.=0
            type: string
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
      description: A root cause is a fundamental or underlying reason behind why an incident occurred that identifies one or more failures. An incident many have multiple rootCauses
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/rootCause
    rootEventId:
      type: array
      items:
        type: object
        description: Base schema for REST Resources
        properties:
          id:
            examples:
            - aac9969d-219d-4ff1-b256-1765dcf9b342
            type: string
            description: ID created by the implementing service
          href:
            examples:
            - http://myservice.com/resource-path
            type: string
            description: Hyperlink to access the test resource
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
      description: The root event object such as alarm, externalAlarm, performance, etc.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/rootEventId
    sourceObject:
      examples:
      - e.g. weak optical signals, the fault object is a PON port, the root cause is an optical splitter, and the affected object is an ONU
      type: array
      items:
        type: object
        description: Base schema for REST Resources
        properties:
          id:
            examples:
            - aac9969d-219d-4ff1-b256-1765dcf9b342
            type: string
            description: ID created by the implementing service
          href:
            examples:
            - http://myservice.com/resource-path
            type: string
            description: Hyperlink to access the test resource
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
      description: The objects show the incident, it may be part of Network Equipment. Fault object, which may be an NE or a port.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/sourceObject
    state:
      type: string
      enum:
      - raised
      - updated
      - cleared
      description: Incident state. The options are raised | updated | cleared. Cleared means Resolved)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/state
    urgency:
      type: string
      enum:
      - critical
      - high
      - medium
      - low
      description: Urgency is the speed required for resolving the service issues. A measure of how long it will be until an incident has a significant impact on the business. This field is optional. The options are critical, high, medium, and low
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/urgency
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Incident'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF724_IncidentManagement/blob/v4.0.0/TMF724_Incident_Management_API_v4.0.0_swagger.json#/definitions/Incident/properties/@type
  type: object
  description: An Incident is a record of an event that has altered the operational state of a entity (Resource, Service or Customers Product). An incident represents an issue that needs to be diagnosed and resolved. (TM Forum TMF724 Incident 4.0.1, Swagger definition Incident; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Incident/schema.json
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

#### Incident NGSI-v2 key-values Example

Here is an example of a Incident in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Incident:124617f0-0000-4000-8000-ad4a4ecb40ac",
  "type": "Incident",
  "tmfId": "124617f0-0000-4000-8000-ad4a4ecb40ac",
  "tmfType": "Incident",
  "ackTime": "2022-03-10T04:01:12Z",
  "category": "BTS Software Fault",
  "clearTime": "2022-03-10T04:01:12Z",
  "domain": "example domain",
  "incidentDetail": "example incidentDetail",
  "incidentResolutionSuggestion": "example incidentResolutionSuggestion",
  "name": "Example Incident",
  "occurTime": "2022-03-10T04:01:12Z",
  "updateTime": "2022-03-10T04:01:12Z",
  "ackState": "acknowledged",
  "impact": "extensive",
  "priority": "critical",
  "state": "raised",
  "urgency": "critical",
  "source": "Synthetic example generated from the TMF724 Incident 4.0.1 Swagger schema (the specification has no example payload for Incident); values are placeholders, not real data."
}
```

</details>

#### Incident NGSI-v2 normalized Example

Here is an example of a Incident in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Incident:124617f0-0000-4000-8000-ad4a4ecb40ac",
  "type": "Incident",
  "tmfId": {
    "type": "Text",
    "value": "124617f0-0000-4000-8000-ad4a4ecb40ac"
  },
  "tmfType": {
    "type": "Text",
    "value": "Incident"
  },
  "ackTime": {
    "type": "DateTime",
    "value": "2022-03-10T04:01:12Z"
  },
  "category": {
    "type": "Text",
    "value": "BTS Software Fault"
  },
  "clearTime": {
    "type": "DateTime",
    "value": "2022-03-10T04:01:12Z"
  },
  "domain": {
    "type": "Text",
    "value": "example domain"
  },
  "incidentDetail": {
    "type": "Text",
    "value": "example incidentDetail"
  },
  "incidentResolutionSuggestion": {
    "type": "Text",
    "value": "example incidentResolutionSuggestion"
  },
  "name": {
    "type": "Text",
    "value": "Example Incident"
  },
  "occurTime": {
    "type": "DateTime",
    "value": "2022-03-10T04:01:12Z"
  },
  "updateTime": {
    "type": "Text",
    "value": "2022-03-10T04:01:12Z"
  },
  "ackState": {
    "type": "Text",
    "value": "acknowledged"
  },
  "impact": {
    "type": "Text",
    "value": "extensive"
  },
  "priority": {
    "type": "Text",
    "value": "critical"
  },
  "state": {
    "type": "Text",
    "value": "raised"
  },
  "urgency": {
    "type": "Text",
    "value": "critical"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF724 Incident 4.0.1 Swagger schema (the specification has no example payload for Incident); values are placeholders, not real data."
  }
}
```

</details>

#### Incident NGSI-LD key-values Example

Here is an example of a Incident in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Incident:124617f0-0000-4000-8000-ad4a4ecb40ac",
  "type": "Incident",
  "tmfId": "124617f0-0000-4000-8000-ad4a4ecb40ac",
  "tmfType": "Incident",
  "ackTime": "2022-03-10T04:01:12Z",
  "category": "BTS Software Fault",
  "clearTime": "2022-03-10T04:01:12Z",
  "domain": "example domain",
  "incidentDetail": "example incidentDetail",
  "incidentResolutionSuggestion": "example incidentResolutionSuggestion",
  "name": "Example Incident",
  "occurTime": "2022-03-10T04:01:12Z",
  "updateTime": "2022-03-10T04:01:12Z",
  "ackState": "acknowledged",
  "impact": "extensive",
  "priority": "critical",
  "state": "raised",
  "urgency": "critical",
  "source": "Synthetic example generated from the TMF724 Incident 4.0.1 Swagger schema (the specification has no example payload for Incident); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Incident/context.jsonld"
  ]
}
```

</details>

#### Incident NGSI-LD normalized Example

Here is an example of a Incident in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Incident:124617f0-0000-4000-8000-ad4a4ecb40ac",
  "type": "Incident",
  "tmfId": {
    "type": "Property",
    "value": "124617f0-0000-4000-8000-ad4a4ecb40ac"
  },
  "tmfType": {
    "type": "Property",
    "value": "Incident"
  },
  "ackTime": {
    "type": "Property",
    "value": "2022-03-10T04:01:12Z"
  },
  "category": {
    "type": "Property",
    "value": "BTS Software Fault"
  },
  "clearTime": {
    "type": "Property",
    "value": "2022-03-10T04:01:12Z"
  },
  "domain": {
    "type": "Property",
    "value": "example domain"
  },
  "incidentDetail": {
    "type": "Property",
    "value": "example incidentDetail"
  },
  "incidentResolutionSuggestion": {
    "type": "Property",
    "value": "example incidentResolutionSuggestion"
  },
  "name": {
    "type": "Property",
    "value": "Example Incident"
  },
  "occurTime": {
    "type": "Property",
    "value": "2022-03-10T04:01:12Z"
  },
  "updateTime": {
    "type": "Property",
    "value": "2022-03-10T04:01:12Z"
  },
  "ackState": {
    "type": "Property",
    "value": "acknowledged"
  },
  "impact": {
    "type": "Property",
    "value": "extensive"
  },
  "priority": {
    "type": "Property",
    "value": "critical"
  },
  "state": {
    "type": "Property",
    "value": "raised"
  },
  "urgency": {
    "type": "Property",
    "value": "critical"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF724 Incident 4.0.1 Swagger schema (the specification has no example payload for Incident); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Incident/context.jsonld"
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

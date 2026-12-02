<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ChangeRequest
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Change Request is a type of request which can be used for the management and control of Change Management process -within a service provider organisation or -between a customer and a service provider or -between a service provider and a partner and vice versa. (TM Forum TMF655 API ChangeManagement 4.0.0, Swagger definition ChangeRequest; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ChangeRequest:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ChangeRequest'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ChangeRequest:&lt;tmfId&gt;. Identifier of a Change Request. It is created on repository side (a Change Management system). Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/id](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/id)
- `href[uri]`: Hyperlink to access a change request. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/href](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/href)
- `actualEndTime[date-time]`: Date and time when the change implementation actually finished. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/actualEndTime](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/actualEndTime)
- `actualStartTime[date-time]`: Date and time when the change implementation actually started. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/actualStartTime](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/actualStartTime)
- `channel[string]`: A channel represents the way the Change Request was created. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/channel](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/channel)
- `completionDate[date-time]`: Date and time when the change request is confirmed to be completed. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/completionDate](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/completionDate)
- `description[string]`: Description of the change request. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/description](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/description)
- `impact[string]`: Indicates the impact of this change. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/impact](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/impact)
- `lastUpdateDate[date-time]`: Date and time when the change request was updated. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/lastUpdateDate](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/lastUpdateDate)
- `plannedEndTime[date-time]`: Date and time when the change implementation is planned to be finished. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/plannedEndTime](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/plannedEndTime)
- `plannedStartTime[date-time]`: Date and time when the change implementation is planned to be started. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/plannedStartTime](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/plannedStartTime)
- `priority[string]`: Used by consumers to prioritize a change request in Change Management system. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/priority](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/priority)
- `requestDate[date-time]`: Date and time when the change request is raised. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/requestDate](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/requestDate)
- `requestType[string]`: Indicates the type of the change request. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/requestType](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/requestType)
- `risk[string]`: The risk to implement this change request. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/risk](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/risk)
- `riskMitigationPlan[string]`: The risk mitigation plan. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/riskMitigationPlan](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/riskMitigationPlan)
- `riskValue[string]`: The additional cost if the risk will happen. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/riskValue](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/riskValue)
- `scheduledDate[date-time]`: Date and time that the schedule is made. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/scheduledDate](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/scheduledDate)
- `statusChangeDate[date-time]`: Date and time when the change request status was changed. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/statusChangeDate](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/statusChangeDate)
- `statusChangeReason[string]`: Reason of the status change. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/statusChangeReason](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/statusChangeReason)
- `attachment[array]`: The attachments of the communication message (when it is email type). Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/attachment](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/attachment)
- `budget[object]`: A base / value business entity used to represent money. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/budget](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/budget)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
- `changeRelationship[array]`: . Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/changeRelationship.](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/changeRelationship.)
- `changeRequestCharacteristic[array]`: Describes a given characteristic of an object or entity through a name/value pair. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/changeRequestCharacteristic](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/changeRequestCharacteristic)
- `externalReference[array]`: External reference of the individual or reference in other system. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/externalReference](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/externalReference)
- `impactEntity[array]`: A reference to an imapcted entity. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/impactEntity](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/impactEntity)
- `tmfLocation[object]`: Renamed from TMF 'location' (NGSI-LD reserved term). A list of places (Place [*]). Used to define a place useful for the service (for example a geographical place whre the service is installed). Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/location](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/location)
  - `id[string]`: Unique identifier of the place
  - `href[string]`: Unique reference of the place
  - `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
  - `role[string]`
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `note[array]`: Extra information about a given entity. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/note](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/note)
- `problemTicket[array]`: In TMF this is an array of ServiceProblemRef objects; here the NGSI-LD ids of the referenced ServiceProblem entities (urn:ngsi-ld:ServiceProblem:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/problemTicket](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/problemTicket)
- `relatedParty[array]`: The parties involved in the change request. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/relatedParty](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/relatedParty)
- `resolution[object]`: The way one or more change request has been implementation through a direct remedy or task. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/resolution](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/resolution)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `code[string]`: The resolutions code, it can be configured as a multiple level hierarchy
  - `description[string]`: The description of the resolution
  - `name[string]`: The name of the resolution
  - `task[array]`
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
- `sla[array]`: ServiceLevelAgreement reference: A service level agreement (SLA) is a type of agreement that represents a formal negotiated agreement between two parties designed to create a common understanding about products, services, priorities, responsibilities, and so forth. The SLA is a set of appropriate procedures and targets formally or informally agreed between parties in order to achieve and maintain specified Quality of Service. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/sla](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/sla)
- `specification[uri]`: reference to an EntitySpecification object. In TMF this is a EntitySpecificationRef object; here the NGSI-LD id of the referenced EntitySpecification entity (urn:ngsi-ld:EntitySpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/specification](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/specification)
- `status[string]`: Possible values for the state of the change request. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/status](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/status)
- `targetEntity[array]`: A reference to an entity, where the type of the entity is not known in advance. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/targetEntity](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/targetEntity)
- `troubleTicket[array]`: TroubleTicket reference, for when a Trouble Ticket is used by other entities. In TMF this is an array of TroubleTicketRef objects; here the NGSI-LD ids of the referenced TroubleTicket entities (urn:ngsi-ld:TroubleTicket:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/troubleTicket](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/troubleTicket)
- `workLog[array]`: A record of the work performed on the change request during the investigation and resolution process. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/workLog](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/workLog)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/@baseType](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/@schemaLocation](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ChangeRequest' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/@type](https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `targetEntity`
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
ChangeRequest:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ChangeRequest:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ChangeRequest
      description: NGSI-LD Entity type. It must be equal to 'ChangeRequest'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ChangeRequest:<tmfId>. Identifier of a Change Request. It is created on repository side (a Change Management system)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink to access a change request
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/href
    actualEndTime:
      type: string
      format: date-time
      description: Date and time when the change implementation actually finished
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/actualEndTime
    actualStartTime:
      type: string
      format: date-time
      description: Date and time when the change implementation actually started
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/actualStartTime
    channel:
      type: string
      description: A channel represents the way the Change Request was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/channel
    completionDate:
      type: string
      format: date-time
      description: Date and time when the change request is confirmed to be completed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/completionDate
    description:
      type: string
      description: Description of the change request
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/description
    impact:
      type: string
      description: Indicates the impact of this change
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/impact
    lastUpdateDate:
      type: string
      format: date-time
      description: Date and time when the change request was updated
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/lastUpdateDate
    plannedEndTime:
      type: string
      format: date-time
      description: Date and time when the change implementation is planned to be finished
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/plannedEndTime
    plannedStartTime:
      type: string
      format: date-time
      description: Date and time when the change implementation is planned to be started
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/plannedStartTime
    priority:
      type: string
      description: Used by consumers to prioritize a change request in Change Management system
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/priority
    requestDate:
      type: string
      format: date-time
      description: Date and time when the change request is raised
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/requestDate
    requestType:
      type: string
      description: Indicates the type of the change request
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/requestType
    risk:
      type: string
      description: The risk to implement this change request
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/risk
    riskMitigationPlan:
      type: string
      description: The risk mitigation plan
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/riskMitigationPlan
    riskValue:
      type: string
      description: The additional cost if the risk will happen
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/riskValue
    scheduledDate:
      type: string
      format: date-time
      description: Date and time that the schedule is made
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/scheduledDate
    statusChangeDate:
      type: string
      format: date-time
      description: Date and time when the change request status was changed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/statusChangeDate
    statusChangeReason:
      type: string
      description: Reason of the status change
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/statusChangeReason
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
            type: string
            description: Attachment mime type such as extension file for video, picture and document
          name:
            type: string
            description: The name of the attachment
          url:
            examples:
            - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
            type: string
            format: uri
            description: Uniform Resource Locator, is a web page address (a subset of URI)
          size:
            type: object
            description: The size of the attachment.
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
      description: The attachments of the communication message (when it is email type)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/attachment
    budget:
      type: object
      description: A base / value business entity used to represent money
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/budget
      properties:
        unit:
          type: string
          description: Currency (ISO4217 norm uses 3 letters to define the currency)
        value:
          type: number
          format: float
          description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
    changeRelationship:
      type: array
      items:
        type: object
        required:
        - relationshipType
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          relationshipType:
            type: string
          changeRequest:
            type: object
            description: A Service to be created defined by value or existing defined by reference. The polymorphic attributes @type, @schemaLocation & @referredType are related to the Service entity and not the RelatedServiceRefOrValue class itself
            required:
            - targetEntity
            properties:
              id:
                type: string
                description: Identifier of a Change Request. It is created on repository side (a Change Management system)
              href:
                type: string
                format: uri
                description: Hyperlink to access a change request
              actualEndTime:
                type: string
                format: date-time
                description: Date and time when the change implementation actually finished
              actualStartTime:
                type: string
                format: date-time
                description: Date and time when the change implementation actually started
              channel:
                type: string
                description: A channel represents the way the Change Request was created
              completionDate:
                type: string
                format: date-time
                description: Date and time when the change request is confirmed to be completed
              description:
                type: string
                description: Description of the change request
              impact:
                type: string
                description: Indicates the impact of this change
              lastUpdateDate:
                type: string
                format: date-time
                description: Date and time when the change request was updated
              plannedEndTime:
                type: string
                format: date-time
                description: Date and time when the change implementation is planned to be finished
              plannedStartTime:
                type: string
                format: date-time
                description: Date and time when the change implementation is planned to be started
              priority:
                type: string
                description: Used by consumers to prioritize a change request in Change Management system
              requestDate:
                type: string
                format: date-time
                description: Date and time when the change request is raised
              requestType:
                type: string
                description: Indicates the type of the change request
              risk:
                type: string
                description: The risk to implement this change request
              riskMitigationPlan:
                type: string
                description: The risk mitigation plan
              riskValue:
                type: string
                description: The additional cost if the risk will happen
              scheduledDate:
                type: string
                format: date-time
                description: Date and time that the schedule is made
              statusChangeDate:
                type: string
                format: date-time
                description: Date and time when the change request status was changed
              statusChangeReason:
                type: string
                description: Reason of the status change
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
                      type: string
                      description: Attachment mime type such as extension file for video, picture and document
                    name:
                      type: string
                      description: The name of the attachment
                    url:
                      examples:
                      - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
                      type: string
                      format: uri
                      description: Uniform Resource Locator, is a web page address (a subset of URI)
                    size:
                      $ref: '#/$defs/Quantity'
                      description: The size of the attachment.
                    validFor:
                      $ref: '#/$defs/TimePeriod'
                      description: The period of time for which the attachment is valid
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
                description: The attachments of the communication message (when it is email type)
              budget:
                type: object
                description: A base / value business entity used to represent money
                properties:
                  unit:
                    type: string
                    description: Currency (ISO4217 norm uses 3 letters to define the currency)
                  value:
                    type: number
                    format: float
                    description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
              changeRelationship:
                type: array
                items:
                  $ref: '#/$defs/ChangeRequestRelationship'
              changeRequestCharacteristic:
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
                      items: {}
                    value:
                      $ref: '#/$defs/Any'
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
              externalReference:
                type: array
                items:
                  type: object
                  description: External reference of the individual or reference in other system
                  properties:
                    id:
                      type: string
                      description: unique identifier
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    externalReferenceType:
                      type: string
                      description: Type of the external reference
                    name:
                      type: string
                      description: External reference name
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
              impactEntity:
                type: array
                items:
                  type: object
                  description: A reference to an imapcted entity
                  required:
                  - '@referredType'
                  - id
                  - role
                  properties:
                    id:
                      type: string
                      description: unique identifier
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    action:
                      type: string
                      description: The action on an entity.
                    name:
                      type: string
                      description: Name of the related entity.
                    role:
                      type: string
                      description: The role of an entity.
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
              location:
                type: object
                description: A list of places (Place [*]). Used to define a place useful for the service (for example a geographical place whre the service is installed)
                required:
                - role
                properties:
                  id:
                    type: string
                    description: Unique identifier of the place
                  href:
                    type: string
                    description: Unique reference of the place
                  name:
                    type: string
                    description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
                  role:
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
                  '@referredType':
                    type: string
                    description: The actual type of the target instance when needed for disambiguation.
              note:
                type: array
                items:
                  type: object
                  description: Extra information about a given entity
                  properties:
                    id:
                      examples:
                      - - afa9-3d90aaa8da0f
                      type: string
                      description: Identifier of the note within its containing entity
                    author:
                      examples:
                      - - Mr. N. Bene
                      type: string
                      description: Author of the note
                    date:
                      examples:
                      - - '2020-11-20T08:00:00Z'
                      type: string
                      format: date-time
                      description: Date of the note
                    text:
                      examples:
                      - - This is important
                      type: string
                      description: Text of the note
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
              problemTicket:
                type: array
                items:
                  type: object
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
                description: The parties involved in the change request
              resolution:
                type: object
                description: The way one or more change request has been implementation through a direct remedy or task
                properties:
                  id:
                    type: string
                    description: unique identifier
                  href:
                    type: string
                    format: uri
                    description: Hyperlink reference
                  code:
                    type: string
                    description: The resolutions code, it can be configured as a multiple level hierarchy
                  description:
                    type: string
                    description: The description of the resolution
                  name:
                    type: string
                    description: The name of the resolution
                  task:
                    type: array
                    items:
                      $ref: '#/$defs/Task'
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
              sla:
                type: array
                items:
                  type: object
                  description: 'ServiceLevelAgreement reference: A service level agreement (SLA) is a type of agreement that represents a formal negotiated agreement between two parties designed to create a common understanding about products, services, priorities, responsibilities, and so forth. The SLA is a set of appropriate procedures and targets formally or informally agreed between parties in order to achieve and maintain specified Quality of Service.'
                  properties:
                    id:
                      type: string
                      description: Unique identifier of service level agreement
                    href:
                      type: string
                      description: Reference of the service level agreement
                    name:
                      type: string
                      description: Name of the service level agreement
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
              specification:
                type: object
                description: reference to an EntitySpecification object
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
                    description: EntitySpecification version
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
              status:
                type: string
                description: Possible values for the state of the change request
                enum:
                - acknowledged
                - requestForAuthorization
                - waitForApproval
                - approved
                - scheduled
                - postImplementationReview
                - fallbackExecution
                - cancelled
                - rejected
                - inProgress
                - failed
                - completed
              targetEntity:
                type: array
                items:
                  type: object
                  description: A reference to an entity, where the type of the entity is not known in advance.
                  required:
                  - '@referredType'
                  - id
                  - role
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
                      description: The role of an entity.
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
                minItems: 1
              troubleTicket:
                type: array
                items:
                  type: object
                  description: TroubleTicket reference, for when a Trouble Ticket is used by other entities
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
              workLog:
                type: array
                items:
                  type: object
                  description: A record of the work performed on the change request during the investigation and resolution process.
                  properties:
                    id:
                      type: string
                      description: unique identifier
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    createDateTime:
                      type: string
                      format: date-time
                      description: Date and time of worklog generated.
                    description:
                      type: string
                      description: The description of the worklog.
                    lastUpdateDateTime:
                      type: string
                      description: Date and time when the worklog updated.
                    record:
                      type: array
                      items: {}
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
          changeRequestRelationshipCharacteristic:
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
                    description: Another Characteristic that is related to the current Characteristic;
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
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/changeRelationship.
    changeRequestCharacteristic:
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
              description: Another Characteristic that is related to the current Characteristic;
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
      description: Describes a given characteristic of an object or entity through a name/value pair.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/changeRequestCharacteristic
    externalReference:
      type: array
      items:
        type: object
        description: External reference of the individual or reference in other system
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          externalReferenceType:
            type: string
            description: Type of the external reference
          name:
            type: string
            description: External reference name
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
      description: External reference of the individual or reference in other system
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/externalReference
    impactEntity:
      type: array
      items:
        type: object
        description: A reference to an imapcted entity
        required:
        - '@referredType'
        - id
        - role
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          action:
            type: string
            description: The action on an entity.
          name:
            type: string
            description: Name of the related entity.
          role:
            type: string
            description: The role of an entity.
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
      description: A reference to an imapcted entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/impactEntity
    tmfLocation:
      type: object
      description: Renamed from TMF 'location' (NGSI-LD reserved term). A list of places (Place [*]). Used to define a place useful for the service (for example a geographical place whre the service is installed)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/location
      required:
      - role
      properties:
        id:
          type: string
          description: Unique identifier of the place
        href:
          type: string
          description: Unique reference of the place
        name:
          type: string
          description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
        role:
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
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
    note:
      type: array
      items:
        type: object
        description: Extra information about a given entity
        properties:
          id:
            examples:
            - - afa9-3d90aaa8da0f
            type: string
            description: Identifier of the note within its containing entity
          author:
            examples:
            - - Mr. N. Bene
            type: string
            description: Author of the note
          date:
            examples:
            - - '2020-11-20T08:00:00Z'
            type: string
            format: date-time
            description: Date of the note
          text:
            examples:
            - - This is important
            type: string
            description: Text of the note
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
      description: Extra information about a given entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/note
    problemTicket:
      type: array
      items:
        type: string
        format: uri
      description: In TMF this is an array of ServiceProblemRef objects; here the NGSI-LD ids of the referenced ServiceProblem entities (urn:ngsi-ld:ServiceProblem:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/problemTicket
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
      description: The parties involved in the change request
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/relatedParty
    resolution:
      type: object
      description: The way one or more change request has been implementation through a direct remedy or task
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/resolution
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          format: uri
          description: Hyperlink reference
        code:
          type: string
          description: The resolutions code, it can be configured as a multiple level hierarchy
        description:
          type: string
          description: The description of the resolution
        name:
          type: string
          description: The name of the resolution
        task:
          type: array
          items:
            type: object
            description: A step or task along in the process of implementation a Change Request.
            properties:
              id:
                type: string
                description: unique identifier
              href:
                type: string
                format: uri
                description: Hyperlink reference
              description:
                type: string
                description: The description of the task.
              name:
                type: string
                description: The name of the task.
              state:
                type: string
                description: The state of the task.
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
    sla:
      type: array
      items:
        type: object
        description: 'ServiceLevelAgreement reference: A service level agreement (SLA) is a type of agreement that represents a formal negotiated agreement between two parties designed to create a common understanding about products, services, priorities, responsibilities, and so forth. The SLA is a set of appropriate procedures and targets formally or informally agreed between parties in order to achieve and maintain specified Quality of Service.'
        properties:
          id:
            type: string
            description: Unique identifier of service level agreement
          href:
            type: string
            description: Reference of the service level agreement
          name:
            type: string
            description: Name of the service level agreement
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
      description: 'ServiceLevelAgreement reference: A service level agreement (SLA) is a type of agreement that represents a formal negotiated agreement between two parties designed to create a common understanding about products, services, priorities, responsibilities, and so forth. The SLA is a set of appropriate procedures and targets formally or informally agreed between parties in order to achieve and maintain specified Quality of Service.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/sla
    specification:
      type: string
      format: uri
      description: reference to an EntitySpecification object. In TMF this is a EntitySpecificationRef object; here the NGSI-LD id of the referenced EntitySpecification entity (urn:ngsi-ld:EntitySpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/specification
    status:
      type: string
      enum:
      - acknowledged
      - requestForAuthorization
      - waitForApproval
      - approved
      - scheduled
      - postImplementationReview
      - fallbackExecution
      - cancelled
      - rejected
      - inProgress
      - failed
      - completed
      description: Possible values for the state of the change request
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/status
    targetEntity:
      type: array
      items:
        type: object
        description: A reference to an entity, where the type of the entity is not known in advance.
        required:
        - '@referredType'
        - id
        - role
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
            description: The role of an entity.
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
      minItems: 1
      description: A reference to an entity, where the type of the entity is not known in advance.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/targetEntity
    troubleTicket:
      type: array
      items:
        type: string
        format: uri
      description: TroubleTicket reference, for when a Trouble Ticket is used by other entities. In TMF this is an array of TroubleTicketRef objects; here the NGSI-LD ids of the referenced TroubleTicket entities (urn:ngsi-ld:TroubleTicket:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/troubleTicket
    workLog:
      type: array
      items:
        type: object
        description: A record of the work performed on the change request during the investigation and resolution process.
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          createDateTime:
            type: string
            format: date-time
            description: Date and time of worklog generated.
          description:
            type: string
            description: The description of the worklog.
          lastUpdateDateTime:
            type: string
            description: Date and time when the worklog updated.
          record:
            type: array
            items:
              type: object
              description: A record in a worklog.
              properties:
                id:
                  type: string
                  description: unique identifier
                href:
                  type: string
                  format: uri
                  description: Hyperlink reference
                dateTime:
                  type: string
                  format: date-time
                  description: The date time that a record is generated.
                description:
                  type: string
                  description: The detail description in a record.
                supportPerson:
                  type: string
                  description: The person who logged that record.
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
      description: A record of the work performed on the change request during the investigation and resolution process.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/workLog
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ChangeRequest'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF655_ChangeManagement/blob/v4.0.0/TMF655_Change_Management_API_v4.0.0_swagger.json#/definitions/ChangeRequest/properties/@type
  type: object
  description: Change Request is a type of request which can be used for the management and control of Change Management process -within a service provider organisation or -between a customer and a service provider or -between a service provider and a partner and vice versa. (TM Forum TMF655 API ChangeManagement 4.0.0, Swagger definition ChangeRequest; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - targetEntity
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ChangeRequest/schema.json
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

#### ChangeRequest NGSI-v2 key-values Example

Here is an example of a ChangeRequest in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ChangeRequest:af0af83b-0000-4000-8000-2f4904767c49",
  "type": "ChangeRequest",
  "tmfId": "af0af83b-0000-4000-8000-2f4904767c49",
  "tmfType": "ChangeRequest",
  "actualEndTime": "2026-01-15T10:00:00Z",
  "actualStartTime": "2026-01-15T10:00:00Z",
  "channel": "example channel",
  "completionDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative ChangeRequest (synthetic example generated from the TMF655 schema).",
  "impact": "example impact",
  "lastUpdateDate": "2026-01-15T10:00:00Z",
  "plannedEndTime": "2026-01-15T10:00:00Z",
  "plannedStartTime": "2026-01-15T10:00:00Z",
  "priority": "example priority",
  "requestDate": "2026-01-15T10:00:00Z",
  "requestType": "example requestType",
  "risk": "example risk",
  "riskMitigationPlan": "example riskMitigationPlan",
  "riskValue": "example riskValue",
  "scheduledDate": "2026-01-15T10:00:00Z",
  "statusChangeDate": "2026-01-15T10:00:00Z",
  "statusChangeReason": "example statusChangeReason",
  "problemTicket": [
    "urn:ngsi-ld:ServiceProblem:problemxxxx0000"
  ],
  "specification": "urn:ngsi-ld:EntitySpecification:594a3f20-0000-4000-8000-f4c459a87659",
  "status": "acknowledged",
  "targetEntity": [
    {
      "id": "1",
      "name": "example name",
      "role": "example role",
      "@referredType": "Organization",
      "@type": "RelatedEntity"
    }
  ],
  "troubleTicket": [
    "urn:ngsi-ld:TroubleTicket:3180"
  ],
  "source": "Synthetic example generated from the TMF655 API ChangeManagement 4.0.0 Swagger schema (the specification has no example payload for ChangeRequest); values are placeholders, not real data."
}
```

</details>

#### ChangeRequest NGSI-v2 normalized Example

Here is an example of a ChangeRequest in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ChangeRequest:af0af83b-0000-4000-8000-2f4904767c49",
  "type": "ChangeRequest",
  "tmfId": {
    "type": "Text",
    "value": "af0af83b-0000-4000-8000-2f4904767c49"
  },
  "tmfType": {
    "type": "Text",
    "value": "ChangeRequest"
  },
  "actualEndTime": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "actualStartTime": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "channel": {
    "type": "Text",
    "value": "example channel"
  },
  "completionDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative ChangeRequest (synthetic example generated from the TMF655 schema)."
  },
  "impact": {
    "type": "Text",
    "value": "example impact"
  },
  "lastUpdateDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "plannedEndTime": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "plannedStartTime": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "priority": {
    "type": "Text",
    "value": "example priority"
  },
  "requestDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "requestType": {
    "type": "Text",
    "value": "example requestType"
  },
  "risk": {
    "type": "Text",
    "value": "example risk"
  },
  "riskMitigationPlan": {
    "type": "Text",
    "value": "example riskMitigationPlan"
  },
  "riskValue": {
    "type": "Text",
    "value": "example riskValue"
  },
  "scheduledDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "statusChangeDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "statusChangeReason": {
    "type": "Text",
    "value": "example statusChangeReason"
  },
  "problemTicket": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ServiceProblem:problemxxxx0000"
    ]
  },
  "specification": {
    "type": "URL",
    "value": "urn:ngsi-ld:EntitySpecification:594a3f20-0000-4000-8000-f4c459a87659"
  },
  "status": {
    "type": "Text",
    "value": "acknowledged"
  },
  "targetEntity": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1",
        "name": "example name",
        "role": "example role",
        "@referredType": "Organization",
        "@type": "RelatedEntity"
      }
    ]
  },
  "troubleTicket": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:TroubleTicket:3180"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF655 API ChangeManagement 4.0.0 Swagger schema (the specification has no example payload for ChangeRequest); values are placeholders, not real data."
  }
}
```

</details>

#### ChangeRequest NGSI-LD key-values Example

Here is an example of a ChangeRequest in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ChangeRequest:af0af83b-0000-4000-8000-2f4904767c49",
  "type": "ChangeRequest",
  "tmfId": "af0af83b-0000-4000-8000-2f4904767c49",
  "tmfType": "ChangeRequest",
  "actualEndTime": "2026-01-15T10:00:00Z",
  "actualStartTime": "2026-01-15T10:00:00Z",
  "channel": "example channel",
  "completionDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative ChangeRequest (synthetic example generated from the TMF655 schema).",
  "impact": "example impact",
  "lastUpdateDate": "2026-01-15T10:00:00Z",
  "plannedEndTime": "2026-01-15T10:00:00Z",
  "plannedStartTime": "2026-01-15T10:00:00Z",
  "priority": "example priority",
  "requestDate": "2026-01-15T10:00:00Z",
  "requestType": "example requestType",
  "risk": "example risk",
  "riskMitigationPlan": "example riskMitigationPlan",
  "riskValue": "example riskValue",
  "scheduledDate": "2026-01-15T10:00:00Z",
  "statusChangeDate": "2026-01-15T10:00:00Z",
  "statusChangeReason": "example statusChangeReason",
  "problemTicket": [
    "urn:ngsi-ld:ServiceProblem:problemxxxx0000"
  ],
  "specification": "urn:ngsi-ld:EntitySpecification:594a3f20-0000-4000-8000-f4c459a87659",
  "status": "acknowledged",
  "targetEntity": [
    {
      "id": "1",
      "name": "example name",
      "role": "example role",
      "@referredType": "Organization",
      "@type": "RelatedEntity"
    }
  ],
  "troubleTicket": [
    "urn:ngsi-ld:TroubleTicket:3180"
  ],
  "source": "Synthetic example generated from the TMF655 API ChangeManagement 4.0.0 Swagger schema (the specification has no example payload for ChangeRequest); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ChangeRequest/context.jsonld"
  ]
}
```

</details>

#### ChangeRequest NGSI-LD normalized Example

Here is an example of a ChangeRequest in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ChangeRequest:af0af83b-0000-4000-8000-2f4904767c49",
  "type": "ChangeRequest",
  "tmfId": {
    "type": "Property",
    "value": "af0af83b-0000-4000-8000-2f4904767c49"
  },
  "tmfType": {
    "type": "Property",
    "value": "ChangeRequest"
  },
  "actualEndTime": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "actualStartTime": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "channel": {
    "type": "Property",
    "value": "example channel"
  },
  "completionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative ChangeRequest (synthetic example generated from the TMF655 schema)."
  },
  "impact": {
    "type": "Property",
    "value": "example impact"
  },
  "lastUpdateDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "plannedEndTime": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "plannedStartTime": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "priority": {
    "type": "Property",
    "value": "example priority"
  },
  "requestDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "requestType": {
    "type": "Property",
    "value": "example requestType"
  },
  "risk": {
    "type": "Property",
    "value": "example risk"
  },
  "riskMitigationPlan": {
    "type": "Property",
    "value": "example riskMitigationPlan"
  },
  "riskValue": {
    "type": "Property",
    "value": "example riskValue"
  },
  "scheduledDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "statusChangeDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "statusChangeReason": {
    "type": "Property",
    "value": "example statusChangeReason"
  },
  "problemTicket": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ServiceProblem:problemxxxx0000"
    ]
  },
  "specification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:EntitySpecification:594a3f20-0000-4000-8000-f4c459a87659"
  },
  "status": {
    "type": "Property",
    "value": "acknowledged"
  },
  "targetEntity": {
    "type": "Property",
    "value": [
      {
        "id": "1",
        "name": "example name",
        "role": "example role",
        "@referredType": "Organization",
        "@type": "RelatedEntity"
      }
    ]
  },
  "troubleTicket": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:TroubleTicket:3180"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF655 API ChangeManagement 4.0.0 Swagger schema (the specification has no example payload for ChangeRequest); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ChangeRequest/context.jsonld"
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

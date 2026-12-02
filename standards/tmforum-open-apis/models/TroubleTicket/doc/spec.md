<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: TroubleTicket
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A trouble ticket is a record of an issue that is created, tracked, and managed by a trouble ticket management system (TM Forum TMF621 Trouble Ticket 5.0.1, OpenAPI component TroubleTicket; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.2
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:TroubleTicket:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'TroubleTicket'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'TroubleTicket' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:TroubleTicket:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: Name of the trouble ticket, typically a short description provided by the user that create the ticket. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/name](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/name)
- `description[string]`: Description of the trouble or issue. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/description](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/description)
- `severity[string]`: The severity of the issue. Indicate the implication of the issue on the expected functionality e.g. of a system, application, service etc.. Severity values can be for example : Critical, Major, Minor. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/severity](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/severity)
- `ticketType[string]`: Represent a business type of the trouble ticket e.g. incident, complain, request. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/ticketType](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/ticketType)
- `attachment[array]`: File(s) attached to the trouble ticket. e.g. picture of broken device, scanning of a bill or charge. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/attachment](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/attachment)
- `channel[object]`: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/channel](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/channel)
- `creationDate[date-time]`: The date on which the trouble ticket was created. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/creationDate](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/creationDate)
- `requestedResolutionDate[date-time]`: The resolution date requested by the user. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/requestedResolutionDate](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/requestedResolutionDate)
- `expectedResolutionDate[date-time]`: The expected resolution date determined by the trouble ticket system. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/expectedResolutionDate](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/expectedResolutionDate)
- `resolutionDate[date-time]`: The date and time the trouble ticket was resolved. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/resolutionDate](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/resolutionDate)
- `externalIdentifier[array]`: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/externalIdentifier](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/externalIdentifier)
- `lastUpdate[date-time]`: The date and time that the trouble ticket was last updated. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/lastUpdate](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/lastUpdate)
- `note[array]`: The note(s) that are associated to the ticket. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/note](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/note)
- `priority[string]`: The priority of the trouble ticket and how quickly the issue should be resolved. Example: Critical, High, Medium, Low. The value is set by the ticket management system considering the severity, ticket type etc. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/priority](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/priority)
- `relatedEntity[array]`: An entity that is related to the ticket such as a bill, a product, etc. The entity against which the ticket is associated. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/relatedEntity](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/relatedEntity)
- `relatedParty[array]`: The related party(ies) that are associated to the ticket. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/relatedParty](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/relatedParty)
- `status[string]`: Possible values for the status of the trouble ticket. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/status](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/status)
- `statusChangeDate[date-time]`: The date and time the status changed. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/statusChangeDate](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/statusChangeDate)
- `statusChangeReason[string]`: The reason for changing the status. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/statusChangeReason](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/statusChangeReason)
- `statusChangeHistory[array]`: The status change history that are associated to the ticket. Populated by the server. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/statusChangeHistory](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/statusChangeHistory)
- `troubleTicketRelationship[array]`: A list of trouble ticket relationships (TroubleTicketRelationship [*]). Represents a relationship between trouble tickets. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/troubleTicketRelationship](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/troubleTicketRelationship)
- `troubleTicketSpecification[uri]`: reference to an TroubleTicketSpecification object. In TMF this is a TroubleTicketSpecificationRef object; here the NGSI-LD id of the referenced TroubleTicketSpecification entity (urn:ngsi-ld:TroubleTicketSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/troubleTicketSpecification](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/troubleTicketSpecification)
- `troubleTicketCharacteristic[array]`: List of characteristics of the trouble ticket. Model: [https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/troubleTicketCharacteristic](https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/troubleTicketCharacteristic)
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
TroubleTicket:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:TroubleTicket:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - TroubleTicket
      description: NGSI-LD Entity type. It must be equal to 'TroubleTicket'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''TroubleTicket'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:TroubleTicket:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      description: Name of the trouble ticket, typically a short description provided by the user that create the ticket
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/name
    description:
      type: string
      description: Description of the trouble or issue
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/description
    severity:
      type: string
      description: 'The severity of the issue. Indicate the implication of the issue on the expected functionality e.g. of a system, application, service etc.. Severity values can be for example : Critical, Major, Minor'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/severity
    ticketType:
      type: string
      description: Represent a business type of the trouble ticket e.g. incident, complain, request
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/ticketType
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
              - https://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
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
      description: File(s) attached to the trouble ticket. e.g. picture of broken device, scanning of a bill or charge
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/attachment
    channel:
      type: object
      description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/channel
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
    creationDate:
      type: string
      format: date-time
      description: The date on which the trouble ticket was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/creationDate
    requestedResolutionDate:
      type: string
      format: date-time
      description: The resolution date requested by the user
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/requestedResolutionDate
    expectedResolutionDate:
      type: string
      format: date-time
      description: The expected resolution date determined by the trouble ticket system
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/expectedResolutionDate
    resolutionDate:
      type: string
      format: date-time
      description: The date and time the trouble ticket was resolved
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/resolutionDate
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
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/externalIdentifier
    lastUpdate:
      type: string
      format: date-time
      description: The date and time that the trouble ticket was last updated
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/lastUpdate
    note:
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
            description: Identifier of the note within its containing entity
            examples:
            - afa9-3d90aaa8da0f
          author:
            type: string
            description: Author of the note
            examples:
            - Mr. N. Bene
          date:
            type: string
            format: date-time
            description: Date of the note
            examples:
            - '2020-11-20T08:00:00Z'
          text:
            type: string
            description: Text of the note
            examples:
            - This is important
      description: The note(s) that are associated to the ticket.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/note
    priority:
      type: string
      description: 'The priority of the trouble ticket and how quickly the issue should be resolved. Example: Critical, High, Medium, Low. The value is set by the ticket management system considering the severity, ticket type etc...'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/priority
    relatedEntity:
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
            type: string
          entity:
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
      description: An entity that is related to the ticket such as a bill, a product, etc. The entity against which the ticket is associated.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/relatedEntity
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
      description: The related party(ies) that are associated to the ticket.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/relatedParty
    status:
      enum:
      - acknowledged
      - rejected
      - pending
      - held
      - inProgress
      - cancelled
      - closed
      - resolved
      type: string
      description: Possible values for the status of the trouble ticket
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/status
    statusChangeDate:
      type: string
      format: date-time
      description: The date and time the status changed.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/statusChangeDate
    statusChangeReason:
      type: string
      description: The reason for changing the status
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/statusChangeReason
    statusChangeHistory:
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
        - statusChangeDate:
            type: string
            format: date-time
            description: The date and time the status changed.
          statusChangeReason:
            type: string
            description: The reason why the status changed.
          status:
            enum:
            - acknowledged
            - rejected
            - pending
            - held
            - inProgress
            - cancelled
            - closed
            - resolved
            type: string
            description: Possible values for the status of the trouble ticket
      description: The status change history that are associated to the ticket. Populated by the server
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/statusChangeHistory
    troubleTicketRelationship:
      type: array
      items:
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
        - id:
            type: string
            description: Unique identifier of the related trouble ticket
          name:
            type: string
            description: Name of the trouble ticket
          relationshipType:
            type: string
            description: Type of relationship
      description: A list of trouble ticket relationships (TroubleTicketRelationship [*]). Represents a relationship between trouble tickets
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/troubleTicketRelationship
    troubleTicketSpecification:
      type: string
      format: uri
      description: reference to an TroubleTicketSpecification object. In TMF this is a TroubleTicketSpecificationRef object; here the NGSI-LD id of the referenced TroubleTicketSpecification entity (urn:ngsi-ld:TroubleTicketSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/troubleTicketSpecification
    troubleTicketCharacteristic:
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
            description: Collection of characteristic relationships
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
      description: List of characteristics of the trouble ticket
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF621_TroubleTicket/blob/v5.0.0/TMF621-Trouble_Ticket-v5.0.1.oas.yaml#/components/schemas/TroubleTicket/properties/troubleTicketCharacteristic
  type: object
  description: A trouble ticket is a record of an issue that is created, tracked, and managed by a trouble ticket management system (TM Forum TMF621 Trouble Ticket 5.0.1, OpenAPI component TroubleTicket; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.2
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TroubleTicket/schema.json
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

#### TroubleTicket NGSI-v2 key-values Example

Here is an example of a TroubleTicket in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TroubleTicket:3180",
  "type": "TroubleTicket",
  "tmfId": "3180",
  "creationDate": "2022-05-31T07:34:45.968Z",
  "description": "I do not accept the last VOD charge, since the movie was constantly interrupted, I had to quick watching the movie in the middle ",
  "expectedResolutionDate": "2019-06-10T07:34:45.968Z",
  "lastUpdate": "2022-05-31T07:34:45.968Z",
  "name": "complaint over last bill",
  "priority": "High",
  "requestedResolutionDate": "2022-05-31T07:34:45.968Z",
  "resolutionDate": "2022-05-31T07:34:45.968Z",
  "severity": "Minor",
  "status": "resolved",
  "statusChangeDate": "2022-05-31T07:34:45.968Z",
  "statusChangeReason": "Apply full credit",
  "ticketType": "Bill Dispute",
  "troubleTicketCharacteristic": [
    {
      "id": "1",
      "name": "disputeAmount",
      "valueType": "number",
      "value": 40,
      "@type": "NumberCharacteristic"
    },
    {
      "id": "2",
      "name": "creditAmount",
      "valueType": "number",
      "value": 40,
      "characteristicRelationship": [
        {
          "id": "4",
          "relationshipType": "dependency",
          "@type": "CharacteristicRelationship"
        }
      ],
      "@type": "NumberCharacteristic"
    },
    {
      "id": "3",
      "name": "currency",
      "valueType": "string",
      "value": "USD",
      "@type": "StringCharacteristic"
    },
    {
      "id": "4",
      "name": "creditReason",
      "valueType": "string",
      "value": "Network connectivity issues",
      "@type": "StringCharacteristic"
    }
  ],
  "attachment": [
    {
      "description": "Scanned disputed bill",
      "attachmentType": "billCopy",
      "mimeType": "image/png",
      "name": "March Bill",
      "url": "https://mycsp.com:7070/docloader?docnum=3534555",
      "@type": "Attachment"
    }
  ],
  "channel": {
    "id": "8774",
    "name": "self service",
    "@type": "ChannelRef"
  },
  "note": [
    {
      "id": "77456",
      "author": "customer care agent",
      "date": "2019-05-31T07:34:45.968Z",
      "text": "This is quite important, please approach me as soon as possible",
      "@type": "Note"
    }
  ],
  "relatedEntity": [
    {
      "role": "disputedBill",
      "@type": "RelatedEntity",
      "entity": {
        "id": "3472",
        "href": "https://mycsp.com:8080/tmf-api/customerBillManagement/v5/customerBill/8297",
        "name": "March 2019 Bill",
        "@type": "EntityRef",
        "@referredType": "CustomerBill"
      }
    },
    {
      "role": "affectedProduct",
      "@type": "RelatedEntity",
      "entity": {
        "id": "urn:ngsi-ld:Product:g265-tf85",
        "name": "Voice Over IP Basic instance",
        "@type": "EntityRef",
        "@referredType": "Product"
      }
    }
  ],
  "relatedParty": [
    {
      "role": "member",
      "partyOrPartyRole": {
        "id": "9866",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/9866",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    },
    {
      "role": "reporter",
      "partyOrPartyRole": {
        "id": "9877",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    },
    {
      "role": "customer",
      "partyOrPartyRole": {
        "id": "9176",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/customer/9176",
        "@type": "PartyRoleRef",
        "@referredType": "Customer"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    }
  ],
  "statusChangeHistory": [
    {
      "statusChangeDate": "2022-05-28T07:34:45.968Z",
      "statusChangeReason": "trouble ticket created ",
      "status": "acknowledged",
      "@type": "StatusChange"
    },
    {
      "statusChangeDate": "2022-05-28T08:34:45.968Z",
      "statusChangeReason": "start process",
      "status": "inProgress",
      "@type": "StatusChange"
    },
    {
      "statusChangeDate": "2022-05-29T07:34:45.968Z",
      "statusChangeReason": "Need more information from the customer",
      "status": "pending",
      "@type": "StatusChange"
    },
    {
      "statusChangeDate": "2022-05-31T07:34:45.968Z",
      "statusChangeReason": "Apply full credit",
      "status": "resolved",
      "@type": "StatusChange"
    }
  ],
  "troubleTicketRelationship": [
    {
      "id": "567433",
      "href": "https://mycsp.com:8080/tmf-api/troubleTicket/v5/troubleTicket/567433",
      "name": "Network Coverage",
      "relationshipType": "dependecy",
      "@type": "TroubleTicketRelationship"
    }
  ],
  "externalIdentifier": [
    {
      "id": "3331234",
      "owner": "BMC Remedy",
      "externalIdentifierType": "Incident",
      "@type": "ExternalIdentifier"
    }
  ],
  "tmfType": "TroubleTicket",
  "source": "Adapted from the example payload 'TroubleTicket_retrieve_example_response' of the TMF621 Trouble Ticket 5.0.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids; a relatedEntity 'affectedProduct' pointing to the Product example added."
}
```

</details>

#### TroubleTicket NGSI-v2 normalized Example

Here is an example of a TroubleTicket in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TroubleTicket:3180",
  "type": "TroubleTicket",
  "tmfId": {
    "type": "Text",
    "value": "3180"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2022-05-31T07:34:45.968Z"
  },
  "description": {
    "type": "Text",
    "value": "I do not accept the last VOD charge, since the movie was constantly interrupted, I had to quick watching the movie in the middle "
  },
  "expectedResolutionDate": {
    "type": "DateTime",
    "value": "2019-06-10T07:34:45.968Z"
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2022-05-31T07:34:45.968Z"
  },
  "name": {
    "type": "Text",
    "value": "complaint over last bill"
  },
  "priority": {
    "type": "Text",
    "value": "High"
  },
  "requestedResolutionDate": {
    "type": "DateTime",
    "value": "2022-05-31T07:34:45.968Z"
  },
  "resolutionDate": {
    "type": "DateTime",
    "value": "2022-05-31T07:34:45.968Z"
  },
  "severity": {
    "type": "Text",
    "value": "Minor"
  },
  "status": {
    "type": "Text",
    "value": "resolved"
  },
  "statusChangeDate": {
    "type": "DateTime",
    "value": "2022-05-31T07:34:45.968Z"
  },
  "statusChangeReason": {
    "type": "Text",
    "value": "Apply full credit"
  },
  "ticketType": {
    "type": "Text",
    "value": "Bill Dispute"
  },
  "troubleTicketCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1",
        "name": "disputeAmount",
        "valueType": "number",
        "value": 40,
        "@type": "NumberCharacteristic"
      },
      {
        "id": "2",
        "name": "creditAmount",
        "valueType": "number",
        "value": 40,
        "characteristicRelationship": [
          {
            "id": "4",
            "relationshipType": "dependency",
            "@type": "CharacteristicRelationship"
          }
        ],
        "@type": "NumberCharacteristic"
      },
      {
        "id": "3",
        "name": "currency",
        "valueType": "string",
        "value": "USD",
        "@type": "StringCharacteristic"
      },
      {
        "id": "4",
        "name": "creditReason",
        "valueType": "string",
        "value": "Network connectivity issues",
        "@type": "StringCharacteristic"
      }
    ]
  },
  "attachment": {
    "type": "StructuredValue",
    "value": [
      {
        "description": "Scanned disputed bill",
        "attachmentType": "billCopy",
        "mimeType": "image/png",
        "name": "March Bill",
        "url": "https://mycsp.com:7070/docloader?docnum=3534555",
        "@type": "Attachment"
      }
    ]
  },
  "channel": {
    "type": "StructuredValue",
    "value": {
      "id": "8774",
      "name": "self service",
      "@type": "ChannelRef"
    }
  },
  "note": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "77456",
        "author": "customer care agent",
        "date": "2019-05-31T07:34:45.968Z",
        "text": "This is quite important, please approach me as soon as possible",
        "@type": "Note"
      }
    ]
  },
  "relatedEntity": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "disputedBill",
        "@type": "RelatedEntity",
        "entity": {
          "id": "3472",
          "href": "https://mycsp.com:8080/tmf-api/customerBillManagement/v5/customerBill/8297",
          "name": "March 2019 Bill",
          "@type": "EntityRef",
          "@referredType": "CustomerBill"
        }
      },
      {
        "role": "affectedProduct",
        "@type": "RelatedEntity",
        "entity": {
          "id": "urn:ngsi-ld:Product:g265-tf85",
          "name": "Voice Over IP Basic instance",
          "@type": "EntityRef",
          "@referredType": "Product"
        }
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "member",
        "partyOrPartyRole": {
          "id": "9866",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/9866",
          "@type": "PartyRef",
          "@referredType": "Individual"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      },
      {
        "role": "reporter",
        "partyOrPartyRole": {
          "id": "9877",
          "@type": "PartyRef",
          "@referredType": "Individual"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      },
      {
        "role": "customer",
        "partyOrPartyRole": {
          "id": "9176",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/customer/9176",
          "@type": "PartyRoleRef",
          "@referredType": "Customer"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      }
    ]
  },
  "statusChangeHistory": {
    "type": "StructuredValue",
    "value": [
      {
        "statusChangeDate": "2022-05-28T07:34:45.968Z",
        "statusChangeReason": "trouble ticket created ",
        "status": "acknowledged",
        "@type": "StatusChange"
      },
      {
        "statusChangeDate": "2022-05-28T08:34:45.968Z",
        "statusChangeReason": "start process",
        "status": "inProgress",
        "@type": "StatusChange"
      },
      {
        "statusChangeDate": "2022-05-29T07:34:45.968Z",
        "statusChangeReason": "Need more information from the customer",
        "status": "pending",
        "@type": "StatusChange"
      },
      {
        "statusChangeDate": "2022-05-31T07:34:45.968Z",
        "statusChangeReason": "Apply full credit",
        "status": "resolved",
        "@type": "StatusChange"
      }
    ]
  },
  "troubleTicketRelationship": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "567433",
        "href": "https://mycsp.com:8080/tmf-api/troubleTicket/v5/troubleTicket/567433",
        "name": "Network Coverage",
        "relationshipType": "dependecy",
        "@type": "TroubleTicketRelationship"
      }
    ]
  },
  "externalIdentifier": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "3331234",
        "owner": "BMC Remedy",
        "externalIdentifierType": "Incident",
        "@type": "ExternalIdentifier"
      }
    ]
  },
  "tmfType": {
    "type": "Text",
    "value": "TroubleTicket"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'TroubleTicket_retrieve_example_response' of the TMF621 Trouble Ticket 5.0.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids; a relatedEntity 'affectedProduct' pointing to the Product example added."
  }
}
```

</details>

#### TroubleTicket NGSI-LD key-values Example

Here is an example of a TroubleTicket in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TroubleTicket:3180",
  "type": "TroubleTicket",
  "tmfId": "3180",
  "creationDate": "2022-05-31T07:34:45.968Z",
  "description": "I do not accept the last VOD charge, since the movie was constantly interrupted, I had to quick watching the movie in the middle ",
  "expectedResolutionDate": "2019-06-10T07:34:45.968Z",
  "lastUpdate": "2022-05-31T07:34:45.968Z",
  "name": "complaint over last bill",
  "priority": "High",
  "requestedResolutionDate": "2022-05-31T07:34:45.968Z",
  "resolutionDate": "2022-05-31T07:34:45.968Z",
  "severity": "Minor",
  "status": "resolved",
  "statusChangeDate": "2022-05-31T07:34:45.968Z",
  "statusChangeReason": "Apply full credit",
  "ticketType": "Bill Dispute",
  "troubleTicketCharacteristic": [
    {
      "id": "1",
      "name": "disputeAmount",
      "valueType": "number",
      "value": 40,
      "@type": "NumberCharacteristic"
    },
    {
      "id": "2",
      "name": "creditAmount",
      "valueType": "number",
      "value": 40,
      "characteristicRelationship": [
        {
          "id": "4",
          "relationshipType": "dependency",
          "@type": "CharacteristicRelationship"
        }
      ],
      "@type": "NumberCharacteristic"
    },
    {
      "id": "3",
      "name": "currency",
      "valueType": "string",
      "value": "USD",
      "@type": "StringCharacteristic"
    },
    {
      "id": "4",
      "name": "creditReason",
      "valueType": "string",
      "value": "Network connectivity issues",
      "@type": "StringCharacteristic"
    }
  ],
  "attachment": [
    {
      "description": "Scanned disputed bill",
      "attachmentType": "billCopy",
      "mimeType": "image/png",
      "name": "March Bill",
      "url": "https://mycsp.com:7070/docloader?docnum=3534555",
      "@type": "Attachment"
    }
  ],
  "channel": {
    "id": "8774",
    "name": "self service",
    "@type": "ChannelRef"
  },
  "note": [
    {
      "id": "77456",
      "author": "customer care agent",
      "date": "2019-05-31T07:34:45.968Z",
      "text": "This is quite important, please approach me as soon as possible",
      "@type": "Note"
    }
  ],
  "relatedEntity": [
    {
      "role": "disputedBill",
      "@type": "RelatedEntity",
      "entity": {
        "id": "3472",
        "href": "https://mycsp.com:8080/tmf-api/customerBillManagement/v5/customerBill/8297",
        "name": "March 2019 Bill",
        "@type": "EntityRef",
        "@referredType": "CustomerBill"
      }
    },
    {
      "role": "affectedProduct",
      "@type": "RelatedEntity",
      "entity": {
        "id": "urn:ngsi-ld:Product:g265-tf85",
        "name": "Voice Over IP Basic instance",
        "@type": "EntityRef",
        "@referredType": "Product"
      }
    }
  ],
  "relatedParty": [
    {
      "role": "member",
      "partyOrPartyRole": {
        "id": "9866",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/9866",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    },
    {
      "role": "reporter",
      "partyOrPartyRole": {
        "id": "9877",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    },
    {
      "role": "customer",
      "partyOrPartyRole": {
        "id": "9176",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/customer/9176",
        "@type": "PartyRoleRef",
        "@referredType": "Customer"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    }
  ],
  "statusChangeHistory": [
    {
      "statusChangeDate": "2022-05-28T07:34:45.968Z",
      "statusChangeReason": "trouble ticket created ",
      "status": "acknowledged",
      "@type": "StatusChange"
    },
    {
      "statusChangeDate": "2022-05-28T08:34:45.968Z",
      "statusChangeReason": "start process",
      "status": "inProgress",
      "@type": "StatusChange"
    },
    {
      "statusChangeDate": "2022-05-29T07:34:45.968Z",
      "statusChangeReason": "Need more information from the customer",
      "status": "pending",
      "@type": "StatusChange"
    },
    {
      "statusChangeDate": "2022-05-31T07:34:45.968Z",
      "statusChangeReason": "Apply full credit",
      "status": "resolved",
      "@type": "StatusChange"
    }
  ],
  "troubleTicketRelationship": [
    {
      "id": "567433",
      "href": "https://mycsp.com:8080/tmf-api/troubleTicket/v5/troubleTicket/567433",
      "name": "Network Coverage",
      "relationshipType": "dependecy",
      "@type": "TroubleTicketRelationship"
    }
  ],
  "externalIdentifier": [
    {
      "id": "3331234",
      "owner": "BMC Remedy",
      "externalIdentifierType": "Incident",
      "@type": "ExternalIdentifier"
    }
  ],
  "tmfType": "TroubleTicket",
  "source": "Adapted from the example payload 'TroubleTicket_retrieve_example_response' of the TMF621 Trouble Ticket 5.0.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids; a relatedEntity 'affectedProduct' pointing to the Product example added.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TroubleTicket/context.jsonld"
  ]
}
```

</details>

#### TroubleTicket NGSI-LD normalized Example

Here is an example of a TroubleTicket in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TroubleTicket:3180",
  "type": "TroubleTicket",
  "tmfId": {
    "type": "Property",
    "value": "3180"
  },
  "creationDate": {
    "type": "Property",
    "value": "2022-05-31T07:34:45.968Z"
  },
  "description": {
    "type": "Property",
    "value": "I do not accept the last VOD charge, since the movie was constantly interrupted, I had to quick watching the movie in the middle "
  },
  "expectedResolutionDate": {
    "type": "Property",
    "value": "2019-06-10T07:34:45.968Z"
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2022-05-31T07:34:45.968Z"
  },
  "name": {
    "type": "Property",
    "value": "complaint over last bill"
  },
  "priority": {
    "type": "Property",
    "value": "High"
  },
  "requestedResolutionDate": {
    "type": "Property",
    "value": "2022-05-31T07:34:45.968Z"
  },
  "resolutionDate": {
    "type": "Property",
    "value": "2022-05-31T07:34:45.968Z"
  },
  "severity": {
    "type": "Property",
    "value": "Minor"
  },
  "status": {
    "type": "Property",
    "value": "resolved"
  },
  "statusChangeDate": {
    "type": "Property",
    "value": "2022-05-31T07:34:45.968Z"
  },
  "statusChangeReason": {
    "type": "Property",
    "value": "Apply full credit"
  },
  "ticketType": {
    "type": "Property",
    "value": "Bill Dispute"
  },
  "troubleTicketCharacteristic": {
    "type": "Property",
    "value": [
      {
        "id": "1",
        "name": "disputeAmount",
        "valueType": "number",
        "value": 40,
        "@type": "NumberCharacteristic"
      },
      {
        "id": "2",
        "name": "creditAmount",
        "valueType": "number",
        "value": 40,
        "characteristicRelationship": [
          {
            "id": "4",
            "relationshipType": "dependency",
            "@type": "CharacteristicRelationship"
          }
        ],
        "@type": "NumberCharacteristic"
      },
      {
        "id": "3",
        "name": "currency",
        "valueType": "string",
        "value": "USD",
        "@type": "StringCharacteristic"
      },
      {
        "id": "4",
        "name": "creditReason",
        "valueType": "string",
        "value": "Network connectivity issues",
        "@type": "StringCharacteristic"
      }
    ]
  },
  "attachment": {
    "type": "Property",
    "value": [
      {
        "description": "Scanned disputed bill",
        "attachmentType": "billCopy",
        "mimeType": "image/png",
        "name": "March Bill",
        "url": "https://mycsp.com:7070/docloader?docnum=3534555",
        "@type": "Attachment"
      }
    ]
  },
  "channel": {
    "type": "Property",
    "value": {
      "id": "8774",
      "name": "self service",
      "@type": "ChannelRef"
    }
  },
  "note": {
    "type": "Property",
    "value": [
      {
        "id": "77456",
        "author": "customer care agent",
        "date": "2019-05-31T07:34:45.968Z",
        "text": "This is quite important, please approach me as soon as possible",
        "@type": "Note"
      }
    ]
  },
  "relatedEntity": {
    "type": "Property",
    "value": [
      {
        "role": "disputedBill",
        "@type": "RelatedEntity",
        "entity": {
          "id": "3472",
          "href": "https://mycsp.com:8080/tmf-api/customerBillManagement/v5/customerBill/8297",
          "name": "March 2019 Bill",
          "@type": "EntityRef",
          "@referredType": "CustomerBill"
        }
      },
      {
        "role": "affectedProduct",
        "@type": "RelatedEntity",
        "entity": {
          "id": "urn:ngsi-ld:Product:g265-tf85",
          "name": "Voice Over IP Basic instance",
          "@type": "EntityRef",
          "@referredType": "Product"
        }
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "member",
        "partyOrPartyRole": {
          "id": "9866",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/9866",
          "@type": "PartyRef",
          "@referredType": "Individual"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      },
      {
        "role": "reporter",
        "partyOrPartyRole": {
          "id": "9877",
          "@type": "PartyRef",
          "@referredType": "Individual"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      },
      {
        "role": "customer",
        "partyOrPartyRole": {
          "id": "9176",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/customer/9176",
          "@type": "PartyRoleRef",
          "@referredType": "Customer"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      }
    ]
  },
  "statusChangeHistory": {
    "type": "Property",
    "value": [
      {
        "statusChangeDate": "2022-05-28T07:34:45.968Z",
        "statusChangeReason": "trouble ticket created ",
        "status": "acknowledged",
        "@type": "StatusChange"
      },
      {
        "statusChangeDate": "2022-05-28T08:34:45.968Z",
        "statusChangeReason": "start process",
        "status": "inProgress",
        "@type": "StatusChange"
      },
      {
        "statusChangeDate": "2022-05-29T07:34:45.968Z",
        "statusChangeReason": "Need more information from the customer",
        "status": "pending",
        "@type": "StatusChange"
      },
      {
        "statusChangeDate": "2022-05-31T07:34:45.968Z",
        "statusChangeReason": "Apply full credit",
        "status": "resolved",
        "@type": "StatusChange"
      }
    ]
  },
  "troubleTicketRelationship": {
    "type": "Property",
    "value": [
      {
        "id": "567433",
        "href": "https://mycsp.com:8080/tmf-api/troubleTicket/v5/troubleTicket/567433",
        "name": "Network Coverage",
        "relationshipType": "dependecy",
        "@type": "TroubleTicketRelationship"
      }
    ]
  },
  "externalIdentifier": {
    "type": "Property",
    "value": [
      {
        "id": "3331234",
        "owner": "BMC Remedy",
        "externalIdentifierType": "Incident",
        "@type": "ExternalIdentifier"
      }
    ]
  },
  "tmfType": {
    "type": "Property",
    "value": "TroubleTicket"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'TroubleTicket_retrieve_example_response' of the TMF621 Trouble Ticket 5.0.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids; a relatedEntity 'affectedProduct' pointing to the Product example added."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TroubleTicket/context.jsonld"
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

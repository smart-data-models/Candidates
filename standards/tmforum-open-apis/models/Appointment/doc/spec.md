<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Appointment
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An Appointment is an arrangement to do something or meet someone at a particular time, at a place (for face to face appointment) or in a contact medium (for phone appointment). (TM Forum TMF646 Appointment 4.0.0, Swagger definition Appointment; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Appointment:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Appointment'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Appointment:&lt;tmfId&gt;. Unique identifier of the appointment. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/id](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/id)
- `href[string]`: Unique URI used to access to the appointment resource. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/href](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/href)
- `category[string]`: Business category : intervention for example or to be more precise after SalesIntervention, orderDeliveryIntervention,. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/category](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/category)
- `creationDate[date-time]`: Appointment creation date. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/creationDate](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/creationDate)
- `description[string]`: Short free text describing the appointment. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/description](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/description)
- `externalId[string]`: External reference known by the customer. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/externalId](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/externalId)
- `lastUpdate[date-time]`: Date of last appointment update. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/lastUpdate](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/lastUpdate)
- `attachment[array]`: An attachment by value or by reference. For AttachmentRefOrValue, the attribute type,schemaLocation and referredType are related to the contained entity and not to AttchmentRefOrValue itself. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/attachment](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/attachment)
- `calendarEvent[object]`: A calendar event reference (CalendarEventRef). The appointment is associated with a calendar event (an happening at a point of time) associated to a calendar entry. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/calendarEvent](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/calendarEvent)
  - `id[string]`: Unique identifier of a related entity.
  - `href[string]`: Reference of the related entity.
  - `name[string]`: Name of the related entity.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `contactMedium[array]`: Indicates the contact medium that could be used to contact the party. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/contactMedium](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/contactMedium)
- `note[array]`: Extra information about a given entity. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/note](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/note)
- `relatedEntity[array]`: A reference to an entity, where the type of the entity is not known in advance. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/relatedEntity](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/relatedEntity)
- `relatedParty[array]`: Related Entity reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/relatedParty](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/relatedParty)
- `relatedPlace[object]`: Related place defines (by reference or value) the place where the appointment will take place. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/relatedPlace](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/relatedPlace)
  - `id[string]`: Unique identifier of the place
  - `href[string]`: Unique reference of the place
  - `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
  - `role[string]`
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `status[string]`: Valid values for the lifecycle state of the appointment. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/status](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/status)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/validFor](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/@baseType](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/@schemaLocation](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Appointment' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/@type](https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `type`
- `validFor`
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
Appointment:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Appointment:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Appointment
      description: NGSI-LD Entity type. It must be equal to 'Appointment'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Appointment:<tmfId>. Unique identifier of the appointment
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/id
    href:
      type: string
      description: Unique URI used to access to the appointment resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/href
    category:
      type: string
      description: 'Business category : intervention for example or to be more precise after SalesIntervention, orderDeliveryIntervention,...'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/category
    creationDate:
      type: string
      format: date-time
      description: Appointment creation date
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/creationDate
    description:
      type: string
      description: Short free text describing the appointment
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/description
    externalId:
      type: string
      description: External reference known by the customer
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/externalId
    lastUpdate:
      type: string
      format: date-time
      description: Date of last appointment update
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/lastUpdate
    attachment:
      type: array
      items:
        type: object
        description: An attachment by value or by reference. For AttachmentRefOrValue, the attribute type,schemaLocation and referredType are related to the contained entity and not to AttchmentRefOrValue itself
        properties:
          id:
            type: string
            description: Unique identifier for this particular attachment
          href:
            type: string
            description: URI for this Attachment
          attachmentType:
            type: string
            description: Attachment type such as video, picture
          content:
            type: string
            description: The actual contents of the attachment object, if embedded, encoded as base64
          description:
            type: string
            description: A narrative text describing the content of the attachment
          mimeType:
            type: string
            description: Attachment mime type such as extension file for video, picture and document
          name:
            type: string
            description: The name of the attachment
          url:
            type: string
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
                type: string
                format: date-time
                description: End of the time period, using IETC-RFC-3339 format
              startDateTime:
                type: string
                format: date-time
                description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: An attachment by value or by reference. For AttachmentRefOrValue, the attribute type,schemaLocation and referredType are related to the contained entity and not to AttchmentRefOrValue itself
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/attachment
    calendarEvent:
      type: object
      description: A calendar event reference (CalendarEventRef). The appointment is associated with a calendar event (an happening at a point of time) associated to a calendar entry.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/calendarEvent
      properties:
        id:
          type: string
          description: Unique identifier of a related entity.
        href:
          type: string
          description: Reference of the related entity.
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
          description: When sub-classing, this defines the sub-class entity name
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
      required:
      - id
    contactMedium:
      type: array
      items:
        type: object
        description: Indicates the contact medium that could be used to contact the party.
        properties:
          mediumType:
            type: string
            description: 'Type of the contact medium, such as: email address, telephone number, postal address'
          preferred:
            type: boolean
            description: If true, indicates that is the preferred contact medium
          characteristic:
            type: object
            description: Any additional characteristic(s) of this contact medium
            properties:
              city:
                type: string
                description: The city
              contactType:
                type: string
                description: 'The type of contact, for example: phone number such as mobile, fixed home, fixed office. postal address such as shipping instalation…'
              country:
                type: string
                description: The country
              emailAddress:
                type: string
                description: Full email address in standard format
              faxNumber:
                type: string
                description: The fax number of the contact
              phoneNumber:
                type: string
                description: The primary phone number of the contact
              postCode:
                type: string
                description: Postcode
              socialNetworkId:
                type: string
                description: Identifier as a member of a social network
              stateOrProvince:
                type: string
                description: State or province
              street1:
                type: string
                description: Describes the street
              street2:
                type: string
                description: Complementary street description
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                format: uri
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class entity name
          validFor:
            type: object
            description: The time period that the contact medium is valid for
            properties:
              endDateTime:
                type: string
                format: date-time
                description: End of the time period, using IETC-RFC-3339 format
              startDateTime:
                type: string
                format: date-time
                description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: Indicates the contact medium that could be used to contact the party.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/contactMedium
    note:
      type: array
      items:
        type: object
        description: Extra information about a given entity
        properties:
          id:
            type: string
            description: Identifier of the note within its containing entity (may or may not be globally unique, depending on provider implementation)
          author:
            type: string
            description: Author of the note
          date:
            type: string
            format: date-time
            description: Date of the note
          text:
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
            description: When sub-classing, this defines the sub-class entity name
      description: Extra information about a given entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/note
    relatedEntity:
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
            description: Unique identifier of a related entity.
          href:
            type: string
            description: Reference of the related entity.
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
            description: When sub-classing, this defines the sub-class entity name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: A reference to an entity, where the type of the entity is not known in advance.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/relatedEntity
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
            description: Unique identifier of a related entity.
          href:
            type: string
            description: Reference of the related entity.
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
            description: When sub-classing, this defines the sub-class entity name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: Related Entity reference. A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/relatedParty
    relatedPlace:
      type: object
      description: Related place defines (by reference or value) the place where the appointment will take place.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/relatedPlace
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
          description: When sub-classing, this defines the sub-class entity name
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
    status:
      type: string
      enum:
      - initialized
      - confirmed
      - cancelled
      - completed
      - failed
      description: Valid values for the lifecycle state of the appointment
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/status
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/validFor
      properties:
        endDateTime:
          type: string
          format: date-time
          description: End of the time period, using IETC-RFC-3339 format
        startDateTime:
          type: string
          format: date-time
          description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Appointment'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF646_AppointmentManagement/blob/v4.0.0/TMF646-Appointment-v4.0.0.swagger.json#/definitions/Appointment/properties/@type
  type: object
  description: An Appointment is an arrangement to do something or meet someone at a particular time, at a place (for face to face appointment) or in a contact medium (for phone appointment). (TM Forum TMF646 Appointment 4.0.0, Swagger definition Appointment; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - validFor
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Appointment/schema.json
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

#### Appointment NGSI-v2 key-values Example

Here is an example of a Appointment in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Appointment:7b0eae0c-0000-4000-8000-cc6c8fd0e13d",
  "type": "Appointment",
  "tmfId": "7b0eae0c-0000-4000-8000-cc6c8fd0e13d",
  "tmfType": "Appointment",
  "category": "example category",
  "creationDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative Appointment (synthetic example generated from the TMF646 schema).",
  "externalId": "example externalId",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "status": "initialized",
  "validFor": {
    "endDateTime": "2026-01-15T10:00:00Z",
    "startDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF646 Appointment 4.0.0 Swagger schema (the specification has no example payload for Appointment); values are placeholders, not real data."
}
```

</details>

#### Appointment NGSI-v2 normalized Example

Here is an example of a Appointment in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Appointment:7b0eae0c-0000-4000-8000-cc6c8fd0e13d",
  "type": "Appointment",
  "tmfId": {
    "type": "Text",
    "value": "7b0eae0c-0000-4000-8000-cc6c8fd0e13d"
  },
  "tmfType": {
    "type": "Text",
    "value": "Appointment"
  },
  "category": {
    "type": "Text",
    "value": "example category"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative Appointment (synthetic example generated from the TMF646 schema)."
  },
  "externalId": {
    "type": "Text",
    "value": "example externalId"
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "status": {
    "type": "Text",
    "value": "initialized"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "2026-01-15T10:00:00Z",
      "startDateTime": "2026-01-15T10:00:00Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF646 Appointment 4.0.0 Swagger schema (the specification has no example payload for Appointment); values are placeholders, not real data."
  }
}
```

</details>

#### Appointment NGSI-LD key-values Example

Here is an example of a Appointment in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Appointment:7b0eae0c-0000-4000-8000-cc6c8fd0e13d",
  "type": "Appointment",
  "tmfId": "7b0eae0c-0000-4000-8000-cc6c8fd0e13d",
  "tmfType": "Appointment",
  "category": "example category",
  "creationDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative Appointment (synthetic example generated from the TMF646 schema).",
  "externalId": "example externalId",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "status": "initialized",
  "validFor": {
    "endDateTime": "2026-01-15T10:00:00Z",
    "startDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF646 Appointment 4.0.0 Swagger schema (the specification has no example payload for Appointment); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Appointment/context.jsonld"
  ]
}
```

</details>

#### Appointment NGSI-LD normalized Example

Here is an example of a Appointment in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Appointment:7b0eae0c-0000-4000-8000-cc6c8fd0e13d",
  "type": "Appointment",
  "tmfId": {
    "type": "Property",
    "value": "7b0eae0c-0000-4000-8000-cc6c8fd0e13d"
  },
  "tmfType": {
    "type": "Property",
    "value": "Appointment"
  },
  "category": {
    "type": "Property",
    "value": "example category"
  },
  "creationDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative Appointment (synthetic example generated from the TMF646 schema)."
  },
  "externalId": {
    "type": "Property",
    "value": "example externalId"
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "status": {
    "type": "Property",
    "value": "initialized"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "2026-01-15T10:00:00Z",
      "startDateTime": "2026-01-15T10:00:00Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF646 Appointment 4.0.0 Swagger schema (the specification has no example payload for Appointment); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Appointment/context.jsonld"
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

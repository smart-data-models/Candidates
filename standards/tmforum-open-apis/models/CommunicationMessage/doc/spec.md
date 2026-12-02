<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CommunicationMessage
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Communication message means a notification approach in the format of a message which can be dispatched (sent) to the certain user by the system with the content which can be felt and understood by the recipient. The user can be either a final customer or a customer service agent. The message can reach the customer in different interaction channels, including: email, short message, mobile app notification (push). (TM Forum TMF681 Communication Management API 4.0.0, Swagger definition CommunicationMessage; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:CommunicationMessage:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CommunicationMessage'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:CommunicationMessage:&lt;tmfId&gt;. Unique identifier of Communication Message. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/id](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/id)
- `href[string]`: Hypertext Reference of the Communication Message. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/href](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/href)
- `content[string]`: The content of the communication message. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/content](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/content)
- `description[string]`: Description for the whole object. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/description](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/description)
- `logFlag[boolean]`: . Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/logFlag.](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/logFlag.)
- `messageType[string]`: The type of message, such as: SMS, Email, Mobile app push notification. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/messageType](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/messageType)
- `priority[string]`: The priority of the communication message. Small number means higher priority. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/priority](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/priority)
- `scheduledSendTime[date-time]`: The scheduled time for sending the communication message. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/scheduledSendTime](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/scheduledSendTime)
- `sendTime[date-time]`: The time of sending communication message. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/sendTime](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/sendTime)
- `sendTimeComplete[date-time]`: The time of completion of sending communication message. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/sendTimeComplete](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/sendTimeComplete)
- `subject[string]`: The title of the message, necessary for the email and mobile app push. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/subject](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/subject)
- `tryTimes[integer]`: How many times do you want to retry the delivery of this message?. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/tryTimes](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/tryTimes)
- `attachment[array]`: Any attachment associated with this message. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/attachment](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/attachment)
- `characteristic[array]`: Any additional characteristic(s) of this message. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/characteristic](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/characteristic)
- `receiver[array]`: The receiver(s) of this message. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/receiver](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/receiver)
- `sender[object]`: The sender of this message. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/sender](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/sender)
  - `id[string]`: ID of the sender
  - `email[string]`: Sender address of email, if the communication type is email
  - `name[string]`: Name of the sender
  - `phoneNumber[string]`: Phone number of the sender, if the communication type is SMS.
  - `party[object]`: Related Entity reference. A related party defines party or party role linked to a specific entity.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `state[string]`: Status of communication message. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/state](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/state)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/@baseType](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/@schemaLocation](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'CommunicationMessage' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/@type](https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/@type)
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
CommunicationMessage:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:CommunicationMessage:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - CommunicationMessage
      description: NGSI-LD Entity type. It must be equal to 'CommunicationMessage'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:CommunicationMessage:<tmfId>. Unique identifier of Communication Message
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/id
    href:
      type: string
      description: Hypertext Reference of the Communication Message
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/href
    content:
      type: string
      description: The content of the communication message
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/content
    description:
      type: string
      description: Description for the whole object
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/description
    logFlag:
      type: boolean
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/logFlag.
    messageType:
      type: string
      description: 'The type of message, such as: SMS, Email, Mobile app push notification'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/messageType
    priority:
      type: string
      description: The priority of the communication message. Small number means higher priority.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/priority
    scheduledSendTime:
      type: string
      format: date-time
      description: The scheduled time for sending the communication message
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/scheduledSendTime
    sendTime:
      type: string
      format: date-time
      description: The time of sending communication message
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/sendTime
    sendTimeComplete:
      type: string
      format: date-time
      description: The time of completion of sending communication message
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/sendTimeComplete
    subject:
      type: string
      description: The title of the message, necessary for the email and mobile app push
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/subject
    tryTimes:
      type: integer
      description: How many times do you want to retry the delivery of this message?
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/tryTimes
    attachment:
      type: array
      items:
        type: object
        description: Complements the description of an element (for instance a product) through video, pictures...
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
      description: Any attachment associated with this message
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/attachment
    characteristic:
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
                  description: When sub-classing, this defines the sub-class entity name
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
            description: When sub-classing, this defines the sub-class entity name
      description: Any additional characteristic(s) of this message
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/characteristic
    receiver:
      type: array
      items:
        type: object
        description: Receivers of the communication message.
        properties:
          id:
            type: string
            description: ID of the receiver
          appUserId:
            type: string
            description: ID of the mobile app user
          email:
            type: string
            description: Receiver address of email, if the communication type is email
          ip:
            type: string
            description: IP address of the receiver
          name:
            type: string
            description: Name of the receiver
          phoneNumber:
            type: string
            description: Phone number of the receiver, if the communication type is SMS.
          party:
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
      description: The receiver(s) of this message
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/receiver
    sender:
      type: object
      description: The sender of this message
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/sender
      properties:
        id:
          type: string
          description: ID of the sender
        email:
          type: string
          description: Sender address of email, if the communication type is email
        name:
          type: string
          description: Name of the sender
        phoneNumber:
          type: string
          description: Phone number of the sender, if the communication type is SMS.
        party:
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
    state:
      type: string
      enum:
      - initial
      - inProgress
      - completed
      - cancelled
      - failed
      description: Status of communication message
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/state
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''CommunicationMessage'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF681_Communication/blob/v4.0.0/TMF681-Communication-v4.0.0.swagger.json#/definitions/CommunicationMessage/properties/@type
  type: object
  description: 'Communication message means a notification approach in the format of a message which can be dispatched (sent) to the certain user by the system with the content which can be felt and understood by the recipient. The user can be either a final customer or a customer service agent. The message can reach the customer in different interaction channels, including: email, short message, mobile app notification (push). (TM Forum TMF681 Communication Management API 4.0.0, Swagger definition CommunicationMessage; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CommunicationMessage/schema.json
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

#### CommunicationMessage NGSI-v2 key-values Example

Here is an example of a CommunicationMessage in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicationMessage:43308e95-0000-4000-8000-0b1153b671c4",
  "type": "CommunicationMessage",
  "tmfId": "43308e95-0000-4000-8000-0b1153b671c4",
  "tmfType": "CommunicationMessage",
  "content": "example content",
  "description": "Illustrative CommunicationMessage (synthetic example generated from the TMF681 schema).",
  "logFlag": true,
  "messageType": "example messageType",
  "priority": "example priority",
  "scheduledSendTime": "2026-01-15T10:00:00Z",
  "sendTime": "2026-01-15T10:00:00Z",
  "sendTimeComplete": "2026-01-15T10:00:00Z",
  "subject": "example subject",
  "tryTimes": 1,
  "state": "initial",
  "source": "Synthetic example generated from the TMF681 Communication Management API 4.0.0 Swagger schema (the specification has no example payload for CommunicationMessage); values are placeholders, not real data."
}
```

</details>

#### CommunicationMessage NGSI-v2 normalized Example

Here is an example of a CommunicationMessage in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicationMessage:43308e95-0000-4000-8000-0b1153b671c4",
  "type": "CommunicationMessage",
  "tmfId": {
    "type": "Text",
    "value": "43308e95-0000-4000-8000-0b1153b671c4"
  },
  "tmfType": {
    "type": "Text",
    "value": "CommunicationMessage"
  },
  "content": {
    "type": "Text",
    "value": "example content"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative CommunicationMessage (synthetic example generated from the TMF681 schema)."
  },
  "logFlag": {
    "type": "Boolean",
    "value": true
  },
  "messageType": {
    "type": "Text",
    "value": "example messageType"
  },
  "priority": {
    "type": "Text",
    "value": "example priority"
  },
  "scheduledSendTime": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "sendTime": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "sendTimeComplete": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "subject": {
    "type": "Text",
    "value": "example subject"
  },
  "tryTimes": {
    "type": "Number",
    "value": 1
  },
  "state": {
    "type": "Text",
    "value": "initial"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF681 Communication Management API 4.0.0 Swagger schema (the specification has no example payload for CommunicationMessage); values are placeholders, not real data."
  }
}
```

</details>

#### CommunicationMessage NGSI-LD key-values Example

Here is an example of a CommunicationMessage in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicationMessage:43308e95-0000-4000-8000-0b1153b671c4",
  "type": "CommunicationMessage",
  "tmfId": "43308e95-0000-4000-8000-0b1153b671c4",
  "tmfType": "CommunicationMessage",
  "content": "example content",
  "description": "Illustrative CommunicationMessage (synthetic example generated from the TMF681 schema).",
  "logFlag": true,
  "messageType": "example messageType",
  "priority": "example priority",
  "scheduledSendTime": "2026-01-15T10:00:00Z",
  "sendTime": "2026-01-15T10:00:00Z",
  "sendTimeComplete": "2026-01-15T10:00:00Z",
  "subject": "example subject",
  "tryTimes": 1,
  "state": "initial",
  "source": "Synthetic example generated from the TMF681 Communication Management API 4.0.0 Swagger schema (the specification has no example payload for CommunicationMessage); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CommunicationMessage/context.jsonld"
  ]
}
```

</details>

#### CommunicationMessage NGSI-LD normalized Example

Here is an example of a CommunicationMessage in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicationMessage:43308e95-0000-4000-8000-0b1153b671c4",
  "type": "CommunicationMessage",
  "tmfId": {
    "type": "Property",
    "value": "43308e95-0000-4000-8000-0b1153b671c4"
  },
  "tmfType": {
    "type": "Property",
    "value": "CommunicationMessage"
  },
  "content": {
    "type": "Property",
    "value": "example content"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative CommunicationMessage (synthetic example generated from the TMF681 schema)."
  },
  "logFlag": {
    "type": "Property",
    "value": true
  },
  "messageType": {
    "type": "Property",
    "value": "example messageType"
  },
  "priority": {
    "type": "Property",
    "value": "example priority"
  },
  "scheduledSendTime": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "sendTime": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "sendTimeComplete": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "subject": {
    "type": "Property",
    "value": "example subject"
  },
  "tryTimes": {
    "type": "Property",
    "value": 1
  },
  "state": {
    "type": "Property",
    "value": "initial"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF681 Communication Management API 4.0.0 Swagger schema (the specification has no example payload for CommunicationMessage); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CommunicationMessage/context.jsonld"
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

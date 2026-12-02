<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DigitalIdentity
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **DigitalIdentity is a class that allow to describe a digital identity for an individual or a resource or a specific party role. One of these three MUST be provided. If an individual is provided, this identity will be for all her/his partyRole. To avoid confusion it is recommended in this case to not provide partyRoleIdentified. (TM Forum TMF720 Digital Identity Management 4.0.0, Swagger definition DigitalIdentity; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:DigitalIdentity:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DigitalIdentity'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:DigitalIdentity:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/id](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/href](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/href)
- `creationDate[date-time]`: Date and time of the Digital Identity creation (timestamp). Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/creationDate](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/creationDate)
- `lastUpdate[date-time]`: Date and time of the Digital Identity last update (timestamp). Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/lastUpdate](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/lastUpdate)
- `nickname[string]`: Nickname associated to this digital identity (like Juanito17 or the QuebecMoose etc...). Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/nickname](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/nickname)
- `status[string]`: Used to indicate the current lifecycle status of this digital identity (unknown, active, suspended, archived). Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/status](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/status)
- `attachment[array]`: List of attachment associated with this digital identity. Could be use to link a cute cat or moose picture to a digital identity for example. Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/attachment](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/attachment)
- `contactMedium[array]`: List of contact medium associated with the digital identity. Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/contactMedium](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/contactMedium)
- `credential[array]`: A list of credential/authentification method that are used for this digital identity. Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/credential](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/credential)
- `individualIdentified[object]`: Individual identified by this digital identity. In this case the digitial identity is for all her/his role. It is recommended to not provide partyRoleIdentified if individualIdentified provided. Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/individualIdentified](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/individualIdentified)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `name[string]`: Name of the related entity.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `partyRoleIdentified[array]`: Related Parties who are identified by this digital identity. Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/partyRoleIdentified](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/partyRoleIdentified)
- `relatedParty[array]`: Parties who have an interest in this digital identity (like the organization in charge of providing identity). This is NOT the party identified by this digital identity. Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/relatedParty](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/relatedParty)
- `resourceIdentified[uri]`: Resource identified by this digital identity. It is recommended to no provided individualIdentified or partyRoleIdentified if resourceIdentified provided. In TMF this is a ResourceRef object; here the NGSI-LD id of the referenced Resource entity (urn:ngsi-ld:Resource:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/resourceIdentified](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/resourceIdentified)
- `validFor[object]`: The period for which this digial identity is valid. Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/validFor](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/@baseType](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/@schemaLocation](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'DigitalIdentity' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/@type](https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/@type)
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
DigitalIdentity:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:DigitalIdentity:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - DigitalIdentity
      description: NGSI-LD Entity type. It must be equal to 'DigitalIdentity'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:DigitalIdentity:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/href
    creationDate:
      type: string
      format: date-time
      description: Date and time of the Digital Identity creation (timestamp)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/creationDate
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the Digital Identity last update (timestamp)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/lastUpdate
    nickname:
      type: string
      description: Nickname associated to this digital identity (like Juanito17 or the QuebecMoose etc...).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/nickname
    status:
      type: string
      description: Used to indicate the current lifecycle status of this digital identity (unknown, active, suspended, archived).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/status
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
      description: List of attachment associated with this digital identity. Could be use to link a cute cat or moose picture to a digital identity for example.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/attachment
    contactMedium:
      type: array
      items:
        type: object
        description: Indicates the contact medium that could be used to contact the party.
        required:
        - '@type'
        - id
        properties:
          id:
            type: string
            description: Identifier for this contact medium.
          contactType:
            type: string
            description: Type of the contact medium to qualifiy it like pro email / personal email. This is not used to define the contact medium used.
          preferred:
            type: boolean
            description: If true, indicates that is the preferred contact medium
          validFor:
            type: object
            description: The time period that the contact medium is valid for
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
      description: List of contact medium associated with the digital identity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/contactMedium
    credential:
      type: array
      items:
        type: object
        description: Credential is a class that allow to describe an authentification method.
        required:
        - id
        - '@type'
        properties:
          id:
            type: string
            description: an identifier for a credential/authentification method for this digital identity
          state:
            type: string
            description: Used to indicate the current lifecycle state of this credential (like active, inactive, expired).
          trustLevel:
            type: string
            description: A level of assurance associated with this credential - this could be used to limit/allow specific permission based on this trust level.
          contactMedium:
            type: array
            items:
              type: object
              description: Indicates the contact medium that could be used to contact the party.
              required:
              - '@type'
              - id
              properties:
                id:
                  type: string
                  description: Identifier for this contact medium.
                contactType:
                  type: string
                  description: Type of the contact medium to qualifiy it like pro email / personal email. This is not used to define the contact medium used.
                preferred:
                  type: boolean
                  description: If true, indicates that is the preferred contact medium
                validFor:
                  type: object
                  description: The time period that the contact medium is valid for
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
            description: List of contact medium associated with this credential/authentification method.
          validFor:
            type: object
            description: The period for which this digial identity is valid.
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
      description: A list of credential/authentification method that are used for this digital identity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/credential
    individualIdentified:
      type: object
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
      description: Individual identified by this digital identity. In this case the digitial identity is for all her/his role. It is recommended to not provide partyRoleIdentified if individualIdentified provided
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/individualIdentified
    partyRoleIdentified:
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
      description: Related Parties who are identified by this digital identity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/partyRoleIdentified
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
      description: Parties who have an interest in this digital identity (like the organization in charge of providing identity). This is NOT the party identified by this digital identity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/relatedParty
    resourceIdentified:
      type: string
      format: uri
      description: Resource identified by this digital identity. It is recommended to no provided individualIdentified or partyRoleIdentified if resourceIdentified provided. In TMF this is a ResourceRef object; here the NGSI-LD id of the referenced Resource entity (urn:ngsi-ld:Resource:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/resourceIdentified
    validFor:
      type: object
      description: The period for which this digial identity is valid.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/validFor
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
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''DigitalIdentity'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF720_DigitalIdentity/blob/v4.0.0/TMF720-DigitalIdentity-v4.0.0.swagger.json#/definitions/DigitalIdentity/properties/@type
  type: object
  description: DigitalIdentity is a class that allow to describe a digital identity for an individual or a resource or a specific party role. One of these three MUST be provided. If an individual is provided, this identity will be for all her/his partyRole. To avoid confusion it is recommended in this case to not provide partyRoleIdentified. (TM Forum TMF720 Digital Identity Management 4.0.0, Swagger definition DigitalIdentity; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/DigitalIdentity/schema.json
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

#### DigitalIdentity NGSI-v2 key-values Example

Here is an example of a DigitalIdentity in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DigitalIdentity:1d6eeb6e-0000-4000-8000-3fc172217249",
  "type": "DigitalIdentity",
  "tmfId": "1d6eeb6e-0000-4000-8000-3fc172217249",
  "tmfType": "DigitalIdentity",
  "creationDate": "2026-01-15T10:00:00Z",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "status": "example status",
  "resourceIdentified": "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF720 Digital Identity Management 4.0.0 Swagger schema (the specification has no example payload for DigitalIdentity); values are placeholders, not real data."
}
```

</details>

#### DigitalIdentity NGSI-v2 normalized Example

Here is an example of a DigitalIdentity in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DigitalIdentity:1d6eeb6e-0000-4000-8000-3fc172217249",
  "type": "DigitalIdentity",
  "tmfId": {
    "type": "Text",
    "value": "1d6eeb6e-0000-4000-8000-3fc172217249"
  },
  "tmfType": {
    "type": "Text",
    "value": "DigitalIdentity"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "status": {
    "type": "Text",
    "value": "example status"
  },
  "resourceIdentified": {
    "type": "URL",
    "value": "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF720 Digital Identity Management 4.0.0 Swagger schema (the specification has no example payload for DigitalIdentity); values are placeholders, not real data."
  }
}
```

</details>

#### DigitalIdentity NGSI-LD key-values Example

Here is an example of a DigitalIdentity in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DigitalIdentity:1d6eeb6e-0000-4000-8000-3fc172217249",
  "type": "DigitalIdentity",
  "tmfId": "1d6eeb6e-0000-4000-8000-3fc172217249",
  "tmfType": "DigitalIdentity",
  "creationDate": "2026-01-15T10:00:00Z",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "status": "example status",
  "resourceIdentified": "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF720 Digital Identity Management 4.0.0 Swagger schema (the specification has no example payload for DigitalIdentity); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/DigitalIdentity/context.jsonld"
  ]
}
```

</details>

#### DigitalIdentity NGSI-LD normalized Example

Here is an example of a DigitalIdentity in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DigitalIdentity:1d6eeb6e-0000-4000-8000-3fc172217249",
  "type": "DigitalIdentity",
  "tmfId": {
    "type": "Property",
    "value": "1d6eeb6e-0000-4000-8000-3fc172217249"
  },
  "tmfType": {
    "type": "Property",
    "value": "DigitalIdentity"
  },
  "creationDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "status": {
    "type": "Property",
    "value": "example status"
  },
  "resourceIdentified": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF720 Digital Identity Management 4.0.0 Swagger schema (the specification has no example payload for DigitalIdentity); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/DigitalIdentity/context.jsonld"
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

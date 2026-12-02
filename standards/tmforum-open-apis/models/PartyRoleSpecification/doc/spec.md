<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PartyRoleSpecification
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Party role specification. A party role specification gives additional details on the part played by a party in a given context. (TM Forum TMF669 Party Role Management 5.0.0, OpenAPI component PartyRoleSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PartyRoleSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PartyRoleSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PartyRoleSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyRoleSpecification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: Name given to the specification. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/name](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/name)
- `description[string]`: Description of the specification. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/description](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/description)
- `lastUpdate[date-time]`: Date and time of the last update of the specification. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/lastUpdate](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status of this catalog item. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/lifecycleStatus)
- `isBundle[boolean]`: isBundle determines whether specification represents a single specification (false), or a bundle of specifications (true). Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/isBundle](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/isBundle)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/validFor](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `version[string]`: specification version. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/version](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/version)
- `attachment[array]`: Attachments that may be of relevance to this specification, such as picture, document, media. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/attachment](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/attachment)
- `targetEntitySchema[object]`: The reference object to the schema and type of target entity which is described by a specification. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/targetEntitySchema](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/targetEntitySchema)
  - `@type[string]`: Class type of the target entity
  - `@schemaLocation[string]`: This field provides a link to the schema describing the target entity
- `specCharacteristic[array]`: List of characteristics that the entity can take. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/specCharacteristic](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/specCharacteristic)
- `relatedParty[array]`: Parties who manage or otherwise have an interest in this specification. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/relatedParty](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/relatedParty)
- `constraint[array]`: This is a list of constraint references applied to this specification. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/constraint](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/constraint)
- `entitySpecRelationship[array]`: Relationship to another specification. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/entitySpecRelationship](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/entitySpecRelationship)
- `agreementSpecification[array]`: Agreement specification reference. An AgreementSpecification represents a template of an agreement that can be used when establishing partnerships. In TMF this is an array of AgreementSpecificationRef objects; here the NGSI-LD ids of the referenced AgreementSpecification entities (urn:ngsi-ld:AgreementSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRoleSpecification/properties/agreementSpecification](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRoleSpecification/properties/agreementSpecification)
- `permissionSpecificationSet[array]`: A PermissionSpecificationSet defines a set of permissions that can be attached to a party role specification. The resulting permissions will then apply to all users that adopt this party role. In TMF this is an array of PermissionSpecificationSetRef objects; here the NGSI-LD ids of the referenced PermissionSpecificationSet entities (urn:ngsi-ld:PermissionSpecificationSet:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRoleSpecification/properties/permissionSpecificationSet](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRoleSpecification/properties/permissionSpecificationSet)
- `status[string]`: Used to track the lifecycle status of the partyRoleSpecification. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRoleSpecification/properties/status](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRoleSpecification/properties/status)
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
PartyRoleSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PartyRoleSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PartyRoleSpecification
      description: NGSI-LD Entity type. It must be equal to 'PartyRoleSpecification'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PartyRoleSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyRoleSpecification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      description: Name given to the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/name
    description:
      type: string
      description: Description of the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/description
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update of the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status of this catalog item
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/lifecycleStatus
    isBundle:
      type: boolean
      description: isBundle determines whether specification represents a single specification (false), or a bundle of specifications (true).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/isBundle
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/validFor
      properties:
        startDateTime:
          description: Start of the time period, using IETC-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
        endDateTime:
          description: End of the time period, using IETC-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
    version:
      type: string
      description: specification version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/version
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
              - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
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
      description: Attachments that may be of relevance to this specification, such as picture, document, media
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/attachment
    targetEntitySchema:
      type: object
      description: The reference object to the schema and type of target entity which is described by a specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/targetEntitySchema
      properties:
        '@type':
          type: string
          description: Class type of the target entity
        '@schemaLocation':
          type: string
          description: This field provides a link to the schema describing the target entity
    specCharacteristic:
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
              startDateTime:
                description: Start of the time period, using IETC-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
              endDateTime:
                description: End of the time period, using IETC-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
          minCardinality:
            type: integer
            description: The minimum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where zero is the value for the minCardinality.
          maxCardinality:
            type: integer
            description: The maximum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where five is the value for the maxCardinality.
          isUnique:
            type: boolean
            description: Specifies if the value of this characteristic is unique across all entities instantiated from the specification that uses this characteristc. For example, consider a ProductSpecification for a set-top box, with a CharacteristicSpecification cardID. Each set-top box must have a different value for cardID, so this isUnique attribute would be set to true for the characteristic.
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
                  description: Type of relationship such as aggregation, migration, substitution, dependency, exclusivity
                name:
                  type: string
                  description: Name of the target characteristic within the specification
                characteristicSpecificationId:
                  type: string
                  description: Unique identifier of the characteristic within the specification
                parentSpecificationHref:
                  type: string
                  format: uri
                  description: Hyperlink reference to the parent specification containing the target characteristic
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties: {}
                parentSpecificationId:
                  type: string
                  description: Unique identifier of the parent specification containing the target characteristic
            description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Specification Characteristics.
          characteristicValueSpecification:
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
              - valueType:
                  type: string
                  description: A kind of value that the characteristic value can take on, such as numeric, text and so forth
                isDefault:
                  type: boolean
                  description: If true, the Boolean Indicates if the value is the default value for a characteristic
                unitOfMeasure:
                  type: string
                  description: A length, surface, volume, dry measure, liquid measure, money, weight, time, and the like. In general, a determinate quantity or magnitude of the kind designated, taken as a standard of comparison for others of the same kind, in assigning to them numerical values, as 1 foot, 1 yard, 1 mile, 1 square foot.
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties: {}
                valueFrom:
                  type: integer
                  description: The low range value that a characteristic can take on
                valueTo:
                  type: integer
                  description: The upper range value that a characteristic can take on
                rangeInterval:
                  type: string
                  description: An indicator that specifies the inclusion or exclusion of the valueFrom and valueTo attributes. If applicable, possible values are open, closed, closedBottom and closedTop.
                regex:
                  type: string
                  description: A regular expression constraint for given value
            description: A CharacteristicValueSpecification object is used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a CharacteristicSpecification object. The values of the attributes in the CharacteristicValueSpecification object describe the values of the attributes that a corresponding Characteristic object can take on.
      description: List of characteristics that the entity can take
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/specCharacteristic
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
      description: Parties who manage or otherwise have an interest in this specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/relatedParty
    constraint:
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
        - version:
            type: string
            description: constraint version
      description: This is a list of constraint references applied to this specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/constraint
    entitySpecRelationship:
      type: array
      items:
        type: object
        description: A migration, substitution, dependency or exclusivity relationship between/among entity specifications.
        properties:
          href:
            type: string
          name:
            type: string
          role:
            type: string
            description: The association role for this entity specification
          validFor:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
            properties:
              startDateTime:
                description: Start of the time period, using IETC-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
              endDateTime:
                description: End of the time period, using IETC-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
          associationSpec:
            type: object
            description: reference to an AssociationSpecification object
            allOf:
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
          '@baseType':
            type: string
          '@schemaLocation':
            type: string
          relationshipType:
            type: string
            description: Type of relationship such as migration, substitution, dependency, exclusivity
      description: Relationship to another specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/entitySpecRelationship
    agreementSpecification:
      type: array
      items:
        type: string
        format: uri
      description: Agreement specification reference. An AgreementSpecification represents a template of an agreement that can be used when establishing partnerships. In TMF this is an array of AgreementSpecificationRef objects; here the NGSI-LD ids of the referenced AgreementSpecification entities (urn:ngsi-ld:AgreementSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRoleSpecification/properties/agreementSpecification
    permissionSpecificationSet:
      type: array
      items:
        type: string
        format: uri
      description: A PermissionSpecificationSet defines a set of permissions that can be attached to a party role specification. The resulting permissions will then apply to all users that adopt this party role. In TMF this is an array of PermissionSpecificationSetRef objects; here the NGSI-LD ids of the referenced PermissionSpecificationSet entities (urn:ngsi-ld:PermissionSpecificationSet:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRoleSpecification/properties/permissionSpecificationSet
    status:
      type: string
      description: Used to track the lifecycle status of the partyRoleSpecification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRoleSpecification/properties/status
  type: object
  description: Party role specification. A party role specification gives additional details on the part played by a party in a given context. (TM Forum TMF669 Party Role Management 5.0.0, OpenAPI component PartyRoleSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRoleSpecification/schema.json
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

#### PartyRoleSpecification NGSI-v2 key-values Example

Here is an example of a PartyRoleSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRoleSpecification:5713",
  "type": "PartyRoleSpecification",
  "tmfType": "PartyRoleSpecification",
  "tmfId": "5713",
  "name": "Catalog administration",
  "specCharacteristic": [
    {
      "@type": "CharacteristicSpecification",
      "name": "CatalogDomain",
      "valueType": "string",
      "characteristicValueSpecification": [
        {
          "@type": "StringCharacteristicValueSpecification",
          "value": "mobile catalog",
          "valueType": "string"
        },
        {
          "@type": "StringCharacteristicValueSpecification",
          "value": "internet/TV catalog",
          "valueType": "string"
        },
        {
          "@type": "StringCharacteristicValueSpecification",
          "value": "B2B catalog",
          "valueType": "string"
        }
      ]
    }
  ],
  "relatedParty": [
    {
      "@type": "RelatedPartyOrPartyRole",
      "role": "Rights&access manager",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https:/host:port/tmf-api/partyManagement/v4/individual/62ac-01fb",
        "id": "62ac-01fb",
        "@referredType": "Individual"
      }
    }
  ],
  "permissionSpecificationSet": [
    "urn:ngsi-ld:PermissionSpecificationSet:2473-dc10",
    "urn:ngsi-ld:PermissionSpecificationSet:920e-01df"
  ],
  "lifecycleStatus": "validationInProgress",
  "validFor": {
    "startDateTime": "2022-06-01T00:00:00.000Z"
  },
  "source": "Adapted from the example payload 'PartyRoleSpecification_retrieve_example_response' of the TMF669 Party Role Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### PartyRoleSpecification NGSI-v2 normalized Example

Here is an example of a PartyRoleSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRoleSpecification:5713",
  "type": "PartyRoleSpecification",
  "tmfType": {
    "type": "Text",
    "value": "PartyRoleSpecification"
  },
  "tmfId": {
    "type": "Text",
    "value": "5713"
  },
  "name": {
    "type": "Text",
    "value": "Catalog administration"
  },
  "specCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "CharacteristicSpecification",
        "name": "CatalogDomain",
        "valueType": "string",
        "characteristicValueSpecification": [
          {
            "@type": "StringCharacteristicValueSpecification",
            "value": "mobile catalog",
            "valueType": "string"
          },
          {
            "@type": "StringCharacteristicValueSpecification",
            "value": "internet/TV catalog",
            "valueType": "string"
          },
          {
            "@type": "StringCharacteristicValueSpecification",
            "value": "B2B catalog",
            "valueType": "string"
          }
        ]
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "RelatedPartyOrPartyRole",
        "role": "Rights&access manager",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https:/host:port/tmf-api/partyManagement/v4/individual/62ac-01fb",
          "id": "62ac-01fb",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "permissionSpecificationSet": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PermissionSpecificationSet:2473-dc10",
      "urn:ngsi-ld:PermissionSpecificationSet:920e-01df"
    ]
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "validationInProgress"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2022-06-01T00:00:00.000Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'PartyRoleSpecification_retrieve_example_response' of the TMF669 Party Role Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### PartyRoleSpecification NGSI-LD key-values Example

Here is an example of a PartyRoleSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRoleSpecification:5713",
  "type": "PartyRoleSpecification",
  "tmfType": "PartyRoleSpecification",
  "tmfId": "5713",
  "name": "Catalog administration",
  "specCharacteristic": [
    {
      "@type": "CharacteristicSpecification",
      "name": "CatalogDomain",
      "valueType": "string",
      "characteristicValueSpecification": [
        {
          "@type": "StringCharacteristicValueSpecification",
          "value": "mobile catalog",
          "valueType": "string"
        },
        {
          "@type": "StringCharacteristicValueSpecification",
          "value": "internet/TV catalog",
          "valueType": "string"
        },
        {
          "@type": "StringCharacteristicValueSpecification",
          "value": "B2B catalog",
          "valueType": "string"
        }
      ]
    }
  ],
  "relatedParty": [
    {
      "@type": "RelatedPartyOrPartyRole",
      "role": "Rights&access manager",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https:/host:port/tmf-api/partyManagement/v4/individual/62ac-01fb",
        "id": "62ac-01fb",
        "@referredType": "Individual"
      }
    }
  ],
  "permissionSpecificationSet": [
    "urn:ngsi-ld:PermissionSpecificationSet:2473-dc10",
    "urn:ngsi-ld:PermissionSpecificationSet:920e-01df"
  ],
  "lifecycleStatus": "validationInProgress",
  "validFor": {
    "startDateTime": "2022-06-01T00:00:00.000Z"
  },
  "source": "Adapted from the example payload 'PartyRoleSpecification_retrieve_example_response' of the TMF669 Party Role Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRoleSpecification/context.jsonld"
  ]
}
```

</details>

#### PartyRoleSpecification NGSI-LD normalized Example

Here is an example of a PartyRoleSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRoleSpecification:5713",
  "type": "PartyRoleSpecification",
  "tmfType": {
    "type": "Property",
    "value": "PartyRoleSpecification"
  },
  "tmfId": {
    "type": "Property",
    "value": "5713"
  },
  "name": {
    "type": "Property",
    "value": "Catalog administration"
  },
  "specCharacteristic": {
    "type": "Property",
    "value": [
      {
        "@type": "CharacteristicSpecification",
        "name": "CatalogDomain",
        "valueType": "string",
        "characteristicValueSpecification": [
          {
            "@type": "StringCharacteristicValueSpecification",
            "value": "mobile catalog",
            "valueType": "string"
          },
          {
            "@type": "StringCharacteristicValueSpecification",
            "value": "internet/TV catalog",
            "valueType": "string"
          },
          {
            "@type": "StringCharacteristicValueSpecification",
            "value": "B2B catalog",
            "valueType": "string"
          }
        ]
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "@type": "RelatedPartyOrPartyRole",
        "role": "Rights&access manager",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https:/host:port/tmf-api/partyManagement/v4/individual/62ac-01fb",
          "id": "62ac-01fb",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "permissionSpecificationSet": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PermissionSpecificationSet:2473-dc10",
      "urn:ngsi-ld:PermissionSpecificationSet:920e-01df"
    ]
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "validationInProgress"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2022-06-01T00:00:00.000Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'PartyRoleSpecification_retrieve_example_response' of the TMF669 Party Role Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRoleSpecification/context.jsonld"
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

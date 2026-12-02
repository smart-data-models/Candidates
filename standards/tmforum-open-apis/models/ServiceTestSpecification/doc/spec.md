<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ServiceTestSpecification
================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The service test specification describes the service test in terms of parameters to be configured and measures to be taken. (TM Forum TMF653 Service Test Management 5.0.0, OpenAPI component ServiceTestSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ServiceTestSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ServiceTestSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ServiceTestSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceTestSpecification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: Name given to the specification. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/name](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/name)
- `description[string]`: Description of a service test specification. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTestSpecification/properties/description](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTestSpecification/properties/description)
- `lastUpdate[date-time]`: Date and time of the last update of the specification. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/lastUpdate](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status of this catalog item. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/lifecycleStatus)
- `isBundle[boolean]`: isBundle determines whether specification represents a single specification (false), or a bundle of specifications (true). Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/isBundle](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/isBundle)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/validFor](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETF-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETF-RFC-3339 format
- `version[string]`: specification version. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/version](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/version)
- `attachment[array]`: Attachments that may be of relevance to this specification, such as picture, document, media. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/attachment](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/attachment)
- `targetEntitySchema[object]`: The reference object to the schema and type of target entity which is described by a specification. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/targetEntitySchema](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/targetEntitySchema)
  - `@type[string]`: Class type of the target entity
  - `@schemaLocation[string]`: This field provides a link to the schema describing the target entity
- `specCharacteristic[array]`: List of characteristics that the entity can take. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/specCharacteristic](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/specCharacteristic)
- `relatedParty[array]`: Parties who manage or otherwise have an interest in this specification. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/relatedParty](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/relatedParty)
- `constraint[array]`: This is a list of constraint references applied to this specification. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/constraint](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/constraint)
- `entitySpecRelationship[array]`: Relationship to another specification. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/entitySpecRelationship](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/entitySpecRelationship)
- `testMeasureDefinition[array]`: A list of definitions for the measurements for the test defined by this specification. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTestSpecification/properties/testMeasureDefinition](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTestSpecification/properties/testMeasureDefinition)
- `serviceTestSpecificationRelationship[array]`: A list of service test specifications related to this specification e.g. dependency, substitution. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTestSpecification/properties/serviceTestSpecificationRelationship](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTestSpecification/properties/serviceTestSpecificationRelationship)
- `relatedServiceSpecification[array]`: The related service specification may relate to more than one service specification. In TMF this is an array of ServiceSpecificationRef objects; here the NGSI-LD ids of the referenced ServiceSpecification entities (urn:ngsi-ld:ServiceSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTestSpecification/properties/relatedServiceSpecification](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTestSpecification/properties/relatedServiceSpecification)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `name`
- `relatedServiceSpecification`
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
ServiceTestSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ServiceTestSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ServiceTestSpecification
      description: NGSI-LD Entity type. It must be equal to 'ServiceTestSpecification'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ServiceTestSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceTestSpecification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      description: Name given to the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/name
    description:
      type: string
      description: Description of a service test specification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTestSpecification/properties/description
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update of the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status of this catalog item
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/lifecycleStatus
    isBundle:
      type: boolean
      description: isBundle determines whether specification represents a single specification (false), or a bundle of specifications (true).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/isBundle
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/validFor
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
      description: specification version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/version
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
      description: Attachments that may be of relevance to this specification, such as picture, document, media
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/attachment
    targetEntitySchema:
      type: object
      description: The reference object to the schema and type of target entity which is described by a specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/targetEntitySchema
      properties:
        '@type':
          type: string
          description: Class type of the target entity
        '@schemaLocation':
          type: string
          description: This field provides a link to the schema describing the target entity
      required:
      - '@type'
      - '@schemaLocation'
    specCharacteristic:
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
              description: 'specification of a value (number or text or an object) that can be assigned to a Characteristic. This is an abstract base class, the actual value is in one of the strongly-typed subclasses : BooleanArrayCharacteristicValueSpecification, BooleanCharacteristicValueSpecification, FloatArrayCharacteristicValueSpecification, FloatCharacteristicValueSpecification, IntegerArrayCharacteristicValueSpecification, IntegerCharacteristicValueSpecification, MapArrayCharacteristicValueSpecification, MapCharacteristicValueSpecification, NumberArrayCharacteristicValueSpecification, NumberCharacteristicValueSpecification, ObjectArrayCharacteristicValueSpecification, ObjectCharacteristicValueSpecification, StringArrayCharacteristicValueSpecification, StringCharacteristicValueSpecification...'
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
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/specCharacteristic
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
      description: Parties who manage or otherwise have an interest in this specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/relatedParty
    constraint:
      type: array
      items:
        description: Constraint reference. The Constraint resource represents a policy/rule applied to an entity or entity spec.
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
        - version:
            type: string
            description: constraint version
      description: This is a list of constraint references applied to this specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/constraint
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
          associationSpec:
            type: object
            description: reference to an AssociationSpecification object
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
          '@baseType':
            type: string
          '@schemaLocation':
            type: string
          relationshipType:
            type: string
            description: Type of relationship such as migration, substitution, dependency, exclusivity
        required:
        - role
        - relationshipType
        - validFor
        - associationSpec
      description: Relationship to another specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/EntitySpecification/properties/entitySpecRelationship
    testMeasureDefinition:
      type: array
      items:
        description: A TestMeasureDefinition specifies a measure of a specific aspect of a product, service, or resource test, such as lost packets or connectivity status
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
            description: a local unique identifier within an array of test measure definitions, referenced once from a testMeasure instance per serviceTest in run time
          captureFrequency:
            type: string
            description: 'The frequency of capture for the metric. Note: This may be replaced by a set of entities similar to the Performance Monitoring'
          captureMethod:
            type: string
            description: 'The method used to capture the Metric. Note: This may be replaced by a set of entities similar to the Performance Monitoring'
          capturePeriod:
            type: object
            description: A time interval in a given unit of time
            properties:
              amount:
                type: integer
                description: Time interval (number of seconds, minutes, hours, etc.)
              units:
                type: string
                description: Unit of time (seconds, minutes, hours, etc.)
          metricDescription:
            type: string
            description: Brief description of the metric
          metricUri:
            type: string
            description: Hyperlink to access a metric for detail information
          metricName:
            type: string
            description: The name of a metric that in the test measure
          name:
            type: string
            description: The name of the TestMeasureDefinition
          unitOfMeasure:
            type: string
            description: A unit of measurement supported by standards organisations like ISO
          validFor:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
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
          specCharacteristic:
            type: array
            description: List of characteristics that the testMeasureDefinition can take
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
                  properties: {}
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
                  items: {}
                  description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Specification Characteristics.
                characteristicValueSpecification:
                  type: array
                  items: {}
                  description: A CharacteristicValueSpecification object is used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a CharacteristicSpecification object. The values of the attributes in the CharacteristicValueSpecification object describe the values of the attributes that a corresponding Characteristic object can take on.
          thresholdRule:
            type: array
            description: The rule(s) associated with the measure threshold
            items:
              description: A MetricDefMeasureThresholdRule is a rule that defines the condition (raise or clear) to achieve to apply consequences when a threshold is crossed or ceased to be crossed. It also defines the severity of the raise or clear of the threshold.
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
              - conformanceComparatorLower:
                  type: string
                  description: An operator that when applied on a value specifies whether a threshold is crossed or ceased to be crossed. This operator is used to Service Test Management API REST Specification compare with the conformanceTargetLower if used.
                conformanceComparatorUpper:
                  type: string
                  description: An operator that when applied on a value specifies whether a threshold is crossed or ceased to be crossed. This operator is used to compare with the conformanceTargetUpper if used.
                conformanceComparatorExact:
                  type: boolean
                  description: An operator that when applied on a value specifies whether the value is the same or not. This operator is used to compare with the conformanceTargetExact if used.
                conformanceTargetExact:
                  type: string
                  description: To cater for values that are not numerical test metrics (e.g. a DSL line can be Synchronised or Unsynchronised. If the latter, the test should result in a rule violation). The allowed value can contain a REGEX expression.
                conformanceTargetLower:
                  type: string
                  description: Caters for non numerical test metrics. A value used to determine if the threshold is crossed or ceases to be crossed. It represents the lower limit. The value should be less than the conformanceTargetUpper if used. The conformance comparators should also be logically defined so as to not lead to a logically impossible condition.
                conformanceTargetUpper:
                  type: string
                  description: Caters for non numerical test metrics. A value used to determine if the threshold is crossed or ceases to be crossed. It represents the Upper limit. The value should be greater than the conformanceTargetLower if used. The conformance comparators should also be logically defined so as to not lead to a logically impossible condition.
                consequence:
                  type: array
                  description: A list of consequences (actions, notifications) that will arise if the threshold is crossed
                  items: {}
                description:
                  type: string
                  description: Description for the MetricDefMeasureThresholdRule .
                name:
                  type: string
                  description: Name for the MetricDefMeasureThresholdRule .
                numberOfAllowedCrossing:
                  type: integer
                  description: The number of allowed crossing occurrences in reference to the tolerancePeriod without a consequence being initiated.
                thresholdRuleSeverity:
                  type: string
                  description: A threshold can be generated in different severity levels. A crossing for each level may require a different condition and possibly trigger a different consequence.
                tolerancePeriod:
                  type: object
                  description: A time interval in a given unit of time
                  properties: {}
      description: A list of definitions for the measurements for the test defined by this specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTestSpecification/properties/testMeasureDefinition
    serviceTestSpecificationRelationship:
      type: array
      items:
        description: A substitution, dependency or exclusivity relationship between or among service specifications.
        allOf:
        - description: reference to an EntitySpecification object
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
          - version:
              type: string
              description: EntitySpecification version
        - role:
            type: string
            description: The association role for this service test specification
          validFor:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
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
          relationshipType:
            type: string
            description: Type of relationship such as substitution, dependency, exclusivity
      description: A list of service test specifications related to this specification e.g. dependency, substitution
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTestSpecification/properties/serviceTestSpecificationRelationship
    relatedServiceSpecification:
      type: array
      items:
        type: string
        format: uri
      description: The related service specification may relate to more than one service specification. In TMF this is an array of ServiceSpecificationRef objects; here the NGSI-LD ids of the referenced ServiceSpecification entities (urn:ngsi-ld:ServiceSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTestSpecification/properties/relatedServiceSpecification
  type: object
  description: The service test specification describes the service test in terms of parameters to be configured and measures to be taken. (TM Forum TMF653 Service Test Management 5.0.0, OpenAPI component ServiceTestSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  - name
  - relatedServiceSpecification
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceTestSpecification/schema.json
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

#### ServiceTestSpecification NGSI-v2 key-values Example

Here is an example of a ServiceTestSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceTestSpecification:12",
  "type": "ServiceTestSpecification",
  "tmfId": "12",
  "version": "1.0",
  "lifecycleStatus": "active",
  "name": "Fixed Broadband service test",
  "description": "Service Test Specification for Fixed Broadband service",
  "validFor": {
    "startDateTime": "2016-03-02T23:59:59.00Z",
    "endDateTime": "2020-03-02T23:59:59.00Z"
  },
  "testMeasureDefinition": [
    {
      "@type": "TestMeasureDefinition",
      "id": "10",
      "captureFrequency": "once",
      "captureMethod": "automatic capture by instrument",
      "capturePeriod": {
        "amount": 15,
        "units": "seconds"
      },
      "metricDescription": "This is the flow speed in a service",
      "metricUri": "https://mycsp.com:8080/metricRepository/metric/21",
      "metricName": "Flow speed",
      "name": "Definition of Flow speed",
      "unitOfMeasure": "bits per second",
      "valueType": "number",
      "specCharacteristic": [
        {
          "name": "metricValue",
          "description": "This characteristic describes the flow speed metric value",
          "valueType": "number",
          "@type": "CharacteristicSpecification",
          "configurable": false,
          "validFor": {
            "startDateTime": "2016-03-02T23:59:59.00Z",
            "endDateTime": "2020-03-02T23:59:59.00Z"
          },
          "minCardinality": 0,
          "maxCardinality": 1,
          "isUnique": true,
          "extensible": false,
          "characteristicValueSpecification": [
            {
              "valueType": "number",
              "@type": "NumberCharacteristicValueSpecification",
              "unitOfMeasure": "bits per second",
              "validFor": {
                "startDateTime": "2016-03-02T23:59:59.00Z",
                "endDateTime": "2020-03-02T23:59:59.00Z"
              }
            }
          ]
        }
      ],
      "thresholdRule": [
        {
          "@type": "MetricDefMeasureThresholdRule",
          "conformanceTargetUpper": "2500",
          "conformanceComparatorUpper": "greater than ",
          "description": "This speed is greater than the target upper",
          "name": "tooMuchTraffic",
          "numberOfAllowedCrossing": 0,
          "thresholdRuleSeverity": "1",
          "tolerancePeriod": {
            "amount": 15,
            "units": "minutes"
          },
          "consequence": [
            {
              "@type": "MetricDefMeasureConsequence",
              "prescribeAction": "sendWarning",
              "description": "send a warning to the system",
              "name": "sendWarning",
              "repeatAction": false,
              "validFor": {
                "startDateTime": "2016-03-02T23:59:59.00Z",
                "endDateTime": "2020-03-02T23:59:59.00Z"
              }
            },
            {
              "@type": "MetricDefMeasureConsequence",
              "prescribeAction": "generateReport",
              "description": "generate a warning report ",
              "name": "generateReport",
              "repeatAction": false,
              "validFor": {
                "startDateTime": "2016-03-02T23:59:59.00Z",
                "endDateTime": "2020-03-02T23:59:59.00Z"
              }
            }
          ]
        }
      ]
    }
  ],
  "specCharacteristic": [
    {
      "name": "restart",
      "description": "This characteristic describes if restart of the service is required",
      "@type": "CharacteristicSpecification",
      "valueType": "Boolean",
      "configurable": true,
      "validFor": {
        "startDateTime": "2016-03-02T23:59:59.00Z",
        "endDateTime": "2020-03-02T23:59:59.00Z"
      },
      "minCardinality": 0,
      "maxCardinality": 1,
      "isUnique": true,
      "extensible": false,
      "characteristicValueSpecification": [
        {
          "valueType": "Boolean",
          "@type": "BooleanCharacteristicValueSpecification",
          "isDefault": false,
          "value": true,
          "validFor": {
            "startDateTime": "2016-03-02T23:59:59.00Z",
            "endDateTime": "2020-03-02T23:59:59.00Z"
          }
        }
      ]
    }
  ],
  "relatedParty": [
    {
      "role": "testSupervisor",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "9866",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/Individual/9866",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "serviceTestSpecificationRelationship": [
    {
      "@type": "ServiceTestSpecificationRelationship",
      "@referredType": "ServiceTestSpecification",
      "id": "13",
      "href": "https://mycsp.com:8080/tmf-api/serviceTestManagement/v5/serviceTestSpecification/13",
      "relationshipType": "dependency"
    }
  ],
  "relatedServiceSpecification": [
    "urn:ngsi-ld:ServiceSpecification:31"
  ],
  "tmfBaseType": "ServiceTestSpecification",
  "tmfType": "ServiceTestSpecification",
  "source": "Adapted from the example payload 'ServiceTestSpecification_retrieve_example_response' of the TMF653 Service Test Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ServiceTestSpecification NGSI-v2 normalized Example

Here is an example of a ServiceTestSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceTestSpecification:12",
  "type": "ServiceTestSpecification",
  "tmfId": {
    "type": "Text",
    "value": "12"
  },
  "version": {
    "type": "Text",
    "value": "1.0"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "active"
  },
  "name": {
    "type": "Text",
    "value": "Fixed Broadband service test"
  },
  "description": {
    "type": "Text",
    "value": "Service Test Specification for Fixed Broadband service"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2016-03-02T23:59:59.00Z",
      "endDateTime": "2020-03-02T23:59:59.00Z"
    }
  },
  "testMeasureDefinition": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "TestMeasureDefinition",
        "id": "10",
        "captureFrequency": "once",
        "captureMethod": "automatic capture by instrument",
        "capturePeriod": {
          "amount": 15,
          "units": "seconds"
        },
        "metricDescription": "This is the flow speed in a service",
        "metricUri": "https://mycsp.com:8080/metricRepository/metric/21",
        "metricName": "Flow speed",
        "name": "Definition of Flow speed",
        "unitOfMeasure": "bits per second",
        "valueType": "number",
        "specCharacteristic": [
          {
            "name": "metricValue",
            "description": "This characteristic describes the flow speed metric value",
            "valueType": "number",
            "@type": "CharacteristicSpecification",
            "configurable": false,
            "validFor": {
              "startDateTime": "2016-03-02T23:59:59.00Z",
              "endDateTime": "2020-03-02T23:59:59.00Z"
            },
            "minCardinality": 0,
            "maxCardinality": 1,
            "isUnique": true,
            "extensible": false,
            "characteristicValueSpecification": [
              {
                "valueType": "number",
                "@type": "NumberCharacteristicValueSpecification",
                "unitOfMeasure": "bits per second",
                "validFor": {
                  "startDateTime": "2016-03-02T23:59:59.00Z",
                  "endDateTime": "2020-03-02T23:59:59.00Z"
                }
              }
            ]
          }
        ],
        "thresholdRule": [
          {
            "@type": "MetricDefMeasureThresholdRule",
            "conformanceTargetUpper": "2500",
            "conformanceComparatorUpper": "greater than ",
            "description": "This speed is greater than the target upper",
            "name": "tooMuchTraffic",
            "numberOfAllowedCrossing": 0,
            "thresholdRuleSeverity": "1",
            "tolerancePeriod": {
              "amount": 15,
              "units": "minutes"
            },
            "consequence": [
              {
                "@type": "MetricDefMeasureConsequence",
                "prescribeAction": "sendWarning",
                "description": "send a warning to the system",
                "name": "sendWarning",
                "repeatAction": false,
                "validFor": {
                  "startDateTime": "2016-03-02T23:59:59.00Z",
                  "endDateTime": "2020-03-02T23:59:59.00Z"
                }
              },
              {
                "@type": "MetricDefMeasureConsequence",
                "prescribeAction": "generateReport",
                "description": "generate a warning report ",
                "name": "generateReport",
                "repeatAction": false,
                "validFor": {
                  "startDateTime": "2016-03-02T23:59:59.00Z",
                  "endDateTime": "2020-03-02T23:59:59.00Z"
                }
              }
            ]
          }
        ]
      }
    ]
  },
  "specCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "restart",
        "description": "This characteristic describes if restart of the service is required",
        "@type": "CharacteristicSpecification",
        "valueType": "Boolean",
        "configurable": true,
        "validFor": {
          "startDateTime": "2016-03-02T23:59:59.00Z",
          "endDateTime": "2020-03-02T23:59:59.00Z"
        },
        "minCardinality": 0,
        "maxCardinality": 1,
        "isUnique": true,
        "extensible": false,
        "characteristicValueSpecification": [
          {
            "valueType": "Boolean",
            "@type": "BooleanCharacteristicValueSpecification",
            "isDefault": false,
            "value": true,
            "validFor": {
              "startDateTime": "2016-03-02T23:59:59.00Z",
              "endDateTime": "2020-03-02T23:59:59.00Z"
            }
          }
        ]
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "testSupervisor",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "9866",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/Individual/9866",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "serviceTestSpecificationRelationship": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "ServiceTestSpecificationRelationship",
        "@referredType": "ServiceTestSpecification",
        "id": "13",
        "href": "https://mycsp.com:8080/tmf-api/serviceTestManagement/v5/serviceTestSpecification/13",
        "relationshipType": "dependency"
      }
    ]
  },
  "relatedServiceSpecification": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ServiceSpecification:31"
    ]
  },
  "tmfBaseType": {
    "type": "Text",
    "value": "ServiceTestSpecification"
  },
  "tmfType": {
    "type": "Text",
    "value": "ServiceTestSpecification"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'ServiceTestSpecification_retrieve_example_response' of the TMF653 Service Test Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ServiceTestSpecification NGSI-LD key-values Example

Here is an example of a ServiceTestSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceTestSpecification:12",
  "type": "ServiceTestSpecification",
  "tmfId": "12",
  "version": "1.0",
  "lifecycleStatus": "active",
  "name": "Fixed Broadband service test",
  "description": "Service Test Specification for Fixed Broadband service",
  "validFor": {
    "startDateTime": "2016-03-02T23:59:59.00Z",
    "endDateTime": "2020-03-02T23:59:59.00Z"
  },
  "testMeasureDefinition": [
    {
      "@type": "TestMeasureDefinition",
      "id": "10",
      "captureFrequency": "once",
      "captureMethod": "automatic capture by instrument",
      "capturePeriod": {
        "amount": 15,
        "units": "seconds"
      },
      "metricDescription": "This is the flow speed in a service",
      "metricUri": "https://mycsp.com:8080/metricRepository/metric/21",
      "metricName": "Flow speed",
      "name": "Definition of Flow speed",
      "unitOfMeasure": "bits per second",
      "valueType": "number",
      "specCharacteristic": [
        {
          "name": "metricValue",
          "description": "This characteristic describes the flow speed metric value",
          "valueType": "number",
          "@type": "CharacteristicSpecification",
          "configurable": false,
          "validFor": {
            "startDateTime": "2016-03-02T23:59:59.00Z",
            "endDateTime": "2020-03-02T23:59:59.00Z"
          },
          "minCardinality": 0,
          "maxCardinality": 1,
          "isUnique": true,
          "extensible": false,
          "characteristicValueSpecification": [
            {
              "valueType": "number",
              "@type": "NumberCharacteristicValueSpecification",
              "unitOfMeasure": "bits per second",
              "validFor": {
                "startDateTime": "2016-03-02T23:59:59.00Z",
                "endDateTime": "2020-03-02T23:59:59.00Z"
              }
            }
          ]
        }
      ],
      "thresholdRule": [
        {
          "@type": "MetricDefMeasureThresholdRule",
          "conformanceTargetUpper": "2500",
          "conformanceComparatorUpper": "greater than ",
          "description": "This speed is greater than the target upper",
          "name": "tooMuchTraffic",
          "numberOfAllowedCrossing": 0,
          "thresholdRuleSeverity": "1",
          "tolerancePeriod": {
            "amount": 15,
            "units": "minutes"
          },
          "consequence": [
            {
              "@type": "MetricDefMeasureConsequence",
              "prescribeAction": "sendWarning",
              "description": "send a warning to the system",
              "name": "sendWarning",
              "repeatAction": false,
              "validFor": {
                "startDateTime": "2016-03-02T23:59:59.00Z",
                "endDateTime": "2020-03-02T23:59:59.00Z"
              }
            },
            {
              "@type": "MetricDefMeasureConsequence",
              "prescribeAction": "generateReport",
              "description": "generate a warning report ",
              "name": "generateReport",
              "repeatAction": false,
              "validFor": {
                "startDateTime": "2016-03-02T23:59:59.00Z",
                "endDateTime": "2020-03-02T23:59:59.00Z"
              }
            }
          ]
        }
      ]
    }
  ],
  "specCharacteristic": [
    {
      "name": "restart",
      "description": "This characteristic describes if restart of the service is required",
      "@type": "CharacteristicSpecification",
      "valueType": "Boolean",
      "configurable": true,
      "validFor": {
        "startDateTime": "2016-03-02T23:59:59.00Z",
        "endDateTime": "2020-03-02T23:59:59.00Z"
      },
      "minCardinality": 0,
      "maxCardinality": 1,
      "isUnique": true,
      "extensible": false,
      "characteristicValueSpecification": [
        {
          "valueType": "Boolean",
          "@type": "BooleanCharacteristicValueSpecification",
          "isDefault": false,
          "value": true,
          "validFor": {
            "startDateTime": "2016-03-02T23:59:59.00Z",
            "endDateTime": "2020-03-02T23:59:59.00Z"
          }
        }
      ]
    }
  ],
  "relatedParty": [
    {
      "role": "testSupervisor",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "9866",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/Individual/9866",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "serviceTestSpecificationRelationship": [
    {
      "@type": "ServiceTestSpecificationRelationship",
      "@referredType": "ServiceTestSpecification",
      "id": "13",
      "href": "https://mycsp.com:8080/tmf-api/serviceTestManagement/v5/serviceTestSpecification/13",
      "relationshipType": "dependency"
    }
  ],
  "relatedServiceSpecification": [
    "urn:ngsi-ld:ServiceSpecification:31"
  ],
  "tmfBaseType": "ServiceTestSpecification",
  "tmfType": "ServiceTestSpecification",
  "source": "Adapted from the example payload 'ServiceTestSpecification_retrieve_example_response' of the TMF653 Service Test Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceTestSpecification/context.jsonld"
  ]
}
```

</details>

#### ServiceTestSpecification NGSI-LD normalized Example

Here is an example of a ServiceTestSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceTestSpecification:12",
  "type": "ServiceTestSpecification",
  "tmfId": {
    "type": "Property",
    "value": "12"
  },
  "version": {
    "type": "Property",
    "value": "1.0"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "active"
  },
  "name": {
    "type": "Property",
    "value": "Fixed Broadband service test"
  },
  "description": {
    "type": "Property",
    "value": "Service Test Specification for Fixed Broadband service"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2016-03-02T23:59:59.00Z",
      "endDateTime": "2020-03-02T23:59:59.00Z"
    }
  },
  "testMeasureDefinition": {
    "type": "Property",
    "value": [
      {
        "@type": "TestMeasureDefinition",
        "id": "10",
        "captureFrequency": "once",
        "captureMethod": "automatic capture by instrument",
        "capturePeriod": {
          "amount": 15,
          "units": "seconds"
        },
        "metricDescription": "This is the flow speed in a service",
        "metricUri": "https://mycsp.com:8080/metricRepository/metric/21",
        "metricName": "Flow speed",
        "name": "Definition of Flow speed",
        "unitOfMeasure": "bits per second",
        "valueType": "number",
        "specCharacteristic": [
          {
            "name": "metricValue",
            "description": "This characteristic describes the flow speed metric value",
            "valueType": "number",
            "@type": "CharacteristicSpecification",
            "configurable": false,
            "validFor": {
              "startDateTime": "2016-03-02T23:59:59.00Z",
              "endDateTime": "2020-03-02T23:59:59.00Z"
            },
            "minCardinality": 0,
            "maxCardinality": 1,
            "isUnique": true,
            "extensible": false,
            "characteristicValueSpecification": [
              {
                "valueType": "number",
                "@type": "NumberCharacteristicValueSpecification",
                "unitOfMeasure": "bits per second",
                "validFor": {
                  "startDateTime": "2016-03-02T23:59:59.00Z",
                  "endDateTime": "2020-03-02T23:59:59.00Z"
                }
              }
            ]
          }
        ],
        "thresholdRule": [
          {
            "@type": "MetricDefMeasureThresholdRule",
            "conformanceTargetUpper": "2500",
            "conformanceComparatorUpper": "greater than ",
            "description": "This speed is greater than the target upper",
            "name": "tooMuchTraffic",
            "numberOfAllowedCrossing": 0,
            "thresholdRuleSeverity": "1",
            "tolerancePeriod": {
              "amount": 15,
              "units": "minutes"
            },
            "consequence": [
              {
                "@type": "MetricDefMeasureConsequence",
                "prescribeAction": "sendWarning",
                "description": "send a warning to the system",
                "name": "sendWarning",
                "repeatAction": false,
                "validFor": {
                  "startDateTime": "2016-03-02T23:59:59.00Z",
                  "endDateTime": "2020-03-02T23:59:59.00Z"
                }
              },
              {
                "@type": "MetricDefMeasureConsequence",
                "prescribeAction": "generateReport",
                "description": "generate a warning report ",
                "name": "generateReport",
                "repeatAction": false,
                "validFor": {
                  "startDateTime": "2016-03-02T23:59:59.00Z",
                  "endDateTime": "2020-03-02T23:59:59.00Z"
                }
              }
            ]
          }
        ]
      }
    ]
  },
  "specCharacteristic": {
    "type": "Property",
    "value": [
      {
        "name": "restart",
        "description": "This characteristic describes if restart of the service is required",
        "@type": "CharacteristicSpecification",
        "valueType": "Boolean",
        "configurable": true,
        "validFor": {
          "startDateTime": "2016-03-02T23:59:59.00Z",
          "endDateTime": "2020-03-02T23:59:59.00Z"
        },
        "minCardinality": 0,
        "maxCardinality": 1,
        "isUnique": true,
        "extensible": false,
        "characteristicValueSpecification": [
          {
            "valueType": "Boolean",
            "@type": "BooleanCharacteristicValueSpecification",
            "isDefault": false,
            "value": true,
            "validFor": {
              "startDateTime": "2016-03-02T23:59:59.00Z",
              "endDateTime": "2020-03-02T23:59:59.00Z"
            }
          }
        ]
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "testSupervisor",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "9866",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/Individual/9866",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "serviceTestSpecificationRelationship": {
    "type": "Property",
    "value": [
      {
        "@type": "ServiceTestSpecificationRelationship",
        "@referredType": "ServiceTestSpecification",
        "id": "13",
        "href": "https://mycsp.com:8080/tmf-api/serviceTestManagement/v5/serviceTestSpecification/13",
        "relationshipType": "dependency"
      }
    ]
  },
  "relatedServiceSpecification": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ServiceSpecification:31"
    ]
  },
  "tmfBaseType": {
    "type": "Property",
    "value": "ServiceTestSpecification"
  },
  "tmfType": {
    "type": "Property",
    "value": "ServiceTestSpecification"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'ServiceTestSpecification_retrieve_example_response' of the TMF653 Service Test Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceTestSpecification/context.jsonld"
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

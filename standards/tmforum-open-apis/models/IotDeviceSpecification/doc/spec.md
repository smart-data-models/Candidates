<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: IotDeviceSpecification
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **#TODO (TM Forum TMF908 IoT Device Management 4.0.0, Swagger definition IotDeviceSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:IotDeviceSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'IotDeviceSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:IotDeviceSpecification:&lt;tmfId&gt;. Unique identifier of the service specification. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/id](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/id)
- `href[string]`: Reference of the service specification. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/href](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/href)
- `description[string]`: A narrative that explains in detail what the service specification is. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/description](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/description)
- `isBundle[boolean]`: isBundle determines whether a ServiceSpecification represents a single ServiceSpecification (false), or a bundle of ServiceSpecification (true). Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/isBundle](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/isBundle)
- `lastUpdate[date-time]`: Date and time of the last update of the service specification. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/lastUpdate](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status of the service specification. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/lifecycleStatus)
- `name[string]`: Name of the service specification. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/name](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/name)
- `version[string]`: Service specification version. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/version](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/version)
- `attachment[array]`: A list of attachments (Attachment [*]). Complements the description of the specification through video, pictures. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/attachment](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/attachment)
- `relatedParty[array]`: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/relatedParty](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/relatedParty)
- `resourceSpecCharacteristic[array]`: A list of service spec characteristics (ServiceSpecCharacteristic [*]). This class represents the key features of this service specification. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/resourceSpecCharacteristic](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/resourceSpecCharacteristic)
- `resourceSpecRelationship[array]`: A list of resource specifications related to this specification, e.g. migration, substitution, dependency or exclusivity relationship. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/resourceSpecRelationship](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/resourceSpecRelationship)
- `resourceSpecification[array]`: A list of resource specification references (ResourceSpecificationRef [*]). The ResourceSpecification is required for a service specification with type ResourceFacingServiceSpecification (RFSS). In TMF this is an array of ResourceSpecificationRef objects; here the NGSI-LD ids of the referenced ResourceSpecification entities (urn:ngsi-ld:ResourceSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/resourceSpecification](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/resourceSpecification)
- `targetServiceSchema[object]`: A target service schema reference (TargetServiceSchemaRef). The reference object to the schema and type of target service which is described by service specification. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/targetServiceSchema](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/targetServiceSchema)
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[string]`: This field provides a link to the schema describing the target service
  - `@type[string]`: Class type of the target service
- `validFor[object]`: The period for which the service specification is valid. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/validFor](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/@baseType](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/@schemaLocation](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'IotDeviceSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/@type](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/@type)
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
IotDeviceSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:IotDeviceSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - IotDeviceSpecification
      description: NGSI-LD Entity type. It must be equal to 'IotDeviceSpecification'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:IotDeviceSpecification:<tmfId>. Unique identifier of the service specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/id
    href:
      type: string
      description: Reference of the service specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/href
    description:
      type: string
      description: A narrative that explains in detail what the service specification is
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/description
    isBundle:
      type: boolean
      description: isBundle determines whether a ServiceSpecification represents a single ServiceSpecification (false), or a bundle of ServiceSpecification (true).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/isBundle
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update of the service specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status of the service specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/lifecycleStatus
    name:
      type: string
      description: Name of the service specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/name
    version:
      type: string
      description: Service specification version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/version
    attachment:
      type: array
      items:
        type: object
        description: Attachment reference. An attachment complements the description of an element (for instance a product) through video, pictures
        properties:
          id:
            type: string
            description: Unique-Identifier for this attachment
          href:
            type: string
            description: URL serving as reference for the attachment resource
          description:
            type: string
            description: A narrative text describing the content of the attachment
          name:
            type: string
            description: Name of the related entity.
          url:
            type: string
            description: Link to the attachment media/content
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
      description: A list of attachments (Attachment [*]). Complements the description of the specification through video, pictures...
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/attachment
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
      description: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/relatedParty
    resourceSpecCharacteristic:
      type: array
      items:
        type: object
        description: This class represents the key features of this service specification. For example, bandwidth is a characteristic of many different types of services; if bandwidth is a relevant characteristic (e.g., from the point-of-view of a Customer obtaining this Service via a Product) then bandwidth would be a ServiceSpecCharacteristic for that particular Service.
        properties:
          configurable:
            type: boolean
            description: If true, the Boolean indicates that the serviceSpecCharacteristic is configurable
          description:
            type: string
            description: A narrative that explains in detail what the serviceSpecCharacteristic is
          extensible:
            type: boolean
            description: An indicator that specifies that the values for the characteristic can be extended by adding new values when instantiating a characteristic for an Entity.
          isUnique:
            type: boolean
            description: An indicator that specifies if a value is unique for the specification. Possible values are; unique while value is in effect and unique whether value is in effect or not
          maxCardinality:
            type: integer
            description: The maximum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where five is the value for the maxCardinality.
          minCardinality:
            type: integer
            description: The minimum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where zero is the value for the minCardinality.
          name:
            type: string
            description: A word, term, or phrase by which this characteristic specification is known and distinguished from other characteristic specifications.
          regex:
            type: string
            description: A rule or principle represented in regular expression used to derive the value of a characteristic value.
          valueType:
            type: string
            description: A kind of value that the characteristic can take on, such as numeric, text and so forth
          resourceSpecCharRelationship:
            type: array
            items:
              type: object
              description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among resourceSpecCharacteristics.
              properties:
                id:
                  type: string
                  description: Unique identifier of the target specification
                href:
                  type: string
                  description: Hyperlink reference to the target specification
                name:
                  type: string
                  description: Name of the target characteristic
                relationshipType:
                  type: string
                  description: Type of relationship such as aggregation, migration, substitution, dependency, exclusivity
                role:
                  type: string
                  description: The association role for this service specification
                validFor:
                  type: object
                  description: The period for which the serviceSpecCharRelationship is valid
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
            description: A list of resource spec char relationships (ResourceSpecCharRelationship [*]). An aggregation, migration, substitution, dependency or exclusivity relationship between/among Specification Characteristics.
          resourceSpecCharacteristicValue:
            type: array
            items:
              type: object
              description: A ResourceSpecCharacteristicValue object is used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a ResourceSpecCharacteristic object. The values of the attributes in the ResourceSpecCharacteristicValue object describe the values of the attributes that a corresponding ResourceSpecCharacteristic object can take on.
              properties:
                isDefault:
                  type: boolean
                  description: Indicates if the value is the default value for a characteristic
                rangeInterval:
                  type: string
                  description: An indicator that specifies the inclusion or exclusion of the valueFrom and valueTo attributes. If applicable, possible values are open, closed, closedBottom and closedTop.
                regex:
                  type: string
                  description: A regular expression constraint for given value
                unitOfMeasure:
                  type: string
                  description: A length, surface, volume, dry measure, liquid measure, money, weight, time, and the like. In general, a determinate quantity or magnitude of the kind designated, taken as a standard of comparison for others of the same kind, in assigning to them numerical values, as 1 foot, 1 yard, 1 mile, 1 square foot.
                valueFrom:
                  type: integer
                  description: The low range value that a characteristic can take on
                valueTo:
                  type: integer
                  description: The upper range value that a characteristic can take on
                valueType:
                  type: string
                  description: A kind of value that the characteristic can take on, such as numeric, text, and so forth
                validFor:
                  type: object
                  description: The period of time for which a value is applicable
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
                      description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
                value:
                  description: A discrete value that the characteristic can take on, or the actual value of the characteristic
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
            description: A list of resource spec characteristic values (ResourceSpecCharacteristicValue [*]). A ResourceSpecCharacteristicValue object is used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a ResourceSpecCharacteristic object. The values of the attributes in the ResourceSpecCharacteristicValue object describe the values of the attributes that a corresponding ResourceSpecCharacteristic object can take on.
          validFor:
            type: object
            description: The period for which the serviceSpecCharacteristic is valid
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
          '@valueSchemaLocation':
            type: string
            description: This (optional) field provides a link to the schema describing the value type.
      description: A list of service spec characteristics (ServiceSpecCharacteristic [*]). This class represents the key features of this service specification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/resourceSpecCharacteristic
    resourceSpecRelationship:
      type: array
      items:
        type: object
        description: A migration, substitution, dependency or exclusivity relationship between/among Resource specifications.
        properties:
          id:
            type: string
            description: Unique identifier of the target ResourceSpecification
          href:
            type: string
            description: Reference of the target ResourceSpecification
          name:
            type: string
            description: The name given to the target Resource specification instance
          relationshipType:
            type: string
            description: Type of relationship such as migration, substitution, dependency, exclusivity
          role:
            type: string
            description: The association role for this Resource specification
          validFor:
            type: object
            description: The period for which the ResourceSpecRelationship is valid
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
      description: A list of resource specifications related to this specification, e.g. migration, substitution, dependency or exclusivity relationship
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/resourceSpecRelationship
    resourceSpecification:
      type: array
      items:
        type: string
        format: uri
      description: A list of resource specification references (ResourceSpecificationRef [*]). The ResourceSpecification is required for a service specification with type ResourceFacingServiceSpecification (RFSS). In TMF this is an array of ResourceSpecificationRef objects; here the NGSI-LD ids of the referenced ResourceSpecification entities (urn:ngsi-ld:ResourceSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/resourceSpecification
    targetServiceSchema:
      type: object
      description: A target service schema reference (TargetServiceSchemaRef). The reference object to the schema and type of target service which is described by service specification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/targetServiceSchema
      required:
      - '@schemaLocation'
      - '@type'
      properties:
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          description: This field provides a link to the schema describing the target service
        '@type':
          type: string
          description: Class type of the target service
    validFor:
      type: object
      description: The period for which the service specification is valid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/validFor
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
          description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''IotDeviceSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDeviceSpecification/properties/@type
  type: object
  description: '#TODO (TM Forum TMF908 IoT Device Management 4.0.0, Swagger definition IotDeviceSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IotDeviceSpecification/schema.json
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

#### IotDeviceSpecification NGSI-v2 key-values Example

Here is an example of a IotDeviceSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotDeviceSpecification:26aae20c-0000-4000-8000-7dffc1c2e84d",
  "type": "IotDeviceSpecification",
  "tmfId": "26aae20c-0000-4000-8000-7dffc1c2e84d",
  "tmfType": "IotDeviceSpecification",
  "description": "Illustrative IotDeviceSpecification (synthetic example generated from the TMF908 schema).",
  "isBundle": true,
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example IotDeviceSpecification",
  "version": "example version",
  "resourceSpecification": [
    "urn:ngsi-ld:ResourceSpecification:42"
  ],
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for IotDeviceSpecification); values are placeholders, not real data."
}
```

</details>

#### IotDeviceSpecification NGSI-v2 normalized Example

Here is an example of a IotDeviceSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotDeviceSpecification:26aae20c-0000-4000-8000-7dffc1c2e84d",
  "type": "IotDeviceSpecification",
  "tmfId": {
    "type": "Text",
    "value": "26aae20c-0000-4000-8000-7dffc1c2e84d"
  },
  "tmfType": {
    "type": "Text",
    "value": "IotDeviceSpecification"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative IotDeviceSpecification (synthetic example generated from the TMF908 schema)."
  },
  "isBundle": {
    "type": "Boolean",
    "value": true
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "example lifecycleStatus"
  },
  "name": {
    "type": "Text",
    "value": "Example IotDeviceSpecification"
  },
  "version": {
    "type": "Text",
    "value": "example version"
  },
  "resourceSpecification": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ResourceSpecification:42"
    ]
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
    "value": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for IotDeviceSpecification); values are placeholders, not real data."
  }
}
```

</details>

#### IotDeviceSpecification NGSI-LD key-values Example

Here is an example of a IotDeviceSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotDeviceSpecification:26aae20c-0000-4000-8000-7dffc1c2e84d",
  "type": "IotDeviceSpecification",
  "tmfId": "26aae20c-0000-4000-8000-7dffc1c2e84d",
  "tmfType": "IotDeviceSpecification",
  "description": "Illustrative IotDeviceSpecification (synthetic example generated from the TMF908 schema).",
  "isBundle": true,
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example IotDeviceSpecification",
  "version": "example version",
  "resourceSpecification": [
    "urn:ngsi-ld:ResourceSpecification:42"
  ],
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for IotDeviceSpecification); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IotDeviceSpecification/context.jsonld"
  ]
}
```

</details>

#### IotDeviceSpecification NGSI-LD normalized Example

Here is an example of a IotDeviceSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotDeviceSpecification:26aae20c-0000-4000-8000-7dffc1c2e84d",
  "type": "IotDeviceSpecification",
  "tmfId": {
    "type": "Property",
    "value": "26aae20c-0000-4000-8000-7dffc1c2e84d"
  },
  "tmfType": {
    "type": "Property",
    "value": "IotDeviceSpecification"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative IotDeviceSpecification (synthetic example generated from the TMF908 schema)."
  },
  "isBundle": {
    "type": "Property",
    "value": true
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "example lifecycleStatus"
  },
  "name": {
    "type": "Property",
    "value": "Example IotDeviceSpecification"
  },
  "version": {
    "type": "Property",
    "value": "example version"
  },
  "resourceSpecification": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ResourceSpecification:42"
    ]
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
    "value": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for IotDeviceSpecification); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IotDeviceSpecification/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AiModel
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **AiModel is a base class for defining the AiModel hierarchy (TM Forum TMF915 Ai Management 4.0.0, Swagger definition AiModel; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:AiModel:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AiModel'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AiModel:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/id](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/href](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/href)
- `category[string]`: Is it a customer facing or resource facing service. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/category](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/category)
- `description[string]`: Free-text description of the service. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/description](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/description)
- `endDate[date-time]`: Date when the service ends. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/endDate](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/endDate)
- `hasStarted[boolean]`: If TRUE, this Service has already been started. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/hasStarted](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/hasStarted)
- `isBundle[boolean]`: If true, the service is a ServiceBundle which regroup a service hierachy. If false, the service is a 'atomic' service (hierachy leaf). Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/isBundle](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/isBundle)
- `isServiceEnabled[boolean]`: If FALSE and hasStarted is FALSE, this particular Service has NOT been enabled for use - if FALSE and hasStarted is TRUE then the service has failed. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/isServiceEnabled](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/isServiceEnabled)
- `isStateful[boolean]`: If TRUE, this Service can be changed without affecting any other services. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/isStateful](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/isStateful)
- `name[string]`: Name of the service. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/name](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/name)
- `serviceDate[string]`: Date when the service was created (whatever its status). Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceDate](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceDate)
- `serviceType[string]`: Business type of the service. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceType](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceType)
- `startDate[date-time]`: Date when the service starts. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/startDate](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/startDate)
- `startMode[string]`: This attribute is an enumerated integer that indicates how the Service is started, such as: 0: Unknown; 1: Automatically by the managed environment; 2: Automatically by the owning device; 3: Manually by the Provider of the Service; 4: Manually by a Customer of the Provider; 5: Any of the above. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/startMode](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/startMode)
- `aiModelSpecification[object]`: AiModelSpecification is a class that offers characteristics to describe a type of service. Functionally, it acts as a template by which Services may be instantiated. By sharing the same specification, these services would therefore share the same set of characteristics. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/aiModelSpecification](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/aiModelSpecification)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `deploymentRecord[object]`
  - `description[string]`: Description of the specification
  - `inheritedModel[object]`
  - `isBundle[boolean]`: isBundle determines whether specification represents a single specification (false), or a bundle of specifications (true).
  - `lastUpdate[date-time]`: Date and time of the last update of the specification
  - `lifecycleStatus[string]`: Used to indicate the current lifecycle status of this catalog item
  - `modelContractVersionHistory[object]`
  - `modelDataSheet[object]`
  - `modelEvaluationData[object]`
  - `modelSpecificationHistory[object]`
  - `modelTrainingData[object]`
  - `name[string]`: Name given to the specification
  - `version[string]`: specification version
  - `attachment[array]`: Attachments that may be of relevance to this specification, such as picture, document, media
  - `constraint[array]`: This is a list of constraint references applied to this specification
  - `entitySpecRelationship[array]`: Relationship to another specification
  - `featureSpecification[array]`: A list of Features for this specification.
  - `relatedParty[array]`: Parties who manage or otherwise have an interest in this specification
  - `resourceSpecification[array]`: A list of resource specification references (ResourceSpecificationRef [*]). The ResourceSpecification is required for a service specification with type ResourceFacingServiceSpecification (RFSS).
  - `serviceLevelSpecification[array]`: A list of service level specifications related to this service specification, and which will need to be satisifiable for corresponding service instances; e.g. Gold, Platinum
  - `serviceSpecRelationship[array]`: A list of service specifications related to this specification, e.g. migration, substitution, dependency or exclusivity relationship
  - `specCharacteristic[array]`: List of characteristics that the entity can take
  - `targetEntitySchema[object]`: Pointer to a schema that defines the target entity
  - `validFor[object]`: The period for which this REST resource is valid
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
- `feature[array]`: A list of feature associated with this service. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/feature](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/feature)
- `gpu[uri]`: Reference to GPU in Inventory. In TMF this is a ResourceRef object; here the NGSI-LD id of the referenced Resource entity (urn:ngsi-ld:Resource:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/gpu](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/gpu)
- `note[array]`: A list of notes made on this service. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/note](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/note)
- `place[array]`: A list of places (Place [*]). Used to define a place useful for the service (for example a geographical place whre the service is installed). Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/place](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/place)
- `relatedEntity[array]`: A list of related entity in relationship with this service. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/relatedEntity](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/relatedEntity)
- `relatedParty[array]`: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/relatedParty](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/relatedParty)
- `serviceCharacteristic[array]`: A list of characteristics that characterize this service (ServiceCharacteristic [*]). Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceCharacteristic](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceCharacteristic)
- `serviceOrderItem[array]`: A list of service order items related to this service. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceOrderItem](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceOrderItem)
- `serviceRelationship[array]`: A list of service relationships (ServiceRelationship [*]). Describes links with other service(s) in the inventory. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceRelationship](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceRelationship)
- `serviceSpecification[uri]`: The specification from which this service was instantiated. In TMF this is a ServiceSpecificationRef object; here the NGSI-LD id of the referenced ServiceSpecification entity (urn:ngsi-ld:ServiceSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceSpecification](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceSpecification)
- `software[array]`: Reference to Software in Inventory. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/software](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/software)
- `state[string]`: The life cycle state of the service, such as designed, reserved, active, etc. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/state](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/state)
- `supportingResource[array]`: A list of supporting resources (SupportingResource [*]).Note: only Service of type RFS can be associated with Resources. In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/supportingResource](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/supportingResource)
- `supportingService[array]`: A list of supporting services (SupportingService [*]). A collection of services that support this service (bundling, link CFS to RFS). In TMF this is an array of ServiceRefOrValue objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/supportingService](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/supportingService)
- `trainingData[object]`: Reference to training data set. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/trainingData](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/trainingData)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `name[string]`: Name of the related entity.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/@baseType](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/@schemaLocation](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'AiModel' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/@type](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/@type)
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
AiModel:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:AiModel:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - AiModel
      description: NGSI-LD Entity type. It must be equal to 'AiModel'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AiModel:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/href
    category:
      type: string
      description: Is it a customer facing or resource facing service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/category
    description:
      type: string
      description: Free-text description of the service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/description
    endDate:
      type: string
      format: date-time
      description: Date when the service ends
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/endDate
    hasStarted:
      type: boolean
      description: If TRUE, this Service has already been started
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/hasStarted
    isBundle:
      type: boolean
      description: If true, the service is a ServiceBundle which regroup a service hierachy. If false, the service is a 'atomic' service (hierachy leaf).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/isBundle
    isServiceEnabled:
      type: boolean
      description: If FALSE and hasStarted is FALSE, this particular Service has NOT been enabled for use - if FALSE and hasStarted is TRUE then the service has failed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/isServiceEnabled
    isStateful:
      type: boolean
      description: If TRUE, this Service can be changed without affecting any other services
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/isStateful
    name:
      type: string
      description: Name of the service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/name
    serviceDate:
      type: string
      description: Date when the service was created (whatever its status).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceDate
    serviceType:
      type: string
      description: Business type of the service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceType
    startDate:
      type: string
      format: date-time
      description: Date when the service starts
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/startDate
    startMode:
      type: string
      description: 'This attribute is an enumerated integer that indicates how the Service is started, such as: 0: Unknown; 1: Automatically by the managed environment; 2: Automatically by the owning device; 3: Manually by the Provider of the Service; 4: Manually by a Customer of the Provider; 5: Any of the above'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/startMode
    aiModelSpecification:
      type: object
      description: AiModelSpecification is a class that offers characteristics to describe a type of service. Functionally, it acts as a template by which Services may be instantiated. By sharing the same specification, these services would therefore share the same set of characteristics.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/aiModelSpecification
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          format: uri
          description: Hyperlink reference
        deploymentRecord:
          type: object
        description:
          type: string
          description: Description of the specification
        inheritedModel:
          type: object
        isBundle:
          type: boolean
          description: isBundle determines whether specification represents a single specification (false), or a bundle of specifications (true).
        lastUpdate:
          type: string
          format: date-time
          description: Date and time of the last update of the specification
        lifecycleStatus:
          type: string
          description: Used to indicate the current lifecycle status of this catalog item
        modelContractVersionHistory:
          type: object
        modelDataSheet:
          type: object
        modelEvaluationData:
          type: object
        modelSpecificationHistory:
          type: object
        modelTrainingData:
          type: object
        name:
          type: string
          description: Name given to the specification
        version:
          type: string
          description: specification version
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
          description: Attachments that may be of relevance to this specification, such as picture, document, media
        constraint:
          type: array
          items:
            type: object
            description: Constraint reference. The Constraint resource represents a policy/rule applied to an entity or entity spec.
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
                description: constraint version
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
          description: This is a list of constraint references applied to this specification
        entitySpecRelationship:
          type: array
          items:
            type: object
            description: A migration, substitution, dependency or exclusivity relationship between/among entity specifications.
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
              name:
                type: string
                description: Name of the related entity.
              relationshipType:
                type: string
                description: Type of relationship such as migration, substitution, dependency, exclusivity
              role:
                type: string
                description: The association role for this entity specification
              associationSpec:
                type: object
                description: A specification for an association used by this relationship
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
              validFor:
                type: object
                description: The period for which the entitySpecRelationship is valid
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
          description: Relationship to another specification
        featureSpecification:
          type: array
          items:
            type: object
            description: Specification for resource, service or product features
            properties:
              id:
                type: string
                description: Identifier of the feature specification. Must be locally unique within the containing specification, thus allowing direct access to the feature spec.
              href:
                type: string
                format: uri
                description: Hyperlink reference
              isBundle:
                type: boolean
                description: A flag indicating if this is a feature group (true) or not (false)
              isEnabled:
                type: boolean
                description: A flag indicating if the feature is enabled (true) or not (false)
              name:
                type: string
                description: Unique name given to the feature specification
              version:
                type: string
                description: Version of the feature specification
              constraint:
                type: array
                items:
                  type: object
                  description: Constraint reference. The Constraint resource represents a policy/rule applied to an entity or entity spec.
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
                      description: constraint version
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
                description: This is a list of feature constraints
              featureSpecCharacteristic:
                type: array
                items:
                  type: object
                  description: Configuration feature characteristic specification.
                  required:
                  - name
                  properties:
                    id:
                      type: string
                      description: Unique ID for the characteristic
                    configurable:
                      type: boolean
                      description: If true, the Boolean indicates that the target Characteristic is configurable
                    description:
                      type: string
                      description: A narrative that explains the CharacteristicSpecification.
                    extensible:
                      type: boolean
                      description: An indicator that specifies that the values for the characteristic can be extended by adding new values when instantiating a characteristic for a resource.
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
                    featureSpecCharRelationship:
                      type: array
                      items:
                        $ref: '#/$defs/FeatureSpecificationCharacteristicRelationship'
                      description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among feature characteristics.
                    featureSpecCharacteristicValue:
                      type: array
                      items:
                        $ref: '#/$defs/CharacteristicValueSpecification'
                      description: Used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a FeatureCharacteristic object.
                    validFor:
                      $ref: '#/$defs/TimePeriod'
                      description: The period of time for which a characteristic is applicable.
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
                    '@valueSchemaLocation':
                      type: string
                      description: This (optional) field provides a link to the schema describing the value type.
                description: This is a list of characteristics for a particular feature
              featureSpecRelationship:
                type: array
                items:
                  type: object
                  description: Relationship between feature specifications
                  required:
                  - name
                  - relationshipType
                  properties:
                    id:
                      type: string
                      description: unique identifier
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    featureId:
                      type: string
                      description: Unique identifier of the target feature specification.
                    name:
                      type: string
                      description: This is the name of the target feature specification.
                    parentSpecificationHref:
                      type: string
                      format: uri
                      description: Hyperlink reference to the parent specification containing the target feature
                    parentSpecificationId:
                      type: string
                      description: Unique identifier of the parent specification containing the target feature
                    relationshipType:
                      type: string
                      description: This is the type of the feature specification relationship.
                    validFor:
                      $ref: '#/$defs/TimePeriod'
                      description: The period for which this feature spoecification relationship is valid.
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
                description: A dependency, exclusivity or aggratation relationship between/among feature specifications.
              validFor:
                type: object
                description: The period for which this feature specification is valid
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
          description: A list of Features for this specification.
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
          description: Parties who manage or otherwise have an interest in this specification
        resourceSpecification:
          type: array
          items:
            type: object
            description: Resources are physical or non-physical components (or some combination of these) within an enterprise's infrastructure or inventory. They are typically consumed or used by services (for example a physical port assigned to a service) or contribute to the realization of a Product (for example, a SIM card). They can be drawn from the Application, Computing and Network domains, and include, for example, Network Elements, software, IT systems, content and information, and technology components. A ResourceSpecification is an abstract base class for representing a generic means for implementing a particular type of Resource. In essence, a ResourceSpecification defines the common attributes and relationships of a set of related Resources, while Resource defines a specific instance that is based on a particular ResourceSpecification.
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
                description: Resource Specification version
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
          description: A list of resource specification references (ResourceSpecificationRef [*]). The ResourceSpecification is required for a service specification with type ResourceFacingServiceSpecification (RFSS).
        serviceLevelSpecification:
          type: array
          items:
            type: object
            description: A Service Level Specification represents a pre-defined or negotiated set of Service Level Objectives. In addition, certain consequences are associated with not meeting the Service Level Objectives. Service Level Agreements are expressed in terms of Service Level Specifications.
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
          description: A list of service level specifications related to this service specification, and which will need to be satisifiable for corresponding service instances; e.g. Gold, Platinum
        serviceSpecRelationship:
          type: array
          items:
            type: object
            description: A dependency, substitution or exclusivity relationship between/among service specifications.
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
              name:
                type: string
                description: Name of the related entity.
              relationshipType:
                type: string
                description: Type of relationship such as dependency, substitution or exclusivity
              role:
                type: string
                description: The association role for this service specification
              validFor:
                type: object
                description: The period for which the serviceSpecRelationship is valid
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
          description: A list of service specifications related to this specification, e.g. migration, substitution, dependency or exclusivity relationship
        specCharacteristic:
          type: array
          items:
            type: object
            description: This class defines a characteristic specification.
            properties:
              id:
                type: string
                description: Unique ID for the characteristic
              configurable:
                type: boolean
                description: If true, the Boolean indicates that the target Characteristic is configurable
              description:
                type: string
                description: A narrative that explains the CharacteristicSpecification.
              extensible:
                type: boolean
                description: An indicator that specifies that the values for the characteristic can be extended by adding new values when instantiating a characteristic for a resource.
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
              charSpecRelationship:
                type: array
                items:
                  type: object
                  description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Characteristic specifications. The specification characteristic is embedded within the specification whose ID and href are in this entity, and identified by its ID.
                  properties:
                    id:
                      type: string
                      description: unique identifier
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    characteristicSpecificationId:
                      type: string
                      description: Unique identifier of the characteristic within the specification
                    name:
                      type: string
                      description: Name of the target characteristic within the specification
                    parentSpecificationHref:
                      type: string
                      format: uri
                      description: Hyperlink reference to the parent specification containing the target characteristic
                    parentSpecificationId:
                      type: string
                      description: Unique identifier of the parent specification containing the target characteristic
                    relationshipType:
                      type: string
                      description: Type of relationship such as aggregation, migration, substitution, dependency, exclusivity
                    validFor:
                      $ref: '#/$defs/TimePeriod'
                      description: The period for which the object is valid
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
                description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Specification Characteristics.
              characteristicValueSpecification:
                type: array
                items:
                  type: object
                  description: specification of a value (number or text or an object) that can be assigned to a Characteristic.
                  properties:
                    isDefault:
                      type: boolean
                      description: If true, the Boolean Indicates if the value is the default value for a characteristic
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
                      description: A kind of value that the characteristic value can take on, such as numeric, text and so forth
                    validFor:
                      $ref: '#/$defs/TimePeriod'
                      description: The period of time for which a value is applicable.
                    value:
                      $ref: '#/$defs/Any'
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
                      description: When sub-classing, this defines the sub-class Extensible name
                description: A CharacteristicValueSpecification object is used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a CharacteristicSpecification object. The values of the attributes in the CharacteristicValueSpecification object describe the values of the attributes that a corresponding Characteristic object can take on.
              validFor:
                type: object
                description: The period of time for which a characteristic is applicable.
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
              '@valueSchemaLocation':
                type: string
                description: This (optional) field provides a link to the schema describing the value type.
          description: List of characteristics that the entity can take
        targetEntitySchema:
          type: object
          description: Pointer to a schema that defines the target entity
          required:
          - '@schemaLocation'
          - '@type'
          properties:
            '@schemaLocation':
              type: string
              description: This field provides a link to the schema describing the target entity
            '@type':
              type: string
              description: Class type of the target entity
        validFor:
          type: object
          description: The period for which this REST resource is valid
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
    feature:
      type: array
      items:
        type: object
        description: Configuration feature.
        required:
        - featureCharacteristic
        - name
        properties:
          id:
            type: string
            description: Unique identifier of the feature.
          isBundle:
            type: boolean
            description: True if this is a feature group. Default is false.
          isEnabled:
            type: boolean
            description: True if this feature is enabled. Default is true.
          name:
            type: string
            description: This is the name for the feature.
          constraint:
            type: array
            items:
              type: object
              description: Constraint reference. The Constraint resource represents a policy/rule applied to an entity or entity spec.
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
                  description: constraint version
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
            description: This is a list of feature constraints.
          featureCharacteristic:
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
            minItems: 1
            description: This is a list of Characteristics for a particular feature.
          featureRelationship:
            type: array
            items:
              type: object
              description: Configuration feature
              required:
              - name
              - relationshipType
              properties:
                id:
                  type: string
                  description: Unique identifier of the target feature.
                name:
                  type: string
                  description: This is the name of the target feature.
                relationshipType:
                  type: string
                  description: This is the type of the feature relationship.
                validFor:
                  type: object
                  description: The period for which this feature relationship is valid.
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
      description: A list of feature associated with this service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/feature
    gpu:
      type: string
      format: uri
      description: Reference to GPU in Inventory. In TMF this is a ResourceRef object; here the NGSI-LD id of the referenced Resource entity (urn:ngsi-ld:Resource:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/gpu
    note:
      type: array
      items:
        type: object
        description: Extra information about a given entity
        properties:
          id:
            type: string
            description: Identifier of the note within its containing entity (may or may not be globally unique, depending on provider implementation)
          href:
            type: string
            format: uri
            description: Hyperlink reference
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
            description: When sub-classing, this defines the sub-class Extensible name
      description: A list of notes made on this service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/note
    place:
      type: array
      items:
        type: object
        description: Related Entity reference. A related place defines a place described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the place entity and not the RelatedPlaceRefOrValue class itself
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
      description: A list of places (Place [*]). Used to define a place useful for the service (for example a geographical place whre the service is installed)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/place
    relatedEntity:
      type: array
      items:
        type: object
        description: A reference to an entity, where the type of the entity is not known in advance. A related entity defines a entity described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the Entity and not the RelatedEntityRefOrValue class itself
        required:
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
      description: A list of related entity in relationship with this service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/relatedEntity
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
      description: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/relatedParty
    serviceCharacteristic:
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
      description: A list of characteristics that characterize this service (ServiceCharacteristic [*])
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceCharacteristic
    serviceOrderItem:
      type: array
      items:
        type: object
        description: RelatedServiceOrderItem (a ServiceOrder item) .The service order item which triggered service creation/change/termination.
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          itemId:
            type: string
            description: Identifier of the order item where the service was managed
          role:
            type: string
            description: role of the service order item for this service
          serviceOrderHref:
            type: string
            description: Reference of the related entity.
          serviceOrderId:
            type: string
            description: Unique identifier of a related entity.
          itemAction:
            type: string
            description: Action of the order item for this service
            enum:
            - add
            - modify
            - delete
            - noChange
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
      description: A list of service order items related to this service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceOrderItem
    serviceRelationship:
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
          service:
            type: object
            description: A Service to be created defined by value or existing defined by reference. The polymorphic attributes @type, @schemaLocation & @referredType are related to the Service entity and not the RelatedServiceRefOrValue class itself
            properties:
              id:
                type: string
                description: Unique identifier of the service
              href:
                type: string
                description: Reference of the service
              category:
                type: string
                description: Is it a customer facing or resource facing service
              description:
                type: string
                description: Free-text description of the service
              endDate:
                type: string
                format: date-time
                description: Date when the service ends
              hasStarted:
                type: boolean
                description: If TRUE, this Service has already been started
              isBundle:
                type: boolean
                description: If true, the service is a ServiceBundle which regroup a service hierachy. If false, the service is a 'atomic' service (hierachy leaf).
              isServiceEnabled:
                type: boolean
                description: If FALSE and hasStarted is FALSE, this particular Service has NOT been enabled for use - if FALSE and hasStarted is TRUE then the service has failed
              isStateful:
                type: boolean
                description: If TRUE, this Service can be changed without affecting any other services
              name:
                type: string
                description: Name of the service
              serviceDate:
                type: string
                description: Date when the service was created (whatever its status).
              serviceType:
                type: string
                description: Business type of the service
              startDate:
                type: string
                format: date-time
                description: Date when the service starts
              startMode:
                type: string
                description: 'This attribute is an enumerated integer that indicates how the Service is started, such as: 0: Unknown; 1: Automatically by the managed environment; 2: Automatically by the owning device; 3: Manually by the Provider of the Service; 4: Manually by a Customer of the Provider; 5: Any of the above'
              feature:
                type: array
                items:
                  type: object
                  description: Configuration feature.
                  required:
                  - featureCharacteristic
                  - name
                  properties:
                    id:
                      type: string
                      description: Unique identifier of the feature.
                    isBundle:
                      type: boolean
                      description: True if this is a feature group. Default is false.
                    isEnabled:
                      type: boolean
                      description: True if this feature is enabled. Default is true.
                    name:
                      type: string
                      description: This is the name for the feature.
                    constraint:
                      type: array
                      items: {}
                      description: This is a list of feature constraints.
                    featureCharacteristic:
                      type: array
                      items: {}
                      minItems: 1
                      description: This is a list of Characteristics for a particular feature.
                    featureRelationship:
                      type: array
                      items: {}
                description: A list of feature associated with this service
              note:
                type: array
                items:
                  type: object
                  description: Extra information about a given entity
                  properties:
                    id:
                      type: string
                      description: Identifier of the note within its containing entity (may or may not be globally unique, depending on provider implementation)
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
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
                      description: When sub-classing, this defines the sub-class Extensible name
                description: A list of notes made on this service
              place:
                type: array
                items:
                  type: object
                  description: Related Entity reference. A related place defines a place described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the place entity and not the RelatedPlaceRefOrValue class itself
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
                description: A list of places (Place [*]). Used to define a place useful for the service (for example a geographical place whre the service is installed)
              relatedEntity:
                type: array
                items:
                  type: object
                  description: A reference to an entity, where the type of the entity is not known in advance. A related entity defines a entity described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the Entity and not the RelatedEntityRefOrValue class itself
                  required:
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
                description: A list of related entity in relationship with this service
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
                description: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity
              serviceCharacteristic:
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
                description: A list of characteristics that characterize this service (ServiceCharacteristic [*])
              serviceOrderItem:
                type: array
                items:
                  type: object
                  description: RelatedServiceOrderItem (a ServiceOrder item) .The service order item which triggered service creation/change/termination.
                  properties:
                    id:
                      type: string
                      description: unique identifier
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    itemId:
                      type: string
                      description: Identifier of the order item where the service was managed
                    role:
                      type: string
                      description: role of the service order item for this service
                    serviceOrderHref:
                      type: string
                      description: Reference of the related entity.
                    serviceOrderId:
                      type: string
                      description: Unique identifier of a related entity.
                    itemAction:
                      $ref: '#/$defs/OrderItemActionType'
                      description: Action of the order item for this service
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
                description: A list of service order items related to this service
              serviceRelationship:
                type: array
                items:
                  $ref: '#/$defs/ServiceRelationship'
                description: A list of service relationships (ServiceRelationship [*]). Describes links with other service(s) in the inventory.
              serviceSpecification:
                type: object
                description: The specification from which this service was instantiated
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
                    description: Service specification version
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
              state:
                type: string
                description: The life cycle state of the service, such as designed, reserved, active, etc...
                enum:
                - feasibilityChecked
                - designed
                - reserved
                - inactive
                - active
                - terminated
              supportingResource:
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
                description: 'A list of supporting resources (SupportingResource [*]).Note: only Service of type RFS can be associated with Resources'
              supportingService:
                type: array
                items:
                  $ref: '#/$defs/ServiceRefOrValue'
                description: A list of supporting services (SupportingService [*]). A collection of services that support this service (bundling, link CFS to RFS)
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
          serviceRelationshipCharacteristic:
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
      description: A list of service relationships (ServiceRelationship [*]). Describes links with other service(s) in the inventory.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceRelationship
    serviceSpecification:
      type: string
      format: uri
      description: The specification from which this service was instantiated. In TMF this is a ServiceSpecificationRef object; here the NGSI-LD id of the referenced ServiceSpecification entity (urn:ngsi-ld:ServiceSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/serviceSpecification
    software:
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
          softwareVersion:
            type: string
            description: software version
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
      description: Reference to Software in Inventory
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/software
    state:
      type: string
      enum:
      - feasibilityChecked
      - designed
      - reserved
      - inactive
      - active
      - terminated
      description: The life cycle state of the service, such as designed, reserved, active, etc...
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/state
    supportingResource:
      type: array
      items:
        type: string
        format: uri
      description: 'A list of supporting resources (SupportingResource [*]).Note: only Service of type RFS can be associated with Resources. In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.'
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/supportingResource
    supportingService:
      type: array
      items:
        type: string
        format: uri
      description: A list of supporting services (SupportingService [*]). A collection of services that support this service (bundling, link CFS to RFS). In TMF this is an array of ServiceRefOrValue objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/supportingService
    trainingData:
      type: object
      description: Reference to training data set
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/trainingData
      required:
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
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''AiModel'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModel/properties/@type
  type: object
  description: AiModel is a base class for defining the AiModel hierarchy (TM Forum TMF915 Ai Management 4.0.0, Swagger definition AiModel; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AiModel/schema.json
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

#### AiModel NGSI-v2 key-values Example

Here is an example of a AiModel in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiModel:d4a9b10e-0000-4000-8000-69cef100ef72",
  "type": "AiModel",
  "tmfId": "d4a9b10e-0000-4000-8000-69cef100ef72",
  "tmfType": "AiModel",
  "category": "example category",
  "description": "Illustrative AiModel (synthetic example generated from the TMF915 schema).",
  "endDate": "2026-01-15T10:00:00Z",
  "hasStarted": true,
  "isBundle": true,
  "isServiceEnabled": true,
  "isStateful": true,
  "name": "Example AiModel",
  "serviceDate": "2026-01-15T10:00:00Z",
  "serviceType": "example serviceType",
  "startDate": "2026-01-15T10:00:00Z",
  "startMode": "example startMode",
  "gpu": "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab",
  "serviceSpecification": "urn:ngsi-ld:ServiceSpecification:8e49d8a5-0000-4000-8000-3286d8fc4e72",
  "state": "feasibilityChecked",
  "supportingResource": [
    "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  ],
  "supportingService": [
    "urn:ngsi-ld:Service:5351"
  ],
  "source": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiModel); values are placeholders, not real data."
}
```

</details>

#### AiModel NGSI-v2 normalized Example

Here is an example of a AiModel in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiModel:d4a9b10e-0000-4000-8000-69cef100ef72",
  "type": "AiModel",
  "tmfId": {
    "type": "Text",
    "value": "d4a9b10e-0000-4000-8000-69cef100ef72"
  },
  "tmfType": {
    "type": "Text",
    "value": "AiModel"
  },
  "category": {
    "type": "Text",
    "value": "example category"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative AiModel (synthetic example generated from the TMF915 schema)."
  },
  "endDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "hasStarted": {
    "type": "Boolean",
    "value": true
  },
  "isBundle": {
    "type": "Boolean",
    "value": true
  },
  "isServiceEnabled": {
    "type": "Boolean",
    "value": true
  },
  "isStateful": {
    "type": "Boolean",
    "value": true
  },
  "name": {
    "type": "Text",
    "value": "Example AiModel"
  },
  "serviceDate": {
    "type": "Text",
    "value": "2026-01-15T10:00:00Z"
  },
  "serviceType": {
    "type": "Text",
    "value": "example serviceType"
  },
  "startDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "startMode": {
    "type": "Text",
    "value": "example startMode"
  },
  "gpu": {
    "type": "URL",
    "value": "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  },
  "serviceSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:ServiceSpecification:8e49d8a5-0000-4000-8000-3286d8fc4e72"
  },
  "state": {
    "type": "Text",
    "value": "feasibilityChecked"
  },
  "supportingResource": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
    ]
  },
  "supportingService": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Service:5351"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiModel); values are placeholders, not real data."
  }
}
```

</details>

#### AiModel NGSI-LD key-values Example

Here is an example of a AiModel in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiModel:d4a9b10e-0000-4000-8000-69cef100ef72",
  "type": "AiModel",
  "tmfId": "d4a9b10e-0000-4000-8000-69cef100ef72",
  "tmfType": "AiModel",
  "category": "example category",
  "description": "Illustrative AiModel (synthetic example generated from the TMF915 schema).",
  "endDate": "2026-01-15T10:00:00Z",
  "hasStarted": true,
  "isBundle": true,
  "isServiceEnabled": true,
  "isStateful": true,
  "name": "Example AiModel",
  "serviceDate": "2026-01-15T10:00:00Z",
  "serviceType": "example serviceType",
  "startDate": "2026-01-15T10:00:00Z",
  "startMode": "example startMode",
  "gpu": "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab",
  "serviceSpecification": "urn:ngsi-ld:ServiceSpecification:8e49d8a5-0000-4000-8000-3286d8fc4e72",
  "state": "feasibilityChecked",
  "supportingResource": [
    "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  ],
  "supportingService": [
    "urn:ngsi-ld:Service:5351"
  ],
  "source": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiModel); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AiModel/context.jsonld"
  ]
}
```

</details>

#### AiModel NGSI-LD normalized Example

Here is an example of a AiModel in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiModel:d4a9b10e-0000-4000-8000-69cef100ef72",
  "type": "AiModel",
  "tmfId": {
    "type": "Property",
    "value": "d4a9b10e-0000-4000-8000-69cef100ef72"
  },
  "tmfType": {
    "type": "Property",
    "value": "AiModel"
  },
  "category": {
    "type": "Property",
    "value": "example category"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative AiModel (synthetic example generated from the TMF915 schema)."
  },
  "endDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "hasStarted": {
    "type": "Property",
    "value": true
  },
  "isBundle": {
    "type": "Property",
    "value": true
  },
  "isServiceEnabled": {
    "type": "Property",
    "value": true
  },
  "isStateful": {
    "type": "Property",
    "value": true
  },
  "name": {
    "type": "Property",
    "value": "Example AiModel"
  },
  "serviceDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "serviceType": {
    "type": "Property",
    "value": "example serviceType"
  },
  "startDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "startMode": {
    "type": "Property",
    "value": "example startMode"
  },
  "gpu": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  },
  "serviceSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ServiceSpecification:8e49d8a5-0000-4000-8000-3286d8fc4e72"
  },
  "state": {
    "type": "Property",
    "value": "feasibilityChecked"
  },
  "supportingResource": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
    ]
  },
  "supportingService": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Service:5351"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiModel); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AiModel/context.jsonld"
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

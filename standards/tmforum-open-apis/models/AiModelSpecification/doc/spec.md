<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AiModelSpecification
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **AiModelSpecification is a class that offers characteristics to describe a type of service. Functionally, it acts as a template by which Services may be instantiated. By sharing the same specification, these services would therefore share the same set of characteristics. (TM Forum TMF915 Ai Management 4.0.0, Swagger definition AiModelSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:AiModelSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AiModelSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AiModelSpecification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/id](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/href](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/href)
- `deploymentRecord[object]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/deploymentRecord.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/deploymentRecord.)
- `description[string]`: Description of the specification. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/description](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/description)
- `inheritedModel[object]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/inheritedModel.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/inheritedModel.)
- `isBundle[boolean]`: isBundle determines whether specification represents a single specification (false), or a bundle of specifications (true). Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/isBundle](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/isBundle)
- `lastUpdate[date-time]`: Date and time of the last update of the specification. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/lastUpdate](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status of this catalog item. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/lifecycleStatus)
- `modelContractVersionHistory[object]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelContractVersionHistory.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelContractVersionHistory.)
- `modelDataSheet[object]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelDataSheet.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelDataSheet.)
- `modelEvaluationData[object]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelEvaluationData.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelEvaluationData.)
- `modelSpecificationHistory[object]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelSpecificationHistory.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelSpecificationHistory.)
- `modelTrainingData[object]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelTrainingData.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelTrainingData.)
- `name[string]`: Name given to the specification. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/name](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/name)
- `version[string]`: specification version. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/version](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/version)
- `attachment[array]`: Attachments that may be of relevance to this specification, such as picture, document, media. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/attachment](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/attachment)
- `constraint[array]`: This is a list of constraint references applied to this specification. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/constraint](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/constraint)
- `entitySpecRelationship[array]`: Relationship to another specification. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/entitySpecRelationship](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/entitySpecRelationship)
- `featureSpecification[array]`: A list of Features for this specification. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/featureSpecification](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/featureSpecification)
- `relatedParty[array]`: Parties who manage or otherwise have an interest in this specification. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/relatedParty](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/relatedParty)
- `resourceSpecification[array]`: A list of resource specification references (ResourceSpecificationRef [*]). The ResourceSpecification is required for a service specification with type ResourceFacingServiceSpecification (RFSS). In TMF this is an array of ResourceSpecificationRef objects; here the NGSI-LD ids of the referenced ResourceSpecification entities (urn:ngsi-ld:ResourceSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/resourceSpecification](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/resourceSpecification)
- `serviceLevelSpecification[array]`: A list of service level specifications related to this service specification, and which will need to be satisifiable for corresponding service instances; e.g. Gold, Platinum. In TMF this is an array of ServiceLevelSpecificationRef objects; here the NGSI-LD ids of the referenced ServiceLevelSpecification entities (urn:ngsi-ld:ServiceLevelSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/serviceLevelSpecification](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/serviceLevelSpecification)
- `serviceSpecRelationship[array]`: A list of service specifications related to this specification, e.g. migration, substitution, dependency or exclusivity relationship. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/serviceSpecRelationship](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/serviceSpecRelationship)
- `specCharacteristic[array]`: List of characteristics that the entity can take. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/specCharacteristic](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/specCharacteristic)
- `targetEntitySchema[object]`: Pointer to a schema that defines the target entity. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/targetEntitySchema](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/targetEntitySchema)
  - `@schemaLocation[string]`: This field provides a link to the schema describing the target entity
  - `@type[string]`: Class type of the target entity
- `validFor[object]`: The period for which this REST resource is valid. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/validFor](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/@baseType](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/@schemaLocation](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'AiModelSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/@type](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/@type)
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
AiModelSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:AiModelSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - AiModelSpecification
      description: NGSI-LD Entity type. It must be equal to 'AiModelSpecification'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AiModelSpecification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/href
    deploymentRecord:
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/deploymentRecord.
    description:
      type: string
      description: Description of the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/description
    inheritedModel:
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/inheritedModel.
    isBundle:
      type: boolean
      description: isBundle determines whether specification represents a single specification (false), or a bundle of specifications (true).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/isBundle
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update of the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status of this catalog item
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/lifecycleStatus
    modelContractVersionHistory:
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelContractVersionHistory.
    modelDataSheet:
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelDataSheet.
    modelEvaluationData:
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelEvaluationData.
    modelSpecificationHistory:
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelSpecificationHistory.
    modelTrainingData:
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/modelTrainingData.
    name:
      type: string
      description: Name given to the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/name
    version:
      type: string
      description: specification version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/version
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
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/attachment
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
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/constraint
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
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/entitySpecRelationship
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
                    type: object
                    description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among FeatureSpecificationCharacteristics.
                    properties:
                      id:
                        type: string
                        description: unique identifier
                      href:
                        type: string
                        format: uri
                        description: Hyperlink reference
                      characteristicId:
                        type: string
                        description: Unique identifier of the characteristic within the the target feature specification
                      featureId:
                        type: string
                        description: Unique identifier of the target feature specification within the resource specification.
                      name:
                        type: string
                        description: Name of the target characteristic
                      relationshipType:
                        type: string
                        description: Type of relationship such as aggregation, migration, substitution, dependency, exclusivity
                      resourceSpecificationHref:
                        type: string
                        format: uri
                        description: Hyperlink reference to the resource specification containing the target feature and feature characteristic
                      resourceSpecificationId:
                        type: string
                        description: Unique identifier of the resource specification containing the target feature and feature characteristic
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
                  description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among feature characteristics.
                featureSpecCharacteristicValue:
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
                  description: Used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a FeatureCharacteristic object.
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
                  type: object
                  description: The period for which this feature spoecification relationship is valid.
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
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/featureSpecification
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
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/relatedParty
    resourceSpecification:
      type: array
      items:
        type: string
        format: uri
      description: A list of resource specification references (ResourceSpecificationRef [*]). The ResourceSpecification is required for a service specification with type ResourceFacingServiceSpecification (RFSS). In TMF this is an array of ResourceSpecificationRef objects; here the NGSI-LD ids of the referenced ResourceSpecification entities (urn:ngsi-ld:ResourceSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/resourceSpecification
    serviceLevelSpecification:
      type: array
      items:
        type: string
        format: uri
      description: A list of service level specifications related to this service specification, and which will need to be satisifiable for corresponding service instances; e.g. Gold, Platinum. In TMF this is an array of ServiceLevelSpecificationRef objects; here the NGSI-LD ids of the referenced ServiceLevelSpecification entities (urn:ngsi-ld:ServiceLevelSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/serviceLevelSpecification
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
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/serviceSpecRelationship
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
                  type: object
                  description: The period for which the object is valid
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
                  type: object
                  description: The period of time for which a value is applicable.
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
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/specCharacteristic
    targetEntitySchema:
      type: object
      description: Pointer to a schema that defines the target entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/targetEntitySchema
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
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/validFor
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
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''AiModelSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiModelSpecification/properties/@type
  type: object
  description: AiModelSpecification is a class that offers characteristics to describe a type of service. Functionally, it acts as a template by which Services may be instantiated. By sharing the same specification, these services would therefore share the same set of characteristics. (TM Forum TMF915 Ai Management 4.0.0, Swagger definition AiModelSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AiModelSpecification/schema.json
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

#### AiModelSpecification NGSI-v2 key-values Example

Here is an example of a AiModelSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiModelSpecification:9e016f7d-0000-4000-8000-117bdc7efc14",
  "type": "AiModelSpecification",
  "tmfId": "9e016f7d-0000-4000-8000-117bdc7efc14",
  "tmfType": "AiModelSpecification",
  "description": "Illustrative AiModelSpecification (synthetic example generated from the TMF915 schema).",
  "isBundle": true,
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example AiModelSpecification",
  "version": "example version",
  "resourceSpecification": [
    "urn:ngsi-ld:ResourceSpecification:42"
  ],
  "serviceLevelSpecification": [
    "urn:ngsi-ld:ServiceLevelSpecification:adfa42e7-0000-4000-8000-c4399c180231"
  ],
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiModelSpecification); values are placeholders, not real data."
}
```

</details>

#### AiModelSpecification NGSI-v2 normalized Example

Here is an example of a AiModelSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiModelSpecification:9e016f7d-0000-4000-8000-117bdc7efc14",
  "type": "AiModelSpecification",
  "tmfId": {
    "type": "Text",
    "value": "9e016f7d-0000-4000-8000-117bdc7efc14"
  },
  "tmfType": {
    "type": "Text",
    "value": "AiModelSpecification"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative AiModelSpecification (synthetic example generated from the TMF915 schema)."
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
    "value": "Example AiModelSpecification"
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
  "serviceLevelSpecification": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ServiceLevelSpecification:adfa42e7-0000-4000-8000-c4399c180231"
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
    "value": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiModelSpecification); values are placeholders, not real data."
  }
}
```

</details>

#### AiModelSpecification NGSI-LD key-values Example

Here is an example of a AiModelSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiModelSpecification:9e016f7d-0000-4000-8000-117bdc7efc14",
  "type": "AiModelSpecification",
  "tmfId": "9e016f7d-0000-4000-8000-117bdc7efc14",
  "tmfType": "AiModelSpecification",
  "description": "Illustrative AiModelSpecification (synthetic example generated from the TMF915 schema).",
  "isBundle": true,
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example AiModelSpecification",
  "version": "example version",
  "resourceSpecification": [
    "urn:ngsi-ld:ResourceSpecification:42"
  ],
  "serviceLevelSpecification": [
    "urn:ngsi-ld:ServiceLevelSpecification:adfa42e7-0000-4000-8000-c4399c180231"
  ],
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiModelSpecification); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AiModelSpecification/context.jsonld"
  ]
}
```

</details>

#### AiModelSpecification NGSI-LD normalized Example

Here is an example of a AiModelSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiModelSpecification:9e016f7d-0000-4000-8000-117bdc7efc14",
  "type": "AiModelSpecification",
  "tmfId": {
    "type": "Property",
    "value": "9e016f7d-0000-4000-8000-117bdc7efc14"
  },
  "tmfType": {
    "type": "Property",
    "value": "AiModelSpecification"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative AiModelSpecification (synthetic example generated from the TMF915 schema)."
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
    "value": "Example AiModelSpecification"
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
  "serviceLevelSpecification": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ServiceLevelSpecification:adfa42e7-0000-4000-8000-c4399c180231"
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
    "value": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiModelSpecification); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AiModelSpecification/context.jsonld"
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

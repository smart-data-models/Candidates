<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ResourceFunction
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A ResourceFunction is a behavior to transform inputs of any nature into outputs of any nature independently from the way it is provided. (TM Forum TMF664 Resource Function Activation and Configuration 4.0.0, Swagger definition ResourceFunction; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ResourceFunction:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ResourceFunction'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourceFunction:&lt;tmfId&gt;. Identifier of an instance of the resource. Required to be unique within the resource type. Used in URIs as the identifier for specific instances of a type. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/id](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/id)
- `href[string]`: The URI for the object itself. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/href](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/href)
- `category[string]`: Category of the concrete resource. e.g Gold, Silver for MSISDN concrete resource. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/category](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/category)
- `description[string]`: free-text description of the resource. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/description](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/description)
- `endOperatingDate[date-time]`: A date time( DateTime). The date till the resource is operating. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/endOperatingDate](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/endOperatingDate)
- `functionType[string]`: A type of the Resource Function as specified by the provider of the API. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/functionType](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/functionType)
- `name[string]`: A string used to give a name to the resource. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/name](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/name)
- `priority[integer]`: Priority of the Resource Function. Decides what happens in a contention scenario. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/priority](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/priority)
- `resourceVersion[string]`: A field that identifies the specific version of an instance of a resource. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceVersion](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceVersion)
- `role[string]`: Role of the Resource Function. Used when Resource Function is a component of a composite Resource Function and the exact role of the service within the composite is not clear from descriptor/location. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/role](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/role)
- `startOperatingDate[date-time]`: A date time( DateTime). The date from which the resource is operating. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/startOperatingDate](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/startOperatingDate)
- `tmfValue[string]`: Renamed from TMF 'value' (NGSI-LD reserved term). the value of the logical resource. E.g '0746712345' for MSISDN's. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/value](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/value)
- `activationFeature[array]`: Configuration features. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/activationFeature](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/activationFeature)
- `administrativeState[string]`: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/administrativeState](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/administrativeState)
- `attachment[array]`: An attachment by value or by reference. For AttachmentRefOrValue, the attribute type,schemaLocation and referredType are related to the contained entity and not to AttchmentRefOrValue itself. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/attachment](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/attachment)
- `autoModification[array]`: List of the kinds of auto-modifications that are applied to a given network service e.g what can be scaled. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/autoModification](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/autoModification)
- `connectionPoint[array]`: External connection points of the resource function. These are the service access points (SAP) where inputs and outputs of the function are available. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/connectionPoint](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/connectionPoint)
- `connectivity[array]`: Internal connectivity of contained resource functions. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/connectivity](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/connectivity)
- `note[array]`: Extra information about a given entity. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/note](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/note)
- `operationalState[string]`: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/operationalState](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/operationalState)
- `place[object]`: Related Entity reference. A related place defines a place described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the place entity and not the RelatedPlaceRefOrValue class itself. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/place](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/place)
  - `id[string]`: Unique identifier of the place
  - `href[string]`: Unique reference of the place
  - `name[string]`: A user-friendly name for the place, such as Paris Store, London Store, Main Home
  - `role[string]`
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `relatedParty[array]`: Related Entity reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/relatedParty](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/relatedParty)
- `resourceCharacteristic[array]`: Describes a given characteristic of an object or entity through a name/value pair. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceCharacteristic](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceCharacteristic)
- `resourceRelationship[array]`: Linked resources to the one instantiate, such as [bundled] if the resource is a bundle and you want to describe the bundled resources inside this bundle; [reliesOn] if the resource needs another already owned resource to rely on (e.g. an option on an already owned mobile access resource) [targets] or [isTargeted] (depending on the way of expressing the link) for any other kind of links that may be useful. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceRelationship](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceRelationship)
- `resourceSpecification[uri]`: Resources are physical or non-physical components (or some combination of these) within an enterprise's infrastructure or inventory. They are typically consumed or used by services (for example a physical port assigned to a service) or contribute to the realization of a Product (for example, a SIM card). They can be drawn from the Application, Computing and Network domains, and include, for example, Network Elements, software, IT systems, content and information, and technology components. A ResourceSpecification is an abstract base class for representing a generic means for implementing a particular type of Resource. In essence, a ResourceSpecification defines the common attributes and relationships of a set of related Resources, while Resource defines a specific instance that is based on a particular ResourceSpecification. In TMF this is a ResourceSpecificationRef object; here the NGSI-LD id of the referenced ResourceSpecification entity (urn:ngsi-ld:ResourceSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceSpecification](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceSpecification)
- `resourceStatus[string]`: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceStatus](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceStatus)
- `schedule[array]`: This is a reference to a schedule. Allows consumers to schedule modifications to the service at certain times. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/schedule](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/schedule)
- `usageState[string]`: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/usageState](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/usageState)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/@baseType](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/@schemaLocation](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ResourceFunction' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/@type](https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `tmfId`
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
ResourceFunction:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ResourceFunction:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ResourceFunction
      description: NGSI-LD Entity type. It must be equal to 'ResourceFunction'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourceFunction:<tmfId>. Identifier of an instance of the resource. Required to be unique within the resource type. Used in URIs as the identifier for specific instances of a type.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/id
    href:
      type: string
      description: The URI for the object itself.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/href
    category:
      type: string
      description: Category of the concrete resource. e.g Gold, Silver for MSISDN concrete resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/category
    description:
      type: string
      description: free-text description of the resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/description
    endOperatingDate:
      type: string
      format: date-time
      description: A date time( DateTime). The date till the resource is operating
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/endOperatingDate
    functionType:
      type: string
      description: A type of the Resource Function as specified by the provider of the API.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/functionType
    name:
      type: string
      description: A string used to give a name to the resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/name
    priority:
      type: integer
      description: Priority of the Resource Function. Decides what happens in a contention scenario.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/priority
    resourceVersion:
      type: string
      description: A field that identifies the specific version of an instance of a resource.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceVersion
    role:
      type: string
      description: Role of the Resource Function. Used when Resource Function is a component of a composite Resource Function and the exact role of the service within the composite is not clear from descriptor/location.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/role
    startOperatingDate:
      type: string
      format: date-time
      description: A date time( DateTime). The date from which the resource is operating
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/startOperatingDate
    tmfValue:
      type: string
      description: Renamed from TMF 'value' (NGSI-LD reserved term). the value of the logical resource. E.g '0746712345' for MSISDN's
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/value
    activationFeature:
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
                  description: reference id to the target constraint
                href:
                  type: string
                  description: Hyperlink reference to the target constraint
                name:
                  type: string
                  description: Name given to the constraint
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
                  description: When sub-classing, this defines the sub-class entity name
                '@referredType':
                  type: string
                  description: The (class) type of the referred constraint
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
      description: Configuration features
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/activationFeature
    administrativeState:
      type: string
      enum:
      - locked
      - unlocked
      - shutdown
      description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/administrativeState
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
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/attachment
    autoModification:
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
      description: List of the kinds of auto-modifications that are applied to a given network service e.g what can be scaled.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/autoModification
    connectionPoint:
      type: array
      items:
        type: object
        description: Connection point reference. A connection point provides a service access point (SAP) for input and/or output of the resource function.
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
          version:
            type: string
            description: Connection point version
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
      description: External connection points of the resource function. These are the service access points (SAP) where inputs and outputs of the function are available.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/connectionPoint
    connectivity:
      type: array
      items:
        type: object
        description: Resource graph
        required:
        - connection
        properties:
          id:
            type: string
            description: Unique identifier of the resource graph.
          description:
            type: string
            description: Description of the resource graph.
          name:
            type: string
            description: Descriptive name for the resource graph.
          connection:
            type: array
            items:
              type: object
              description: An edge in a resource graph.
              required:
              - associationType
              - endpoint
              properties:
                id:
                  type: string
                  description: Unique identifier for graph edge.
                associationType:
                  type: string
                  description: Association type.
                name:
                  type: string
                  description: Descriptive name for graph edge.
                endpoint:
                  type: array
                  items:
                    type: object
                    description: A vertex in a resource graph.
                    properties:
                      id:
                        type: string
                        description: Unique identifier of a related entity.
                      href:
                        type: string
                        description: Reference of the related entity.
                      isRoot:
                        default: true
                        type: boolean
                        description: 'Directionality: true when endpoint is a source, false when a sink. If true for all endpoints connectivity is bidirectional. Default is true.'
                      name:
                        type: string
                        description: Name of the related entity.
                      connectionPoint:
                        $ref: '#/$defs/ConnectionPointRef'
                        description: The connection point (SAP) of the associated resource function (optional).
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
                  minItems: 1
                  description: Resource graph vertices connected by this edge.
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
            minItems: 1
            description: Resource graph edges.
          graphRelationship:
            type: array
            items:
              type: object
              description: Describes links between resource graphs.
              properties:
                relationshipType:
                  type: string
                  description: Semantic of the relationship.
                resourceGraph:
                  type: object
                  description: A reference to the related resource graph.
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
            description: Relationships to other resource graphs.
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
      description: Internal connectivity of contained resource functions.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/connectivity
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
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/note
    operationalState:
      type: string
      enum:
      - enable
      - disable
      description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/operationalState
    place:
      type: object
      description: Related Entity reference. A related place defines a place described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the place entity and not the RelatedPlaceRefOrValue class itself
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/place
      required:
      - href
      - id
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
          description: A user-friendly name for the place, such as Paris Store, London Store, Main Home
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
    relatedParty:
      type: array
      items:
        type: object
        description: Related Entity reference. A related party defines party or party role linked to a specific entity.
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
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/relatedParty
    resourceCharacteristic:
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
      description: Describes a given characteristic of an object or entity through a name/value pair.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceCharacteristic
    resourceRelationship:
      type: array
      items:
        type: object
        description: Linked resources to the one instantiate, such as [bundled] if the resource is a bundle and you want to describe the bundled resources inside this bundle; [reliesOn] if the resource needs another already owned resource to rely on (e.g. an option on an already owned mobile access resource) [targets] or [isTargeted] (depending on the way of expressing the link) for any other kind of links that may be useful
        required:
        - relationshipType
        - resource
        properties:
          relationshipType:
            type: string
            description: Type of the resource relationship, such as [bundled] if the resource is a bundle and you want to describe the bundled resources inside this bundle; [reliesOn] if the resource needs another already owned resource to rely on (e.g. an option on an already owned mobile access resource) [targets] or [isTargeted] (depending on the way of expressing the link) for any other kind of links that may be useful
          resource:
            type: object
            description: A resource to be created defined by value or existing defined by reference. The polymorphic attributes @type, @schemaLocation & @referredType are related to the product entity and not the RelatedProductRefOrValue class itself
            required:
            - href
            - id
            properties:
              id:
                type: string
                description: Identifier of an instance of the resource. Required to be unique within the resource type. Used in URIs as the identifier for specific instances of a type.
              href:
                type: string
                description: The URI for the object itself.
              category:
                type: string
                description: Category of the concrete resource. e.g Gold, Silver for MSISDN concrete resource
              description:
                type: string
                description: free-text description of the resource
              endOperatingDate:
                type: string
                format: date-time
                description: A date time( DateTime). The date till the resource is operating
              name:
                type: string
                description: A string used to give a name to the resource
              resourceVersion:
                type: string
                description: A field that identifies the specific version of an instance of a resource.
              startOperatingDate:
                type: string
                format: date-time
                description: A date time( DateTime). The date from which the resource is operating
              activationFeature:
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
                description: Configuration features
              administrativeState:
                type: string
                description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
                enum:
                - locked
                - unlocked
                - shutdown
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
                      description: When sub-classing, this defines the sub-class entity name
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
              operationalState:
                type: string
                description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
                enum:
                - enable
                - disable
              place:
                type: object
                description: Related Entity reference. A related place defines a place described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the place entity and not the RelatedPlaceRefOrValue class itself
                required:
                - href
                - id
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
                    description: A user-friendly name for the place, such as Paris Store, London Store, Main Home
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
              relatedParty:
                type: array
                items:
                  type: object
                  description: Related Entity reference. A related party defines party or party role linked to a specific entity.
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
              resourceCharacteristic:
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
                      description: When sub-classing, this defines the sub-class entity name
              resourceRelationship:
                type: array
                items:
                  $ref: '#/$defs/ResourceRelationship'
              resourceSpecification:
                type: object
                description: Resources are physical or non-physical components (or some combination of these) within an enterprise's infrastructure or inventory. They are typically consumed or used by services (for example a physical port assigned to a service) or contribute to the realization of a Product (for example, a SIM card). They can be drawn from the Application, Computing and Network domains, and include, for example, Network Elements, software, IT systems, content and information, and technology components. A ResourceSpecification is an abstract base class for representing a generic means for implementing a particular type of Resource. In essence, a ResourceSpecification defines the common attributes and relationships of a set of related Resources, while Resource defines a specific instance that is based on a particular ResourceSpecification.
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
                    description: When sub-classing, this defines the sub-class entity name
                  '@referredType':
                    type: string
                    description: The actual type of the target instance when needed for disambiguation.
                required:
                - id
              resourceStatus:
                type: string
                description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
                enum:
                - standby
                - alarm
                - available
                - reserved
                - unknown
                - suspended
              usageState:
                type: string
                description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
                enum:
                - idle
                - active
                - busy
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
      description: Linked resources to the one instantiate, such as [bundled] if the resource is a bundle and you want to describe the bundled resources inside this bundle; [reliesOn] if the resource needs another already owned resource to rely on (e.g. an option on an already owned mobile access resource) [targets] or [isTargeted] (depending on the way of expressing the link) for any other kind of links that may be useful
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceRelationship
    resourceSpecification:
      type: string
      format: uri
      description: Resources are physical or non-physical components (or some combination of these) within an enterprise's infrastructure or inventory. They are typically consumed or used by services (for example a physical port assigned to a service) or contribute to the realization of a Product (for example, a SIM card). They can be drawn from the Application, Computing and Network domains, and include, for example, Network Elements, software, IT systems, content and information, and technology components. A ResourceSpecification is an abstract base class for representing a generic means for implementing a particular type of Resource. In essence, a ResourceSpecification defines the common attributes and relationships of a set of related Resources, while Resource defines a specific instance that is based on a particular ResourceSpecification. In TMF this is a ResourceSpecificationRef object; here the NGSI-LD id of the referenced ResourceSpecification entity (urn:ngsi-ld:ResourceSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceSpecification
    resourceStatus:
      type: string
      enum:
      - standby
      - alarm
      - available
      - reserved
      - unknown
      - suspended
      description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/resourceStatus
    schedule:
      type: array
      items:
        type: object
        description: Schedule reference.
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
      description: This is a reference to a schedule. Allows consumers to schedule modifications to the service at certain times.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/schedule
    usageState:
      type: string
      enum:
      - idle
      - active
      - busy
      description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/usageState
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ResourceFunction'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF664_ResourceFunctionActivationConfiguration/blob/v4.0.0/TMF664-ResourceFunctionActivation-v4.0.0.swagger.json#/definitions/ResourceFunction/properties/@type
  type: object
  description: A ResourceFunction is a behavior to transform inputs of any nature into outputs of any nature independently from the way it is provided. (TM Forum TMF664 Resource Function Activation and Configuration 4.0.0, Swagger definition ResourceFunction; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfId
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceFunction/schema.json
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

#### ResourceFunction NGSI-v2 key-values Example

Here is an example of a ResourceFunction in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceFunction:2d8b14f6-0000-4000-8000-0f468b3254fe",
  "type": "ResourceFunction",
  "tmfId": "2d8b14f6-0000-4000-8000-0f468b3254fe",
  "tmfType": "ResourceFunction",
  "category": "example category",
  "description": "Illustrative ResourceFunction (synthetic example generated from the TMF664 schema).",
  "endOperatingDate": "2026-01-15T10:00:00Z",
  "functionType": "example functionType",
  "name": "Example ResourceFunction",
  "priority": 1,
  "resourceVersion": "example resourceVersion",
  "role": "example role",
  "startOperatingDate": "2026-01-15T10:00:00Z",
  "tmfValue": "example value",
  "administrativeState": "locked",
  "operationalState": "enable",
  "resourceSpecification": "urn:ngsi-ld:ResourceSpecification:42",
  "resourceStatus": "standby",
  "usageState": "idle",
  "source": "Synthetic example generated from the TMF664 Resource Function Activation and Configuration 4.0.0 Swagger schema (the specification has no example payload for ResourceFunction); values are placeholders, not real data."
}
```

</details>

#### ResourceFunction NGSI-v2 normalized Example

Here is an example of a ResourceFunction in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceFunction:2d8b14f6-0000-4000-8000-0f468b3254fe",
  "type": "ResourceFunction",
  "tmfId": {
    "type": "Text",
    "value": "2d8b14f6-0000-4000-8000-0f468b3254fe"
  },
  "tmfType": {
    "type": "Text",
    "value": "ResourceFunction"
  },
  "category": {
    "type": "Text",
    "value": "example category"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative ResourceFunction (synthetic example generated from the TMF664 schema)."
  },
  "endOperatingDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "functionType": {
    "type": "Text",
    "value": "example functionType"
  },
  "name": {
    "type": "Text",
    "value": "Example ResourceFunction"
  },
  "priority": {
    "type": "Number",
    "value": 1
  },
  "resourceVersion": {
    "type": "Text",
    "value": "example resourceVersion"
  },
  "role": {
    "type": "Text",
    "value": "example role"
  },
  "startOperatingDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "tmfValue": {
    "type": "Text",
    "value": "example value"
  },
  "administrativeState": {
    "type": "Text",
    "value": "locked"
  },
  "operationalState": {
    "type": "Text",
    "value": "enable"
  },
  "resourceSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:ResourceSpecification:42"
  },
  "resourceStatus": {
    "type": "Text",
    "value": "standby"
  },
  "usageState": {
    "type": "Text",
    "value": "idle"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF664 Resource Function Activation and Configuration 4.0.0 Swagger schema (the specification has no example payload for ResourceFunction); values are placeholders, not real data."
  }
}
```

</details>

#### ResourceFunction NGSI-LD key-values Example

Here is an example of a ResourceFunction in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceFunction:2d8b14f6-0000-4000-8000-0f468b3254fe",
  "type": "ResourceFunction",
  "tmfId": "2d8b14f6-0000-4000-8000-0f468b3254fe",
  "tmfType": "ResourceFunction",
  "category": "example category",
  "description": "Illustrative ResourceFunction (synthetic example generated from the TMF664 schema).",
  "endOperatingDate": "2026-01-15T10:00:00Z",
  "functionType": "example functionType",
  "name": "Example ResourceFunction",
  "priority": 1,
  "resourceVersion": "example resourceVersion",
  "role": "example role",
  "startOperatingDate": "2026-01-15T10:00:00Z",
  "tmfValue": "example value",
  "administrativeState": "locked",
  "operationalState": "enable",
  "resourceSpecification": "urn:ngsi-ld:ResourceSpecification:42",
  "resourceStatus": "standby",
  "usageState": "idle",
  "source": "Synthetic example generated from the TMF664 Resource Function Activation and Configuration 4.0.0 Swagger schema (the specification has no example payload for ResourceFunction); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceFunction/context.jsonld"
  ]
}
```

</details>

#### ResourceFunction NGSI-LD normalized Example

Here is an example of a ResourceFunction in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceFunction:2d8b14f6-0000-4000-8000-0f468b3254fe",
  "type": "ResourceFunction",
  "tmfId": {
    "type": "Property",
    "value": "2d8b14f6-0000-4000-8000-0f468b3254fe"
  },
  "tmfType": {
    "type": "Property",
    "value": "ResourceFunction"
  },
  "category": {
    "type": "Property",
    "value": "example category"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative ResourceFunction (synthetic example generated from the TMF664 schema)."
  },
  "endOperatingDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "functionType": {
    "type": "Property",
    "value": "example functionType"
  },
  "name": {
    "type": "Property",
    "value": "Example ResourceFunction"
  },
  "priority": {
    "type": "Property",
    "value": 1
  },
  "resourceVersion": {
    "type": "Property",
    "value": "example resourceVersion"
  },
  "role": {
    "type": "Property",
    "value": "example role"
  },
  "startOperatingDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "tmfValue": {
    "type": "Property",
    "value": "example value"
  },
  "administrativeState": {
    "type": "Property",
    "value": "locked"
  },
  "operationalState": {
    "type": "Property",
    "value": "enable"
  },
  "resourceSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ResourceSpecification:42"
  },
  "resourceStatus": {
    "type": "Property",
    "value": "standby"
  },
  "usageState": {
    "type": "Property",
    "value": "idle"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF664 Resource Function Activation and Configuration 4.0.0 Swagger schema (the specification has no example payload for ResourceFunction); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceFunction/context.jsonld"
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

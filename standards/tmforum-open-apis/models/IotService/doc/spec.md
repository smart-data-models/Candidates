<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: IotService
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **#TODO (TM Forum TMF914 IoT Service Management Component Suite 4.0.0, Swagger definition IotService; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:IotService:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'IotService'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:IotService:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/id](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/href](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/href)
- `category[string]`: Is it a customer facing or resource facing service. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/category](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/category)
- `description[string]`: Free-text description of the service. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/description](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/description)
- `endDate[date-time]`: Date when the service ends. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/endDate](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/endDate)
- `hasStarted[boolean]`: If TRUE, this Service has already been started. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/hasStarted](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/hasStarted)
- `isBundle[boolean]`: If true, the service is a ServiceBundle which regroup a service hierachy. If false, the service is a 'atomic' service (hierachy leaf). Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/isBundle](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/isBundle)
- `isServiceEnabled[boolean]`: If FALSE and hasStarted is FALSE, this particular Service has NOT been enabled for use - if FALSE and hasStarted is TRUE then the service has failed. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/isServiceEnabled](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/isServiceEnabled)
- `isStateful[boolean]`: If TRUE, this Service can be changed without affecting any other services. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/isStateful](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/isStateful)
- `name[string]`: Name of the service. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/name](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/name)
- `serviceDate[string]`: Date when the service was created (whatever its status). Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceDate](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceDate)
- `serviceType[string]`: Business type of the service. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceType](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceType)
- `startDate[date-time]`: Date when the service starts. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/startDate](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/startDate)
- `startMode[string]`: This attribute is an enumerated integer that indicates how the Service is started, such as: 0: Unknown; 1: Automatically by the managed environment; 2: Automatically by the owning device; 3: Manually by the Provider of the Service; 4: Manually by a Customer of the Provider; 5: Any of the above. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/startMode](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/startMode)
- `dataAccessEndPoint[array]`: This is the endpoint exposed by the IoT Device to authorized users. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/dataAccessEndPoint](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/dataAccessEndPoint)
- `feature[array]`: A list of feature associated with this service. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/feature](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/feature)
- `note[array]`: A list of notes made on this service. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/note](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/note)
- `place[array]`: A list of places (Place [*]). Used to define a place useful for the service (for example a geographical place whre the service is installed). Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/place](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/place)
- `relatedEntity[array]`: A list of related entity in relationship with this service. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/relatedEntity](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/relatedEntity)
- `relatedParty[array]`: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/relatedParty](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/relatedParty)
- `serviceCharacteristic[array]`: A list of characteristics that characterize this service (ServiceCharacteristic [*]). Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceCharacteristic](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceCharacteristic)
- `serviceOrderItem[array]`: A list of service order items related to this service. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceOrderItem](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceOrderItem)
- `serviceRelationship[array]`: A list of service relationships (ServiceRelationship [*]). Describes links with other service(s) in the inventory. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceRelationship](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceRelationship)
- `serviceSpecification[uri]`: The specification from which this service was instantiated. In TMF this is a ServiceSpecificationRef object; here the NGSI-LD id of the referenced ServiceSpecification entity (urn:ngsi-ld:ServiceSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceSpecification](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceSpecification)
- `state[string]`: The life cycle state of the service, such as designed, reserved, active, etc. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/state](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/state)
- `supportingResource[array]`: A list of supporting resources (SupportingResource [*]).Note: only Service of type RFS can be associated with Resources. In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/supportingResource](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/supportingResource)
- `supportingService[array]`: A list of supporting services (SupportingService [*]). A collection of services that support this service (bundling, link CFS to RFS). In TMF this is an array of ServiceRefOrValue objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/supportingService](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/supportingService)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/@baseType](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/@schemaLocation](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'IotService' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/@type](https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/@type)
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
IotService:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:IotService:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - IotService
      description: NGSI-LD Entity type. It must be equal to 'IotService'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:IotService:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/href
    category:
      type: string
      description: Is it a customer facing or resource facing service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/category
    description:
      type: string
      description: Free-text description of the service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/description
    endDate:
      type: string
      format: date-time
      description: Date when the service ends
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/endDate
    hasStarted:
      type: boolean
      description: If TRUE, this Service has already been started
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/hasStarted
    isBundle:
      type: boolean
      description: If true, the service is a ServiceBundle which regroup a service hierachy. If false, the service is a 'atomic' service (hierachy leaf).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/isBundle
    isServiceEnabled:
      type: boolean
      description: If FALSE and hasStarted is FALSE, this particular Service has NOT been enabled for use - if FALSE and hasStarted is TRUE then the service has failed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/isServiceEnabled
    isStateful:
      type: boolean
      description: If TRUE, this Service can be changed without affecting any other services
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/isStateful
    name:
      type: string
      description: Name of the service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/name
    serviceDate:
      type: string
      description: Date when the service was created (whatever its status).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceDate
    serviceType:
      type: string
      description: Business type of the service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceType
    startDate:
      type: string
      format: date-time
      description: Date when the service starts
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/startDate
    startMode:
      type: string
      description: 'This attribute is an enumerated integer that indicates how the Service is started, such as: 0: Unknown; 1: Automatically by the managed environment; 2: Automatically by the owning device; 3: Manually by the Provider of the Service; 4: Manually by a Customer of the Provider; 5: Any of the above'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/startMode
    dataAccessEndPoint:
      type: array
      items:
        type: object
        description: This is the endpoint exposed by the IoT Device to authorized users.
        required:
        - href
        - id
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          apiType:
            type: string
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
          uri:
            type: string
            format: uri
            description: URI for using the data access API
          value:
            type: string
            description: the value of the logical resource. E.g '0746712345' for MSISDN's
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
                          $ref: '#/$defs/CharacteristicRelationship'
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
                        $ref: '#/$defs/TimePeriod'
                        description: The period for which this feature relationship is valid.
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
          note:
            type: array
            items:
              type: object
              description: Extra information about a given entity
              properties:
                id:
                  examples:
                  - - afa9-3d90aaa8da0f
                  type: string
                  description: Identifier of the note within its containing entity
                author:
                  examples:
                  - - Mr. N. Bene
                  type: string
                  description: Author of the note
                date:
                  examples:
                  - - '2020-11-20T08:00:00Z'
                  type: string
                  format: date-time
                  description: Date of the note
                text:
                  examples:
                  - - This is important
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
          resourceRelationship:
            type: array
            items:
              type: object
              description: Linked resources to the one instantiate, such as [bundled] if the resource is a bundle and you want to describe the bundled resources inside this bundle; [reliesOn] if the resource needs another already owned resource to rely on (e.g. an option on an already owned mobile access resource) [targets] or [isTargeted] (depending on the way of expressing the link) for any other kind of links that may be useful
              required:
              - relationshipType
              - resource
              properties:
                id:
                  type: string
                  description: unique identifier
                href:
                  type: string
                  format: uri
                  description: Hyperlink reference
                relationshipType:
                  examples:
                  - bundled
                  type: string
                  description: 'Type of the resource relationship, such as [bundled] if the resource is a bundle and you want to describe the bundled resources inside this bundle; [reliesOn] if the resource needs another already owned resource to rely on (eg: an option on an already owned mobile access resource) [targets] or [isTargeted] (depending on the way of expressing the link) for any other kind of links that may be useful'
                resource:
                  type: object
                  description: Resource is an abstract entity that describes the common set of attributes shared by all concrete resources. The polymorphic attributes @type, @schemaLocation & @referredType are related to the Resource entity and not the related ResourceRefOrValue class itself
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
                      items: {}
                      description: Configuration features
                    administrativeState:
                      $ref: '#/$defs/ResourceAdministrativeStateType'
                      description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
                    attachment:
                      type: array
                      items: {}
                    note:
                      type: array
                      items: {}
                    operationalState:
                      $ref: '#/$defs/ResourceOperationalStateType'
                      description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
                    place:
                      $ref: '#/$defs/RelatedPlaceRefOrValue'
                    relatedParty:
                      type: array
                      items: {}
                    resourceCharacteristic:
                      type: array
                      items: {}
                    resourceRelationship:
                      type: array
                      items: {}
                    resourceSpecification:
                      $ref: '#/$defs/ResourceSpecificationRef'
                    resourceStatus:
                      $ref: '#/$defs/ResourceStatusType'
                      description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
                    usageState:
                      $ref: '#/$defs/ResourceUsageStateType'
                      description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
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
          resourceSpecification:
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
            description: When sub-classing, this defines the sub-class Extensible name
      description: This is the endpoint exposed by the IoT Device to authorized users.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/dataAccessEndPoint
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
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/feature
    note:
      type: array
      items:
        type: object
        description: Extra information about a given entity
        properties:
          id:
            examples:
            - - afa9-3d90aaa8da0f
            type: string
            description: Identifier of the note within its containing entity
          author:
            examples:
            - - Mr. N. Bene
            type: string
            description: Author of the note
          date:
            examples:
            - - '2020-11-20T08:00:00Z'
            type: string
            format: date-time
            description: Date of the note
          text:
            examples:
            - - This is important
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
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/note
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
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/place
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
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/relatedEntity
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
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/relatedParty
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
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceCharacteristic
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
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceOrderItem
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
                      examples:
                      - - afa9-3d90aaa8da0f
                      type: string
                      description: Identifier of the note within its containing entity
                    author:
                      examples:
                      - - Mr. N. Bene
                      type: string
                      description: Author of the note
                    date:
                      examples:
                      - - '2020-11-20T08:00:00Z'
                      type: string
                      format: date-time
                      description: Date of the note
                    text:
                      examples:
                      - - This is important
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
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceRelationship
    serviceSpecification:
      type: string
      format: uri
      description: The specification from which this service was instantiated. In TMF this is a ServiceSpecificationRef object; here the NGSI-LD id of the referenced ServiceSpecification entity (urn:ngsi-ld:ServiceSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/serviceSpecification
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
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/state
    supportingResource:
      type: array
      items:
        type: string
        format: uri
      description: 'A list of supporting resources (SupportingResource [*]).Note: only Service of type RFS can be associated with Resources. In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.'
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/supportingResource
    supportingService:
      type: array
      items:
        type: string
        format: uri
      description: A list of supporting services (SupportingService [*]). A collection of services that support this service (bundling, link CFS to RFS). In TMF this is an array of ServiceRefOrValue objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/supportingService
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''IotService'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF914_IoTServiceComponentSuite/blob/d8feb27048f25dc2a011d4f2e3422410452ba1d0/TMF914-IotService-v4.0.0.swagger.json#/definitions/IotService/properties/@type
  type: object
  description: '#TODO (TM Forum TMF914 IoT Service Management Component Suite 4.0.0, Swagger definition IotService; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IotService/schema.json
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

#### IotService NGSI-v2 key-values Example

Here is an example of a IotService in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotService:0c1035eb-0000-4000-8000-e2b8c79ed714",
  "type": "IotService",
  "tmfId": "0c1035eb-0000-4000-8000-e2b8c79ed714",
  "tmfType": "IotService",
  "category": "example category",
  "description": "Illustrative IotService (synthetic example generated from the TMF914 schema).",
  "endDate": "2026-01-15T10:00:00Z",
  "hasStarted": true,
  "isBundle": true,
  "isServiceEnabled": true,
  "isStateful": true,
  "name": "Example IotService",
  "serviceDate": "2026-01-15T10:00:00Z",
  "serviceType": "example serviceType",
  "startDate": "2026-01-15T10:00:00Z",
  "startMode": "example startMode",
  "serviceSpecification": "urn:ngsi-ld:ServiceSpecification:8e49d8a5-0000-4000-8000-3286d8fc4e72",
  "state": "feasibilityChecked",
  "supportingResource": [
    "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  ],
  "supportingService": [
    "urn:ngsi-ld:Service:5351"
  ],
  "source": "Synthetic example generated from the TMF914 IoT Service Management Component Suite 4.0.0 Swagger schema (the specification has no example payload for IotService); values are placeholders, not real data."
}
```

</details>

#### IotService NGSI-v2 normalized Example

Here is an example of a IotService in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotService:0c1035eb-0000-4000-8000-e2b8c79ed714",
  "type": "IotService",
  "tmfId": {
    "type": "Text",
    "value": "0c1035eb-0000-4000-8000-e2b8c79ed714"
  },
  "tmfType": {
    "type": "Text",
    "value": "IotService"
  },
  "category": {
    "type": "Text",
    "value": "example category"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative IotService (synthetic example generated from the TMF914 schema)."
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
    "value": "Example IotService"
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
    "value": "Synthetic example generated from the TMF914 IoT Service Management Component Suite 4.0.0 Swagger schema (the specification has no example payload for IotService); values are placeholders, not real data."
  }
}
```

</details>

#### IotService NGSI-LD key-values Example

Here is an example of a IotService in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotService:0c1035eb-0000-4000-8000-e2b8c79ed714",
  "type": "IotService",
  "tmfId": "0c1035eb-0000-4000-8000-e2b8c79ed714",
  "tmfType": "IotService",
  "category": "example category",
  "description": "Illustrative IotService (synthetic example generated from the TMF914 schema).",
  "endDate": "2026-01-15T10:00:00Z",
  "hasStarted": true,
  "isBundle": true,
  "isServiceEnabled": true,
  "isStateful": true,
  "name": "Example IotService",
  "serviceDate": "2026-01-15T10:00:00Z",
  "serviceType": "example serviceType",
  "startDate": "2026-01-15T10:00:00Z",
  "startMode": "example startMode",
  "serviceSpecification": "urn:ngsi-ld:ServiceSpecification:8e49d8a5-0000-4000-8000-3286d8fc4e72",
  "state": "feasibilityChecked",
  "supportingResource": [
    "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  ],
  "supportingService": [
    "urn:ngsi-ld:Service:5351"
  ],
  "source": "Synthetic example generated from the TMF914 IoT Service Management Component Suite 4.0.0 Swagger schema (the specification has no example payload for IotService); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IotService/context.jsonld"
  ]
}
```

</details>

#### IotService NGSI-LD normalized Example

Here is an example of a IotService in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotService:0c1035eb-0000-4000-8000-e2b8c79ed714",
  "type": "IotService",
  "tmfId": {
    "type": "Property",
    "value": "0c1035eb-0000-4000-8000-e2b8c79ed714"
  },
  "tmfType": {
    "type": "Property",
    "value": "IotService"
  },
  "category": {
    "type": "Property",
    "value": "example category"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative IotService (synthetic example generated from the TMF914 schema)."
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
    "value": "Example IotService"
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
    "value": "Synthetic example generated from the TMF914 IoT Service Management Component Suite 4.0.0 Swagger schema (the specification has no example payload for IotService); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IotService/context.jsonld"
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

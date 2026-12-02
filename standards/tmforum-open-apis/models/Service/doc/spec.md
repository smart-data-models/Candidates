<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Service
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Service is a base class for defining the Service hierarchy. All Services are characterized as either being possibly visible and usable by a Customer or not. This gives rise to the two subclasses of Service: CustomerFacingService and ResourceFacingService. (TM Forum TMF638 Service Inventory Management 5.0.0, OpenAPI component Service; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.2
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Service:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Service'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Service' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Service:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Free-text description of the service. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/description](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/description)
- `isServiceEnabled[boolean]`: If FALSE and hasStarted is FALSE, this particular Service has NOT been enabled for use - if FALSE and hasStarted is TRUE then the service has failed. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/isServiceEnabled](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/isServiceEnabled)
- `hasStarted[boolean]`: If TRUE, this Service has already been started. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/hasStarted](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/hasStarted)
- `startMode[string]`: This attribute is an enumerated integer that indicates how the Service is started, such as: 0: Unknown; 1: Automatically by the managed environment; 2: Automatically by the owning device; 3: Manually by the Provider of the Service; 4: Manually by a Customer of the Provider; 5: Any of the above. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/startMode](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/startMode)
- `isStateful[boolean]`: If TRUE, this Service can be changed without affecting any other services. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/isStateful](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/isStateful)
- `startDate[date-time]`: Date when the service starts. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/startDate](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/startDate)
- `endDate[date-time]`: Date when the service ends. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/endDate](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/endDate)
- `serviceOrderItem[array]`: A list of service order items related to this service. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceOrderItem](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceOrderItem)
- `note[array]`: A list of notes made on this service. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/note](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/note)
- `serviceType[string]`: Business type of the service. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceType](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceType)
- `isBundle[boolean]`: If true, the service is a ServiceBundle which regroup a service hierachy. If false, the service is a 'atomic' service (hierachy leaf). Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/isBundle](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/isBundle)
- `name[string]`: Name of the service. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/name](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/name)
- `category[string]`: Is it a customer facing or resource facing service. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/category](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/category)
- `feature[array]`: A list of feature associated with this service. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/feature](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/feature)
- `relatedEntity[array]`: A list of related entities in relationship with this service. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/relatedEntity](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/relatedEntity)
- `externalIdentifier[array]`: A list of external identifiers assoicated with this service. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/externalIdentifier](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/externalIdentifier)
- `serviceCharacteristic[array]`: A list of characteristics that characterize this service (ServiceCharacteristic [*]). Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceCharacteristic](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceCharacteristic)
- `serviceRelationship[array]`: A list of service relationships (ServiceRelationship [*]). Describes links with other service(s) in the inventory. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceRelationship](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceRelationship)
- `supportingService[array]`: A list of supporting services (SupportingService [*]). A collection of services that support this service (bundling, link CFS to RFS). In TMF this is an array of ServiceRefOrValue objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/supportingService](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/supportingService)
- `supportingResource[array]`: A list of supporting resources (SupportingResource [*]).Note: only Service of type RFS can be associated with Resources. In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/supportingResource](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/supportingResource)
- `relatedParty[array]`: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/relatedParty](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/relatedParty)
- `place[array]`: A list of places (Place [*]). Used to define a place useful for the service (for example a geographical place whre the service is installed). Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/place](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/place)
- `state[string]`: Valid values for the lifecycle state of the service. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/state](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/state)
- `operatingStatus[string]`: Valid values for the Operating status of the service. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/operatingStatus](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/operatingStatus)
- `serviceSpecification[uri]`: Service specification reference: ServiceSpecification(s) required to realize a ProductSpecification. In TMF this is a ServiceSpecificationRef object; here the NGSI-LD id of the referenced ServiceSpecification entity (urn:ngsi-ld:ServiceSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceSpecification](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceSpecification)
- `serviceDate[string]`: Date when the service was created (whatever its status). Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceDate](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceDate)
- `intent[uri]`: Intent Ref (if Intent already exists) or Value (if Intent be created or its details be presented). In TMF this is a IntentRefOrValue object; here the NGSI-LD id of the referenced Intent entity (urn:ngsi-ld:Intent:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/intent](https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/intent)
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
Service:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Service:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Service
      description: NGSI-LD Entity type. It must be equal to 'Service'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Service'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Service:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: Free-text description of the service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/description
    isServiceEnabled:
      type: boolean
      description: If FALSE and hasStarted is FALSE, this particular Service has NOT been enabled for use - if FALSE and hasStarted is TRUE then the service has failed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/isServiceEnabled
    hasStarted:
      type: boolean
      description: If TRUE, this Service has already been started
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/hasStarted
    startMode:
      type: string
      description: 'This attribute is an enumerated integer that indicates how the Service is started, such as: 0: Unknown; 1: Automatically by the managed environment; 2: Automatically by the owning device; 3: Manually by the Provider of the Service; 4: Manually by a Customer of the Provider; 5: Any of the above'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/startMode
    isStateful:
      type: boolean
      description: If TRUE, this Service can be changed without affecting any other services
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/isStateful
    startDate:
      type: string
      format: date-time
      description: Date when the service starts
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/startDate
    endDate:
      type: string
      format: date-time
      description: Date when the service ends
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/endDate
    serviceOrderItem:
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
        - '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
          serviceOrderHref:
            type: string
            description: Reference of the related entity.
          serviceOrderId:
            type: string
            description: Unique identifier of a related entity.
          itemAction:
            enum:
            - add
            - modify
            - delete
            - noChange
            type: string
            description: action to be performed on the product
          itemId:
            type: string
            description: Identifier of the order item where the service was managed
          role:
            type: string
            description: role of the service order item for this service
      description: A list of service order items related to this service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceOrderItem
    note:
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
            description: Identifier of the note within its containing entity
            examples:
            - afa9-3d90aaa8da0f
          author:
            type: string
            description: Author of the note
            examples:
            - Mr. N. Bene
          date:
            type: string
            format: date-time
            description: Date of the note
            examples:
            - '2020-11-20T08:00:00Z'
          text:
            type: string
            description: Text of the note
            examples:
            - This is important
      description: A list of notes made on this service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/note
    serviceType:
      type: string
      description: Business type of the service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceType
    isBundle:
      type: boolean
      description: If true, the service is a ServiceBundle which regroup a service hierachy. If false, the service is a 'atomic' service (hierachy leaf).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/isBundle
    name:
      type: string
      description: Name of the service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/name
    category:
      type: string
      description: Is it a customer facing or resource facing service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/category
    feature:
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
        - isBundle:
            description: True if this is a feature group. Default is false.
            type: boolean
          featureRelationship:
            type: array
            items:
              type: object
              description: Configuration feature
              properties:
                relationshipType:
                  description: This is the type of the feature relationship.
                  type: string
                  enum:
                  - excluded
                  - includes
                  - may include
                  - requires
                id:
                  description: Unique identifier of the target feature.
                  type: string
                name:
                  description: This is the name of the target feature.
                  type: string
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties:
                    startDateTime: {}
                    endDateTime: {}
          featureCharacteristic:
            description: This is a list of Characteristics for a particular feature.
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
          constraint:
            description: This is a list of feature constraints.
            type: array
            items:
              allOf:
              - allOf:
                - {}
                - {}
                - {}
              - version:
                  type: string
                  description: constraint version
          isEnabled:
            description: True if this feature is enabled. Default is true.
            type: boolean
          id:
            type: string
            description: unique identifier
          name:
            description: This is the name for the feature.
            type: string
      description: A list of feature associated with this service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/feature
    relatedEntity:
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
            type: string
          entity:
            type: object
            description: ''
            anyOf:
            - type: object
              description: Base entity schema for use in TMForum Open-APIs
              x-ngsi:
                type: Property
              allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/Addressable'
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
      description: A list of related entities in relationship with this service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/relatedEntity
    externalIdentifier:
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
        - owner:
            type: string
            description: Name of the external system that owns the entity.
            examples:
            - MagentoCommerce
          externalIdentifierType:
            type: string
            description: Type of the identification, typically would be the type of the entity within the external system
            examples:
            - ProductOrder
          id:
            type: string
            description: identification of the entity within the external system.
      description: A list of external identifiers assoicated with this service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/externalIdentifier
    serviceCharacteristic:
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
                  description: Unique identifier of the characteristic
                relationshipType:
                  type: string
                  description: The type of relationship
      description: A list of characteristics that characterize this service (ServiceCharacteristic [*])
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceCharacteristic
    serviceRelationship:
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
        - serviceRelationshipCharacteristic:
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
          service:
            type: object
            description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Service entity and not the ServiceRefOrValue class itself
            anyOf:
            - allOf:
              - $ref: '#/$defs/Entity'
              - description:
                  description: Free-text description of the service
                  type: string
                isServiceEnabled:
                  type: boolean
                  description: If FALSE and hasStarted is FALSE, this particular Service has NOT been enabled for use - if FALSE and hasStarted is TRUE then the service has failed
                hasStarted:
                  type: boolean
                  description: If TRUE, this Service has already been started
                startMode:
                  type: string
                  description: 'This attribute is an enumerated integer that indicates how the Service is started, such as: 0: Unknown; 1: Automatically by the managed environment; 2: Automatically by the owning device; 3: Manually by the Provider of the Service; 4: Manually by a Customer of the Provider; 5: Any of the above'
                isStateful:
                  type: boolean
                  description: If TRUE, this Service can be changed without affecting any other services
                startDate:
                  type: string
                  format: date-time
                  description: Date when the service starts
                endDate:
                  type: string
                  format: date-time
                  description: Date when the service ends
                serviceOrderItem:
                  type: array
                  description: A list of service order items related to this service
                  items: {}
                note:
                  type: array
                  description: A list of notes made on this service
                  items: {}
                serviceType:
                  description: Business type of the service
                  type: string
                isBundle:
                  description: If true, the service is a ServiceBundle which regroup a service hierachy. If false, the service is a 'atomic' service (hierachy leaf).
                  type: boolean
                name:
                  description: Name of the service
                  type: string
                category:
                  type: string
                  description: Is it a customer facing or resource facing service
                feature:
                  type: array
                  description: A list of feature associated with this service
                  items: {}
                relatedEntity:
                  type: array
                  description: A list of related entities in relationship with this service
                  items: {}
                externalIdentifier:
                  type: array
                  description: A list of external identifiers assoicated with this service
                  items: {}
                serviceCharacteristic:
                  type: array
                  description: A list of characteristics that characterize this service (ServiceCharacteristic [*])
                  items: {}
                serviceRelationship:
                  type: array
                  description: A list of service relationships (ServiceRelationship [*]). Describes links with other service(s) in the inventory.
                  items: {}
                supportingService:
                  type: array
                  description: A list of supporting services (SupportingService [*]). A collection of services that support this service (bundling, link CFS to RFS)
                  items: {}
                supportingResource:
                  type: array
                  description: 'A list of supporting resources (SupportingResource [*]).Note: only Service of type RFS can be associated with Resources'
                  items: {}
                relatedParty:
                  type: array
                  description: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity
                  items: {}
                place:
                  type: array
                  description: A list of places (Place [*]). Used to define a place useful for the service (for example a geographical place whre the service is installed)
                  items: {}
                state:
                  type: string
                  $ref: '#/$defs/ServiceStateType'
                operatingStatus:
                  type: string
                  $ref: '#/$defs/ServiceOperatingStatusType'
                serviceSpecification:
                  $ref: '#/$defs/ServiceSpecificationRef'
                serviceDate:
                  description: Date when the service was created (whatever its status).
                  type: string
                intent:
                  $ref: '#/$defs/IntentRefOrValue'
            - type: object
              description: Service reference, for when Service is used by other entities.
              allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/EntityRef'
          relationshipType:
            type: string
      description: A list of service relationships (ServiceRelationship [*]). Describes links with other service(s) in the inventory.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceRelationship
    supportingService:
      type: array
      items:
        type: string
        format: uri
      description: A list of supporting services (SupportingService [*]). A collection of services that support this service (bundling, link CFS to RFS). In TMF this is an array of ServiceRefOrValue objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/supportingService
    supportingResource:
      type: array
      items:
        type: string
        format: uri
      description: 'A list of supporting resources (SupportingResource [*]).Note: only Service of type RFS can be associated with Resources. In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.'
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/supportingResource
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
      description: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/relatedParty
    place:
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
            type: string
          place:
            type: object
            description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Place entity and not the PlaceRefOrValue class itself
            anyOf:
            - allOf:
              - $ref: '#/$defs/Place'
              - id:
                  type: string
                  description: Unique identifier of the geographic location
                href:
                  type: string
                  description: An URI used to access to the geographic location resource
                '@type':
                  type: string
                  enum:
                  - GeoJsonPoint
                  - GeoJsonMultiPoint
                  - GeoJsonLineString
                  - GeoJsonMultiLineString
                  - GeoJsonPolygon
                  description: The name of the GeoJSON structure used in the geometry attribute
                bbox:
                  type: array
                  description: A bounding box array that contains the geometry. The axes order follows the axes order of the geometry
                  items: {}
            - allOf:
              - $ref: '#/$defs/Place'
              - code:
                  type: string
                  description: 'A code that may be used for some addressing schemes eg: [ANSI T1.253-1999]'
                creationDate:
                  type: string
                  format: date-time
                  description: Date and time when the GeographicSite was created
                description:
                  type: string
                  description: Text describing additional information regarding the site
                status:
                  type: string
                  description: The condition of the GeographicSite, such as planned, underConstruction, cancelled, active, inactive, former
                relatedParty:
                  type: array
                  items: {}
                externalIdentifier:
                  type: array
                  items: {}
                calendar:
                  type: array
                  items: {}
                place:
                  type: array
                  items: {}
                siteRelationship:
                  type: array
                  items: {}
            - allOf:
              - $ref: '#/$defs/Place'
              - city:
                  type: string
                  description: City that the address is in
                country:
                  type: string
                  description: Country that the address is in
                locality:
                  type: string
                  description: An area of defined or undefined boundaries within a local authority or other legislatively defined area, usually rural or semi rural in nature. [ANZLIC-STREET], or a suburb, a bounded locality within a city, town or shire principally of urban character [ANZLICSTREET]
                postcode:
                  type: string
                  description: descriptor for a postal delivery area, used to speed and simplify the delivery of mail (also know as zipcode)
                stateOrProvince:
                  type: string
                  description: the State or Province that the address is in
                streetName:
                  type: string
                  description: Name of the street or other street type
                streetNr:
                  type: string
                  description: Number identifying a specific property on a public street. It may be combined with streetNrLast for ranged addresses
                streetNrLast:
                  type: string
                  description: Last number in a range of street numbers allocated to a property
                streetNrLastSuffix:
                  type: string
                  description: Last street number suffix for a ranged address
                streetNrSuffix:
                  type: string
                  description: the first street number suffix
                streetSuffix:
                  type: string
                  description: A modifier denoting a relative direction
                streetType:
                  type: string
                  description: alley, avenue, boulevard, brae, crescent, drive, highway, lane, terrace, parade, place, tarn, way, wharf
                countryCode:
                  type: array
                  items: {}
                  description: Country codes are short alphabetic or numeric geographical codes (geocodes) developed to represent countries and dependent areas, for use in data processing and communications. Several different systems have been developed to do this. The term country code frequently refers to ISO 3166-1 alpha-2 or international dialing codes, the E.164 country calling codes.
                externalIdentifier:
                  type: array
                  items: {}
                geographicLocation:
                  $ref: '#/$defs/GeographicLocationRefOrValue'
                geographicSubAddress:
                  type: array
                  items: {}
                geographicAddressType:
                  type: string
                  description: Classification of the address, e.g., residential, industrial
            - type: object
              description: Place reference.
              allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/EntityRef'
      description: A list of places (Place [*]). Used to define a place useful for the service (for example a geographical place whre the service is installed)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/place
    state:
      enum:
      - feasibilityChecked
      - designed
      - reserved
      - inactive
      - active
      - terminated
      - suspended
      type: string
      description: Valid values for the lifecycle state of the service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/state
    operatingStatus:
      enum:
      - pending
      - configured
      - starting
      - running
      - degraded
      - failed
      - limited
      - stopping
      - stopped
      - unknown
      type: string
      description: Valid values for the Operating status of the service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/operatingStatus
    serviceSpecification:
      type: string
      format: uri
      description: 'Service specification reference: ServiceSpecification(s) required to realize a ProductSpecification. In TMF this is a ServiceSpecificationRef object; here the NGSI-LD id of the referenced ServiceSpecification entity (urn:ngsi-ld:ServiceSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.'
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceSpecification
    serviceDate:
      type: string
      description: Date when the service was created (whatever its status).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/serviceDate
    intent:
      type: string
      format: uri
      description: Intent Ref (if Intent already exists) or Value (if Intent be created or its details be presented). In TMF this is a IntentRefOrValue object; here the NGSI-LD id of the referenced Intent entity (urn:ngsi-ld:Intent:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF638_ServiceInventory/blob/v5.0.0/TMF638-Service_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Service/properties/intent
  type: object
  description: 'Service is a base class for defining the Service hierarchy. All Services are characterized as either being possibly visible and usable by a Customer or not. This gives rise to the two subclasses of Service: CustomerFacingService and ResourceFacingService. (TM Forum TMF638 Service Inventory Management 5.0.0, OpenAPI component Service; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)'
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.2
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Service/schema.json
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

#### Service NGSI-v2 key-values Example

Here is an example of a Service in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Service:5351",
  "type": "Service",
  "tmfId": "5351",
  "serviceType": "Cloud",
  "name": "vCPE serial 1355615",
  "description": "Instantiation of vCPE",
  "state": "active",
  "category": "CFS",
  "isServiceEnabled": true,
  "hasStarted": true,
  "startMode": "1",
  "isStateful": true,
  "serviceDate": "2018-01-15T12:26:11.747Z",
  "startDate": "2018-01-15T12:26:11.747Z",
  "serviceSpecification": "urn:ngsi-ld:ServiceSpecification:1212",
  "feature": [
    {
      "id": "Feat1",
      "isEnabled": true,
      "name": "ElasticBandwith",
      "featureCharacteristic": [
        {
          "id": "45gh-fg",
          "name": "isCapped",
          "value": true,
          "valueType": "boolean",
          "@type": "BooleanCharacteristic"
        }
      ],
      "@type": "Feature"
    }
  ],
  "serviceCharacteristic": [
    {
      "id": "452-gh6",
      "name": "vCPE",
      "valueType": "object",
      "value": {
        "@type": "VCPE",
        "@schemaLocation": "http://my.schemas/VCPE.schema.json",
        "vCPE_IP": "193.218.236.21",
        "MaxTxRate": 300,
        "TransmitPower": "11 dBm",
        "maxTream": "OFF"
      },
      "@type": "ObjectCharacteristic"
    }
  ],
  "serviceRelationship": [
    {
      "relationshipType": "DependentOn",
      "serviceRelationshipCharacteristic": [
        {
          "id": "126",
          "name": "CrossRef",
          "value": "44-11-h",
          "valueType": "string",
          "@type": "StringCharacteristic"
        }
      ],
      "service": {
        "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/5645",
        "id": "5645",
        "@type": "ServiceRef",
        "@referredType": "Service"
      },
      "@type": "ServiceRelationship"
    }
  ],
  "supportingService": [
    "urn:ngsi-ld:Service:5885"
  ],
  "relatedParty": [
    {
      "role": "user",
      "partyOrPartyRole": {
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
        "id": "456",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    }
  ],
  "serviceOrderItem": [
    {
      "serviceOrderHref": "https://mycsp.com:8080/tmf-api/serviceOrdering/v5/serviceOrder/42",
      "serviceOrderId": "42",
      "role": "initiator",
      "@referredType": "ServiceOrderItem",
      "@type": "RelatedServiceOrderItem",
      "itemId": "1",
      "itemAction": "add"
    }
  ],
  "place": [
    {
      "role": "InstallationAddress",
      "@type": "RelatedPlaceRefOrValue",
      "place": {
        "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/2435",
        "id": "2435",
        "name": "Customer primary location",
        "@type": "GeographicAddress",
        "@referredType": "GeographicAddress"
      }
    }
  ],
  "note": [
    {
      "id": "77456",
      "author": "customer care agent",
      "date": "2018-01-15T12:26:11.748Z",
      "text": "This service was installed automatically, no issues were noted in testing.",
      "@type": "Note"
    }
  ],
  "tmfType": "Service",
  "supportingResource": [
    "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  ],
  "source": "Adapted from the example payload 'Service_retrieve_example_response' of the TMF638 Service Inventory Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids; misspelt keys featureCharacteritic and ServiceRelationshipCharacteristic corrected; supportingResource (not in the TMF example) added, pointing to the Resource example."
}
```

</details>

#### Service NGSI-v2 normalized Example

Here is an example of a Service in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Service:5351",
  "type": "Service",
  "tmfId": {
    "type": "Text",
    "value": "5351"
  },
  "serviceType": {
    "type": "Text",
    "value": "Cloud"
  },
  "name": {
    "type": "Text",
    "value": "vCPE serial 1355615"
  },
  "description": {
    "type": "Text",
    "value": "Instantiation of vCPE"
  },
  "state": {
    "type": "Text",
    "value": "active"
  },
  "category": {
    "type": "Text",
    "value": "CFS"
  },
  "isServiceEnabled": {
    "type": "Boolean",
    "value": true
  },
  "hasStarted": {
    "type": "Boolean",
    "value": true
  },
  "startMode": {
    "type": "Text",
    "value": "1"
  },
  "isStateful": {
    "type": "Boolean",
    "value": true
  },
  "serviceDate": {
    "type": "Text",
    "value": "2018-01-15T12:26:11.747Z"
  },
  "startDate": {
    "type": "DateTime",
    "value": "2018-01-15T12:26:11.747Z"
  },
  "serviceSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:ServiceSpecification:1212"
  },
  "feature": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "Feat1",
        "isEnabled": true,
        "name": "ElasticBandwith",
        "featureCharacteristic": [
          {
            "id": "45gh-fg",
            "name": "isCapped",
            "value": true,
            "valueType": "boolean",
            "@type": "BooleanCharacteristic"
          }
        ],
        "@type": "Feature"
      }
    ]
  },
  "serviceCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "452-gh6",
        "name": "vCPE",
        "valueType": "object",
        "value": {
          "@type": "VCPE",
          "@schemaLocation": "http://my.schemas/VCPE.schema.json",
          "vCPE_IP": "193.218.236.21",
          "MaxTxRate": 300,
          "TransmitPower": "11 dBm",
          "maxTream": "OFF"
        },
        "@type": "ObjectCharacteristic"
      }
    ]
  },
  "serviceRelationship": {
    "type": "StructuredValue",
    "value": [
      {
        "relationshipType": "DependentOn",
        "serviceRelationshipCharacteristic": [
          {
            "id": "126",
            "name": "CrossRef",
            "value": "44-11-h",
            "valueType": "string",
            "@type": "StringCharacteristic"
          }
        ],
        "service": {
          "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/5645",
          "id": "5645",
          "@type": "ServiceRef",
          "@referredType": "Service"
        },
        "@type": "ServiceRelationship"
      }
    ]
  },
  "supportingService": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Service:5885"
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "user",
        "partyOrPartyRole": {
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
          "id": "456",
          "@type": "PartyRef",
          "@referredType": "Individual"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      }
    ]
  },
  "serviceOrderItem": {
    "type": "StructuredValue",
    "value": [
      {
        "serviceOrderHref": "https://mycsp.com:8080/tmf-api/serviceOrdering/v5/serviceOrder/42",
        "serviceOrderId": "42",
        "role": "initiator",
        "@referredType": "ServiceOrderItem",
        "@type": "RelatedServiceOrderItem",
        "itemId": "1",
        "itemAction": "add"
      }
    ]
  },
  "place": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "InstallationAddress",
        "@type": "RelatedPlaceRefOrValue",
        "place": {
          "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/2435",
          "id": "2435",
          "name": "Customer primary location",
          "@type": "GeographicAddress",
          "@referredType": "GeographicAddress"
        }
      }
    ]
  },
  "note": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "77456",
        "author": "customer care agent",
        "date": "2018-01-15T12:26:11.748Z",
        "text": "This service was installed automatically, no issues were noted in testing.",
        "@type": "Note"
      }
    ]
  },
  "tmfType": {
    "type": "Text",
    "value": "Service"
  },
  "supportingResource": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Service_retrieve_example_response' of the TMF638 Service Inventory Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids; misspelt keys featureCharacteritic and ServiceRelationshipCharacteristic corrected; supportingResource (not in the TMF example) added, pointing to the Resource example."
  }
}
```

</details>

#### Service NGSI-LD key-values Example

Here is an example of a Service in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Service:5351",
  "type": "Service",
  "tmfId": "5351",
  "serviceType": "Cloud",
  "name": "vCPE serial 1355615",
  "description": "Instantiation of vCPE",
  "state": "active",
  "category": "CFS",
  "isServiceEnabled": true,
  "hasStarted": true,
  "startMode": "1",
  "isStateful": true,
  "serviceDate": "2018-01-15T12:26:11.747Z",
  "startDate": "2018-01-15T12:26:11.747Z",
  "serviceSpecification": "urn:ngsi-ld:ServiceSpecification:1212",
  "feature": [
    {
      "id": "Feat1",
      "isEnabled": true,
      "name": "ElasticBandwith",
      "featureCharacteristic": [
        {
          "id": "45gh-fg",
          "name": "isCapped",
          "value": true,
          "valueType": "boolean",
          "@type": "BooleanCharacteristic"
        }
      ],
      "@type": "Feature"
    }
  ],
  "serviceCharacteristic": [
    {
      "id": "452-gh6",
      "name": "vCPE",
      "valueType": "object",
      "value": {
        "@type": "VCPE",
        "@schemaLocation": "http://my.schemas/VCPE.schema.json",
        "vCPE_IP": "193.218.236.21",
        "MaxTxRate": 300,
        "TransmitPower": "11 dBm",
        "maxTream": "OFF"
      },
      "@type": "ObjectCharacteristic"
    }
  ],
  "serviceRelationship": [
    {
      "relationshipType": "DependentOn",
      "serviceRelationshipCharacteristic": [
        {
          "id": "126",
          "name": "CrossRef",
          "value": "44-11-h",
          "valueType": "string",
          "@type": "StringCharacteristic"
        }
      ],
      "service": {
        "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/5645",
        "id": "5645",
        "@type": "ServiceRef",
        "@referredType": "Service"
      },
      "@type": "ServiceRelationship"
    }
  ],
  "supportingService": [
    "urn:ngsi-ld:Service:5885"
  ],
  "relatedParty": [
    {
      "role": "user",
      "partyOrPartyRole": {
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
        "id": "456",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    }
  ],
  "serviceOrderItem": [
    {
      "serviceOrderHref": "https://mycsp.com:8080/tmf-api/serviceOrdering/v5/serviceOrder/42",
      "serviceOrderId": "42",
      "role": "initiator",
      "@referredType": "ServiceOrderItem",
      "@type": "RelatedServiceOrderItem",
      "itemId": "1",
      "itemAction": "add"
    }
  ],
  "place": [
    {
      "role": "InstallationAddress",
      "@type": "RelatedPlaceRefOrValue",
      "place": {
        "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/2435",
        "id": "2435",
        "name": "Customer primary location",
        "@type": "GeographicAddress",
        "@referredType": "GeographicAddress"
      }
    }
  ],
  "note": [
    {
      "id": "77456",
      "author": "customer care agent",
      "date": "2018-01-15T12:26:11.748Z",
      "text": "This service was installed automatically, no issues were noted in testing.",
      "@type": "Note"
    }
  ],
  "tmfType": "Service",
  "supportingResource": [
    "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  ],
  "source": "Adapted from the example payload 'Service_retrieve_example_response' of the TMF638 Service Inventory Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids; misspelt keys featureCharacteritic and ServiceRelationshipCharacteristic corrected; supportingResource (not in the TMF example) added, pointing to the Resource example.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Service/context.jsonld"
  ]
}
```

</details>

#### Service NGSI-LD normalized Example

Here is an example of a Service in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Service:5351",
  "type": "Service",
  "tmfId": {
    "type": "Property",
    "value": "5351"
  },
  "serviceType": {
    "type": "Property",
    "value": "Cloud"
  },
  "name": {
    "type": "Property",
    "value": "vCPE serial 1355615"
  },
  "description": {
    "type": "Property",
    "value": "Instantiation of vCPE"
  },
  "state": {
    "type": "Property",
    "value": "active"
  },
  "category": {
    "type": "Property",
    "value": "CFS"
  },
  "isServiceEnabled": {
    "type": "Property",
    "value": true
  },
  "hasStarted": {
    "type": "Property",
    "value": true
  },
  "startMode": {
    "type": "Property",
    "value": "1"
  },
  "isStateful": {
    "type": "Property",
    "value": true
  },
  "serviceDate": {
    "type": "Property",
    "value": "2018-01-15T12:26:11.747Z"
  },
  "startDate": {
    "type": "Property",
    "value": "2018-01-15T12:26:11.747Z"
  },
  "serviceSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ServiceSpecification:1212"
  },
  "feature": {
    "type": "Property",
    "value": [
      {
        "id": "Feat1",
        "isEnabled": true,
        "name": "ElasticBandwith",
        "featureCharacteristic": [
          {
            "id": "45gh-fg",
            "name": "isCapped",
            "value": true,
            "valueType": "boolean",
            "@type": "BooleanCharacteristic"
          }
        ],
        "@type": "Feature"
      }
    ]
  },
  "serviceCharacteristic": {
    "type": "Property",
    "value": [
      {
        "id": "452-gh6",
        "name": "vCPE",
        "valueType": "object",
        "value": {
          "@type": "VCPE",
          "@schemaLocation": "http://my.schemas/VCPE.schema.json",
          "vCPE_IP": "193.218.236.21",
          "MaxTxRate": 300,
          "TransmitPower": "11 dBm",
          "maxTream": "OFF"
        },
        "@type": "ObjectCharacteristic"
      }
    ]
  },
  "serviceRelationship": {
    "type": "Property",
    "value": [
      {
        "relationshipType": "DependentOn",
        "serviceRelationshipCharacteristic": [
          {
            "id": "126",
            "name": "CrossRef",
            "value": "44-11-h",
            "valueType": "string",
            "@type": "StringCharacteristic"
          }
        ],
        "service": {
          "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/5645",
          "id": "5645",
          "@type": "ServiceRef",
          "@referredType": "Service"
        },
        "@type": "ServiceRelationship"
      }
    ]
  },
  "supportingService": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Service:5885"
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "user",
        "partyOrPartyRole": {
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
          "id": "456",
          "@type": "PartyRef",
          "@referredType": "Individual"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      }
    ]
  },
  "serviceOrderItem": {
    "type": "Property",
    "value": [
      {
        "serviceOrderHref": "https://mycsp.com:8080/tmf-api/serviceOrdering/v5/serviceOrder/42",
        "serviceOrderId": "42",
        "role": "initiator",
        "@referredType": "ServiceOrderItem",
        "@type": "RelatedServiceOrderItem",
        "itemId": "1",
        "itemAction": "add"
      }
    ]
  },
  "place": {
    "type": "Property",
    "value": [
      {
        "role": "InstallationAddress",
        "@type": "RelatedPlaceRefOrValue",
        "place": {
          "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/2435",
          "id": "2435",
          "name": "Customer primary location",
          "@type": "GeographicAddress",
          "@referredType": "GeographicAddress"
        }
      }
    ]
  },
  "note": {
    "type": "Property",
    "value": [
      {
        "id": "77456",
        "author": "customer care agent",
        "date": "2018-01-15T12:26:11.748Z",
        "text": "This service was installed automatically, no issues were noted in testing.",
        "@type": "Note"
      }
    ]
  },
  "tmfType": {
    "type": "Property",
    "value": "Service"
  },
  "supportingResource": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Service_retrieve_example_response' of the TMF638 Service Inventory Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids; misspelt keys featureCharacteritic and ServiceRelationshipCharacteristic corrected; supportingResource (not in the TMF example) added, pointing to the Resource example."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Service/context.jsonld"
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

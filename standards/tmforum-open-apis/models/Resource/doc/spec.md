<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Resource
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Resource is an abstract entity that describes the common set of attributes shared by all concrete resources (e.g. TPE, EQUIPMENT) in the inventory. (TM Forum TMF639 Resource Inventory Management 5.0.0, OpenAPI component Resource, with the attributes of its sub-classes LogicalResource, PhysicalResource, SoftwareResource, ResourceFunction flattened in; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.2
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Resource:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Resource'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Resource' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Resource:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: free-text description of the resource. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/description](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/description)
- `name[string]`: the name of the resource. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/name](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/name)
- `creationDate[date-time]`: The point in time when the resource was created. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/creationDate](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/creationDate)
- `startOperatingDate[date-time]`: The point in time from which the resource is operating. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/startOperatingDate](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/startOperatingDate)
- `endOperatingDate[date-time]`: The point in time till the resource is operating. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/endOperatingDate](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/endOperatingDate)
- `operationalState[string]`: Value enumeration for the 'resourceOperationalState' of a Resource; the operational state attribute (defined by ITU-T X.731/ITU-T M.3701) tracks whether or not the resource is installed and working; it is single valued and read-only by management functions; defined values: 'disabled': The resource is totally inoperable and unable to provide service to the user(s); 'enabled': The resource is partially or fully operable and available for use. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/operationalState](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/operationalState)
- `usageState[string]`: Value enumeration for the 'resourceUsageState' of a Resource; the usage state attribute (defined by ITU-T X.731/ITU-T M.3701) tracks whether the resource is currently in use and if it can accept additional users or not; it is single-valued and read-only by management functions; defined values: 'idle': The resource is not currently in use; 'active': The resource is in use, and has sufficient spare operating capacity to provide for additional users simultaneously; 'busy': The resource is in use, but it has no spare operating capacity to provide for additional users at this instant. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/usageState](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/usageState)
- `administrativeState[string]`: Value enumeration for the 'resourceAdministrativeState' of a Resource; the administrative state attribute (defined by ITU-T X.731/ITU-T M.3701) represents permission to use ('unlocked') or prohibition against using ('locked') the resource imposed through the management services; it is single valued and read-write by management functions; defined values: 'locked': The resource is administratively prohibited from performing services for its users; 'shutdown': Use of the resource is administratively permitted to existing instances of use only. While the system remains in the shutting down state the manager may at any time cause the managed object to revert to the unlocked state; 'unlocked': The resource is administratively permitted to perform services for its users; this is independent of its inherent operability. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/administrativeState](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/administrativeState)
- `lifecycleState[string]`: Value enumeration for the 'resourceLifecycleState' of a Resource; the lifecycle state attribute (defined by ITU-T X.731/ITU-T M.3701) represents the planned and tracked state of a physical or logical resource; it is single valued and read-write by management functions; defined values: 'planned', 'installed', 'pendingRemoval'. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/lifecycleState](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/lifecycleState)
- `alarmStatus[array]`: Value enumeration for the 'resourceAlarmStatus' of a Resource; the alarm status attribute (defined by ITU-T X.731/ITU-T M.3701) represents the severity status of fault for a resource; it is multi-valued and read-only by management functions, each value represents an existing severity; defined values: 'underRepair': The resource is currently being repaired; 'critical': One or more critical alarms indicating a fault have been detected in the resource, and have not been cleared; 'major': One or more major alarms indicating a fault have been detected in the resource, and have not yet been cleared; 'minor': One or more minor alarms indicating a fault have been detected in the resource, and have not yet been cleared; 'alarmOutstanding': One or more alarms have been detected in the resource. The condition may or may not be disabling. If the operational state is 'enabled', additional attributes, particular to the managed object class, may indicate the nature and cause of the condition and the services that are affected. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/alarmStatus](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/alarmStatus)
- `proceduralStatus[string]`: Value enumeration for the 'resourceProceduralStatus' of a Resource; the procedural status attribute (defined by ITU-T X.731/ITU-T M.3701) represents a sequence of phases through which the resource needs to progress; it is single valued and read-only by management functions; defined values: 'initializationRequired': The resource requires initialization to be invoked by the manager before it can perform its normal functions, and this procedure has not been initiated. The manager may be able to invoke such initialization through an action. The operational state is 'disabled'; 'notInitialized': The resource requires initialization before it can perform its normal functions, and this procedure has not been initiated. The resource initializes itself autonomously, but the operational state may be either 'disabled' or 'enabled', depending upon the managed object class definition; 'initializing': The resource requires initialization before it can perform its normal functions, and this procedure has been initiated but is not yet complete. The operational state may be 'disabled' or 'enabled', depending upon the managed object class definition; 'reporting': The resource has completed some processing operation and is notifying the results of the operation, e.g., a test process is sending its results. The operational state is 'enabled'; 'terminating': The resource is in a termination phase. If the resource does not reinitialize itself autonomously, the operational state is 'disabled'. Otherwise, the operational state may be either 'disabled' or 'enabled', depending upon the managed object class definition. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/proceduralStatus](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/proceduralStatus)
- `availabilityStatus[string]`: Value enumeration for the 'resourceAvailabilityStatus' of a Resource; the availability status attribute (defined by ITU-T X.731/ITU-T M.3701) represents the availability of the resource for either carrying service or for being in other states, such as in testing; it is single valued and read-only by management functions; defined values: 'inTest': The resource is undergoing a test procedure. If the administrative state is 'locked' or 'shuttingDown', then normal users are precluded from using the resource, and the controlStatus attribute has the value 'reservedForTest'. Tests that do not exclude additional users can be present in any operational or administrative state but the 'reservedForTest' condition should not be present; 'failed': The resource has an internal fault that prevents it from operating. The operational state is 'disabled'; 'powerOff': The resource requires power to be applied and is not powered on. The operational state is 'disabled'; 'online': The resource is available for use. The operational state is 'enabled'; 'offline': The resource requires a routine operation to be performed to place it on line and make it available for use. The operation may be manual or automatic, or both. The operational state is 'disabled'; 'offDuty': The resource has been made inactive by an internal control process in accordance with a predetermined time schedule. Under normal conditions the control process can be expected to reactivate the resource at some scheduled time, and it is therefore considered to be optional. The operational state is 'enabled' or 'disabled'; 'dependency': The resource cannot operate because some other resource on which it depends (i.e., a resource not represented by the same managed object) is unavailable. The operational state is 'disabled'; 'degraded': The service available from the resource is degraded in some respect, such as in speed or operating capacity. Failure of a test or an unacceptable performance measurement has established that some or all services are not functional or are degraded due to the presence of a defect. However, the resource remains available for service, either because some services are satisfactory or because degraded service is preferable to no service at all. Object specific attributes may be defined to represent further information indicating, for example, which services are not functional and the nature of the degradation. The operational state is 'enabled'; 'notInstalled': The resource represented by the managed object is not present, or is incomplete. The operational state is 'disabled'; 'logFull': This indicates a log full condition, which means that the maximum capacity of the log has been reached. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/availabilityStatus](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/availabilityStatus)
- `controlStatus[string]`: Value enumeration for the 'resourceControlStatus' of a Resource; the control status attribute (defined by ITU-T X.731/ITU-T M.3701) indicates that the resource is under some kind of control; it is single valued and read-only by management functions; defined values: 'subjectToTest': The resource is available to normal users, but tests may be conducted on it simultaneously at unpredictable times, which may cause it to exhibit unusual characteristics to users; 'partOfServicesLocked': This value indicates whether a manager has administratively restricted a particular part of a service from the user(s) of a resource. The administrative state is 'unlocked'. Examples are incoming service barred, outgoing service barred, write locked by media key, read locked; 'reservedForTest': The resource has been made administratively unavailable to normal users because it is undergoing a test procedure. The administrative state is 'locked'; 'suspended': Service has been administratively suspended to the users of the resource. The resource may retain knowledge of current users and/or requests for usage, depending upon the managed object class definition, but does not resume performing services until the suspended condition is revoked. The administrative state is 'unlocked'. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/controlStatus](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/controlStatus)
- `unknownStatus[boolean]`: The unknown status attribute (defined by ITU-T X.731/ITU-T M.3701) indicate that the state of the resource represented by the managed object is unknown. It is single valued and read-only by management functions. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/unknownStatus](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/unknownStatus)
- `allocationStatus[string]`: Values for the 'allocationStatus' of a Resource; for example: 'available', 'reserved', 'allocated' and 'partiallyAllocated'. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/allocationStatus](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/allocationStatus)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/validFor](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `note[array]`: A list of notes associated with this resource. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/note](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/note)
- `resourceOrderItem[array]`: A list of resource order items related to this resource. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceOrderItem](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceOrderItem)
- `place[array]`: A list of references to places related to this Resource, differentiated by their role (e.g., installation place, usage place). Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/place](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/place)
- `relatedParty[array]`: A list of Parties or PartyRoles related to this resource, differentiated by their role (e.g., owner, user, installer). Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/relatedParty](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/relatedParty)
- `supportingResource[array]`: A collection of resources that support this resource (bundling, link ResourceSpecification). In TMF this is an array of ResourceRefOrValue objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/supportingResource](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/supportingResource)
- `resourceRelationship[array]`: A list of relationships between this resource and other resources, differentiated by relationshipType. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceRelationship](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceRelationship)
- `resourceCharacteristic[array]`: A list of Characteristics of this resource. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceCharacteristic](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceCharacteristic)
- `attachment[array]`: A list of references to attachments associated with this resource. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/attachment](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/attachment)
- `resourceSpecification[uri]`: Resources are physical or non-physical components (or some combination of these) within an enterprise's infrastructure or inventory. They are typically consumed or used by services (for example a physical port assigned to a service) or contribute to the realization of a Product (for example, a SIM card). They can be drawn from the Application, Computing and Network domains, and include, for example, Network Elements, software, IT systems, content and information, and technology components. A ResourceSpecification is an abstract base class for representing a generic means for implementing a particular type of Resource. In essence, a ResourceSpecification defines the common attributes and relationships of a set of related Resources, while Resource defines a specific instance that is based on a particular ResourceSpecification. In TMF this is a ResourceSpecificationRef object; here the NGSI-LD id of the referenced ResourceSpecification entity (urn:ngsi-ld:ResourceSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceSpecification](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceSpecification)
- `resourceVersion[string]`: A field that identifies the specific version of an instance of a resource. NOTE: At some point in the future (v6) this will be aligned with the new Version pattern, and then this property would need to be renamed to **version**. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceVersion](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceVersion)
- `activationFeature[array]`: Configuration features; see TMF664 Resource Function Activation API. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/activationFeature](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/activationFeature)
- `intent[uri]`: Intent reference, for when Intent is used by other entities. In TMF this is a IntentRef object; here the NGSI-LD id of the referenced Intent entity (urn:ngsi-ld:Intent:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/intent](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/intent)
- `externalIdentifier[array]`: An identification of this resource that is owned by or originates in a software system different from the current system. The structure identifies the system itself, the nature of the resource within the system and the unique ID of the resource within the system. It is anticipated that multiple external IDs can be held for a single resource, e.g. if the resource passed through multiple systems on the way to the current system. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/externalIdentifier](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/externalIdentifier)
- `tmfValue[string]`: Renamed from TMF 'value' (NGSI-LD reserved term). Only for TMF sub-class LogicalResource (flattened into Resource; set tmfType accordingly). the value of the logical resource. E.g '0746712345' for MSISDN's. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/LogicalResource/properties/value](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/LogicalResource/properties/value)
- `manufactureDate[date-time]`: Only for TMF sub-class PhysicalResource (flattened into Resource; set tmfType accordingly). This is a string attribute that defines the date of manufacture of this item in the ISO 8601 date time standard format. This is an optional attribute. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/manufactureDate](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/manufactureDate)
- `standbyStatus[string]`: Only for TMF sub-class PhysicalResource (flattened into Resource; set tmfType accordingly). Value enumeration for the 'resourceStandbyStatus' of a Resource; the standby status attribute (defined by ITU-T X.731/ITU-T M.3701) represents the working mode for standby objects, i.e. whether it is providing service or standby as a back-up resource; it is single valued and read-only by management functions; defined values: 'hotStandby': The resource is not providing service, but is operating in synchronism with another resource that is to be backed-up (e.g., a computer shadowing another computer). A resource with a hot standby status will be immediately able to take over the role of the resource to be backed up, without the need for initialization activity, and will contain the same information as the resource to be backed up; 'coldStandby': The resource is to back up another resource, but is not synchronized with that resource. A resource with a cold standby status will not be immediately able to take over the role of a resource to be backed up, and will require some initialization activity; 'providingService': The back up resource is providing service and is backing up another resource. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/standbyStatus](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/standbyStatus)
- `powerConsumingState[string]`: Only for TMF sub-class PhysicalResource (flattened into Resource; set tmfType accordingly). Value enumeration for the 'resourcePowerConsumingState' of a Resource; the power consuming state attribute (defined by ITU-T M.3701) indicates the power consuming policy of the resource represented by the managed object, it is single valued and read-write by management functions.; defined values: 'fullPower': The resource runs in full power and will not consider power saving. If a large device contains parts that also support this attribute, when the container object set to full power state, all its parts shall turn into full power state; 'powerSaving': The resource is (or may be) partially running to save power; depending on how much the payload is lower than the maximum capacity of the resource, the degree of saving will be automatically decided by the resource. If power saving is not supported by the resource, attempting to change to this state will have the same effect as full power state. If a large device contains parts that also support this attribute, when the container object is set to power saving state, its parts may still remain in full power state. But if one of the parts turns into power saving state, the container object shall turn into power saving state; 'sleeping': The resource is not running but keeps a snapshot of its memory before sleeping, and can resume running mode quickly. In this mode, the power is only consumed to meet the need of maintaining the memory. If it is not supported by the resource, attempting to change to this state will result in a failure; 'shutdown': The resource has been powered off and does not consume any more power; if it is not supported by the resource, attempting to change to this state will result in a failure. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/powerConsumingState](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/powerConsumingState)
- `powerConsumingLevel[integer]`: Only for TMF sub-class PhysicalResource (flattened into Resource; set tmfType accordingly). The power consuming level attribute (defined by ITU-T M.3701) indicates the current percentage of power consuming of the resource represented by the managed object, where 100 percent represents the maximum power consumption of the device. It is single valued and read-only by management functions. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/powerConsumingLevel](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/powerConsumingLevel)
- `serialNumber[string]`: Only for TMF sub-class PhysicalResource (flattened into Resource; set tmfType accordingly). This is a string that represents a manufacturer-allocated number used to identify different instances of the same hardware item. The ModelNumber and PartNumber attributes are used to identify different types of hardware items. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/serialNumber](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/serialNumber)
- `batchNumber[string]`: Only for TMF sub-class PhysicalResource (flattened into Resource; set tmfType accordingly). A unique identifier assigned to a specific group of physical resources produced or received under the same conditions for tracking and traceability in the supply chain. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/batchNumber](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/batchNumber)
- `lastUpdate[date-time]`: Only for TMF sub-class SoftwareResource (flattened into Resource; set tmfType accordingly). The time of the last update of this resource. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/SoftwareResource/properties/lastUpdate](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/SoftwareResource/properties/lastUpdate)
- `isDistributedCurrent[boolean]`: Only for TMF sub-class SoftwareResource (flattened into Resource; set tmfType accordingly). True defines this SoftwareResource as being currently distributed across several Resource nodes. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/SoftwareResource/properties/isDistributedCurrent](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/SoftwareResource/properties/isDistributedCurrent)
- `targetPlatform[string]`: Only for TMF sub-class SoftwareResource (flattened into Resource; set tmfType accordingly). Defines the target platform that the SoftwareResource will be deployed on. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/SoftwareResource/properties/targetPlatform](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/SoftwareResource/properties/targetPlatform)
- `connectionPoint[array]`: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). External connection points of the resource function. These are the service access points (SAP) where inputs and outputs of the function are available. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/connectionPoint](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/connectionPoint)
- `connectivity[array]`: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). Internal connectivity of contained resource functions. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/connectivity](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/connectivity)
- `priority[int64]`: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). Priority of the Resource Function. Decides what happens in a contention scenario. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/priority](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/priority)
- `role[string]`: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). Role of the Resource Function. Used when Resource Function is a component of a composite Resource Function and the exact role of the service within the composite is not clear from descriptor/location. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/role](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/role)
- `functionType[string]`: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). A type of the Resource Function as specified by the provider of the API. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/functionType](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/functionType)
- `autoModification[array]`: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). List of the kinds of auto-modifications that are applied to a given network service e.g what can be scaled. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/autoModification](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/autoModification)
- `schedule[array]`: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). This is a reference to a schedule. Allows consumers to schedule modifications to the service at certain times. Model: [https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/schedule](https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/schedule)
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
Resource:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Resource:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Resource
      description: NGSI-LD Entity type. It must be equal to 'Resource'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Resource'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Resource:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: free-text description of the resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/description
    name:
      type: string
      description: the name of the resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/name
    creationDate:
      type: string
      format: date-time
      description: The point in time when the resource was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/creationDate
    startOperatingDate:
      type: string
      format: date-time
      description: The point in time from which the resource is operating
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/startOperatingDate
    endOperatingDate:
      type: string
      format: date-time
      description: The point in time till the resource is operating
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/endOperatingDate
    operationalState:
      enum:
      - enabled
      - disabled
      type: string
      description: 'Value enumeration for the ''resourceOperationalState'' of a Resource; the operational state attribute (defined by ITU-T X.731/ITU-T M.3701) tracks whether or not the resource is installed and working; it is single valued and read-only by management functions; defined values: ''disabled'': The resource is totally inoperable and unable to provide service to the user(s); ''enabled'': The resource is partially or fully operable and available for use.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/operationalState
    usageState:
      enum:
      - idle
      - active
      - busy
      type: string
      description: 'Value enumeration for the ''resourceUsageState'' of a Resource; the usage state attribute (defined by ITU-T X.731/ITU-T M.3701) tracks whether the resource is currently in use and if it can accept additional users or not; it is single-valued and read-only by management functions; defined values: ''idle'': The resource is not currently in use; ''active'': The resource is in use, and has sufficient spare operating capacity to provide for additional users simultaneously; ''busy'': The resource is in use, but it has no spare operating capacity to provide for additional users at this instant.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/usageState
    administrativeState:
      enum:
      - locked
      - unlocked
      - shuttingDown
      type: string
      description: 'Value enumeration for the ''resourceAdministrativeState'' of a Resource; the administrative state attribute (defined by ITU-T X.731/ITU-T M.3701) represents permission to use (''unlocked'') or prohibition against using (''locked'') the resource imposed through the management services; it is single valued and read-write by management functions; defined values: ''locked'': The resource is administratively prohibited from performing services for its users; ''shutdown'': Use of the resource is administratively permitted to existing instances of use only. While the system remains in the shutting down state the manager may at any time cause the managed object to revert to the unlocked state; ''unlocked'': The resource is administratively permitted to perform services for its users; this is independent of its inherent operability.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/administrativeState
    lifecycleState:
      enum:
      - planned
      - installed
      - pendingRemoval
      type: string
      description: 'Value enumeration for the ''resourceLifecycleState'' of a Resource; the lifecycle state attribute (defined by ITU-T X.731/ITU-T M.3701) represents the planned and tracked state of a physical or logical resource; it is single valued and read-write by management functions; defined values: ''planned'', ''installed'', ''pendingRemoval'''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/lifecycleState
    alarmStatus:
      type: array
      items:
        enum:
        - underRepair
        - critical
        - major
        - minor
        - alarmOutstanding
        type: string
      description: 'Value enumeration for the ''resourceAlarmStatus'' of a Resource; the alarm status attribute (defined by ITU-T X.731/ITU-T M.3701) represents the severity status of fault for a resource; it is multi-valued and read-only by management functions, each value represents an existing severity; defined values: ''underRepair'': The resource is currently being repaired; ''critical'': One or more critical alarms indicating a fault have been detected in the resource, and have not been cleared; ''major'': One or more major alarms indicating a fault have been detected in the resource, and have not yet been cleared; ''minor'': One or more minor alarms indicating a fault have been detected in the resource, and have not yet been cleared; ''alarmOutstanding'': One or more alarms have been detected in the resource. The condition may or may not be disabling. If the operational state is ''enabled'', additional attributes, particular to the managed object class, may indicate the nature and cause of the condition and the services that are affected.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/alarmStatus
    proceduralStatus:
      enum:
      - initializationRequired
      - notInitialized
      - initializing
      - reporting
      - terminating
      type: string
      description: 'Value enumeration for the ''resourceProceduralStatus'' of a Resource; the procedural status attribute (defined by ITU-T X.731/ITU-T M.3701) represents a sequence of phases through which the resource needs to progress; it is single valued and read-only by management functions; defined values: ''initializationRequired'': The resource requires initialization to be invoked by the manager before it can perform its normal functions, and this procedure has not been initiated. The manager may be able to invoke such initialization through an action. The operational state is ''disabled''; ''notInitialized'': The resource requires initialization before it can perform its normal functions, and this procedure has not been initiated. The resource initializes itself autonomously, but the operational state may be either ''disabled'' or ''enabled'', depending upon the managed object class definition; ''initializing'': The resource requires initialization before it can perform its normal functions, and this procedure has been initiated but is not yet complete. The operational state may be ''disabled'' or ''enabled'', depending upon the managed object class definition; ''reporting'': The resource has completed some processing operation and is notifying the results of the operation, e.g., a test process is sending its results. The operational state is ''enabled''; ''terminating'': The resource is in a termination phase. If the resource does not reinitialize itself autonomously, the operational state is ''disabled''. Otherwise, the operational state may be either ''disabled'' or ''enabled'', depending upon the managed object class definition'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/proceduralStatus
    availabilityStatus:
      enum:
      - inTest
      - failed
      - powerOff
      - online
      - offline
      - offDuty
      - dependency
      - degraded
      - notInstalled
      - logFull
      type: string
      description: 'Value enumeration for the ''resourceAvailabilityStatus'' of a Resource; the availability status attribute (defined by ITU-T X.731/ITU-T M.3701) represents the availability of the resource for either carrying service or for being in other states, such as in testing; it is single valued and read-only by management functions; defined values: ''inTest'': The resource is undergoing a test procedure. If the administrative state is ''locked'' or ''shuttingDown'', then normal users are precluded from using the resource, and the controlStatus attribute has the value ''reservedForTest''. Tests that do not exclude additional users can be present in any operational or administrative state but the ''reservedForTest'' condition should not be present; ''failed'': The resource has an internal fault that prevents it from operating. The operational state is ''disabled''; ''powerOff'': The resource requires power to be applied and is not powered on. The operational state is ''disabled''; ''online'': The resource is available for use. The operational state is ''enabled''; ''offline'': The resource requires a routine operation to be performed to place it on line and make it available for use. The operation may be manual or automatic, or both. The operational state is ''disabled''; ''offDuty'': The resource has been made inactive by an internal control process in accordance with a predetermined time schedule. Under normal conditions the control process can be expected to reactivate the resource at some scheduled time, and it is therefore considered to be optional. The operational state is ''enabled'' or ''disabled''; ''dependency'': The resource cannot operate because some other resource on which it depends (i.e., a resource not represented by the same managed object) is unavailable. The operational state is ''disabled''; ''degraded'': The service available from the resource is degraded in some respect, such as in speed or operating capacity. Failure of a test or an unacceptable performance measurement has established that some or all services are not functional or are degraded due to the presence of a defect. However, the resource remains available for service, either because some services are satisfactory or because degraded service is preferable to no service at all. Object specific attributes may be defined to represent further information indicating, for example, which services are not functional and the nature of the degradation. The operational state is ''enabled''; ''notInstalled'': The resource represented by the managed object is not present, or is incomplete. The operational state is ''disabled''; ''logFull'': This indicates a log full condition, which means that the maximum capacity of the log has been reached'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/availabilityStatus
    controlStatus:
      enum:
      - subjectToTest
      - partOfServicesLocked
      - reservedForTest
      - suspended
      type: string
      description: 'Value enumeration for the ''resourceControlStatus'' of a Resource; the control status attribute (defined by ITU-T X.731/ITU-T M.3701) indicates that the resource is under some kind of control; it is single valued and read-only by management functions; defined values: ''subjectToTest'': The resource is available to normal users, but tests may be conducted on it simultaneously at unpredictable times, which may cause it to exhibit unusual characteristics to users; ''partOfServicesLocked'': This value indicates whether a manager has administratively restricted a particular part of a service from the user(s) of a resource. The administrative state is ''unlocked''. Examples are incoming service barred, outgoing service barred, write locked by media key, read locked; ''reservedForTest'': The resource has been made administratively unavailable to normal users because it is undergoing a test procedure. The administrative state is ''locked''; ''suspended'': Service has been administratively suspended to the users of the resource. The resource may retain knowledge of current users and/or requests for usage, depending upon the managed object class definition, but does not resume performing services until the suspended condition is revoked. The administrative state is ''unlocked'''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/controlStatus
    unknownStatus:
      type: boolean
      description: The unknown status attribute (defined by ITU-T X.731/ITU-T M.3701) indicate that the state of the resource represented by the managed object is unknown. It is single valued and read-only by management functions.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/unknownStatus
    allocationStatus:
      type: string
      description: 'Values for the ''allocationStatus'' of a Resource; for example: ''available'', ''reserved'', ''allocated'' and ''partiallyAllocated''.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/allocationStatus
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/validFor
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
      description: A list of notes associated with this resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/note
    resourceOrderItem:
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
          resourceOrderHref:
            type: string
            description: Reference of the related entity.
          resourceOrderId:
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
            description: Identifier of the order item where the resource was managed
          role:
            type: string
            description: role of the resource order item for this resource
      description: A list of resource order items related to this resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceOrderItem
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
            description: Place reference.
            allOf:
            - type: object
              description: Base Extensible schema for use in TMForum Open-APIs - When used for in a schema it means that the Entity described by the schema MUST be extended with the @type
              properties:
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class Extensible name
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
              required:
              - '@type'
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
      description: A list of references to places related to this Resource, differentiated by their role (e.g., installation place, usage place).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/place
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
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - '@type':
                  type: string
                  enum:
                  - PartyRef
            - allOf:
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
      description: A list of Parties or PartyRoles related to this resource, differentiated by their role (e.g., owner, user, installer).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/relatedParty
    supportingResource:
      type: array
      items:
        type: string
        format: uri
      description: A collection of resources that support this resource (bundling, link ResourceSpecification). In TMF this is an array of ResourceRefOrValue objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/supportingResource
    resourceRelationship:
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
        - resourceRelationshipCharacteristic:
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
                  description: Collection of characteristic relationships
                  items: {}
          resource:
            type: object
            description: Resource reference, for when Resource is used by other entities.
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
          relationshipType:
            type: string
            description: 'Type of the resource relationship, such as [bundled] if the resource is a bundle and you want to describe the bundled resources inside this bundle; [reliesOn] if the resource needs another already owned resource to rely on (eg: an option on an already owned mobile access resource) [targets] or [isTargeted] (depending on the way of expressing the link) for any other kind of links that may be useful'
      description: A list of relationships between this resource and other resources, differentiated by relationshipType
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceRelationship
    resourceCharacteristic:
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
            description: Collection of characteristic relationships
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
      description: A list of Characteristics of this resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceCharacteristic
    attachment:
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
        - description:
            type: string
            description: A narrative text describing the content of the attachment
          url:
            description: Link to the attachment media/content
            type: string
      description: A list of references to attachments associated with this resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/attachment
    resourceSpecification:
      type: string
      format: uri
      description: Resources are physical or non-physical components (or some combination of these) within an enterprise's infrastructure or inventory. They are typically consumed or used by services (for example a physical port assigned to a service) or contribute to the realization of a Product (for example, a SIM card). They can be drawn from the Application, Computing and Network domains, and include, for example, Network Elements, software, IT systems, content and information, and technology components. A ResourceSpecification is an abstract base class for representing a generic means for implementing a particular type of Resource. In essence, a ResourceSpecification defines the common attributes and relationships of a set of related Resources, while Resource defines a specific instance that is based on a particular ResourceSpecification. In TMF this is a ResourceSpecificationRef object; here the NGSI-LD id of the referenced ResourceSpecification entity (urn:ngsi-ld:ResourceSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceSpecification
    resourceVersion:
      type: string
      description: 'A field that identifies the specific version of an instance of a resource. NOTE: At some point in the future (v6) this will be aligned with the new Version pattern, and then this property would need to be renamed to **version**.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/resourceVersion
    activationFeature:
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
            description: Collection of feature relationships
            items:
              allOf:
              - allOf:
                - {}
                - {}
                - {}
              - relationshipType:
                  description: This is the type of the feature relationship.
                  type: string
                  enum:
                  - excluded
                  - includes
                  - may include
                  - requires
                name:
                  description: This is the name of the target feature.
                  type: string
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties: {}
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
                  description: Collection of characteristic relationships
                  items: {}
          policyConstraint:
            description: Reference to manage a list of feature specification policy constraints
            type: array
            items:
              allOf:
              - allOf:
                - {}
                - {}
                - {}
              - id:
                  type: string
                  description: unique identifier
                href:
                  type: string
                  description: Hyperlink reference
                version:
                  type: string
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class Extensible name
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
          isEnabled:
            description: True if this feature is enabled. Default is true.
            type: boolean
          id:
            type: string
            description: unique identifier
          name:
            description: This is the name for the feature.
            type: string
      description: Configuration features; see TMF664 Resource Function Activation API
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/activationFeature
    intent:
      type: string
      format: uri
      description: Intent reference, for when Intent is used by other entities. In TMF this is a IntentRef object; here the NGSI-LD id of the referenced Intent entity (urn:ngsi-ld:Intent:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/intent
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
      description: An identification of this resource that is owned by or originates in a software system different from the current system. The structure identifies the system itself, the nature of the resource within the system and the unique ID of the resource within the system. It is anticipated that multiple external IDs can be held for a single resource, e.g. if the resource passed through multiple systems on the way to the current system.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/Resource/properties/externalIdentifier
    tmfValue:
      type: string
      description: Renamed from TMF 'value' (NGSI-LD reserved term). Only for TMF sub-class LogicalResource (flattened into Resource; set tmfType accordingly). the value of the logical resource. E.g '0746712345' for MSISDN's
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/LogicalResource/properties/value
    manufactureDate:
      type: string
      format: date-time
      description: Only for TMF sub-class PhysicalResource (flattened into Resource; set tmfType accordingly). This is a string attribute that defines the date of manufacture of this item in the ISO 8601 date time standard format. This is an optional attribute.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/manufactureDate
    standbyStatus:
      enum:
      - hotStandby
      - coldStandby
      - providingService
      type: string
      description: 'Only for TMF sub-class PhysicalResource (flattened into Resource; set tmfType accordingly). Value enumeration for the ''resourceStandbyStatus'' of a Resource; the standby status attribute (defined by ITU-T X.731/ITU-T M.3701) represents the working mode for standby objects, i.e. whether it is providing service or standby as a back-up resource; it is single valued and read-only by management functions; defined values: ''hotStandby'': The resource is not providing service, but is operating in synchronism with another resource that is to be backed-up (e.g., a computer shadowing another computer). A resource with a hot standby status will be immediately able to take over the role of the resource to be backed up, without the need for initialization activity, and will contain the same information as the resource to be backed up; ''coldStandby'': The resource is to back up another resource, but is not synchronized with that resource. A resource with a cold standby status will not be immediately able to take over the role of a resource to be backed up, and will require some initialization activity; ''providingService'': The back up resource is providing service and is backing up another resource.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/standbyStatus
    powerConsumingState:
      enum:
      - fullPower
      - powerSaving
      - sleeping
      - shutdown
      type: string
      description: 'Only for TMF sub-class PhysicalResource (flattened into Resource; set tmfType accordingly). Value enumeration for the ''resourcePowerConsumingState'' of a Resource; the power consuming state attribute (defined by ITU-T M.3701) indicates the power consuming policy of the resource represented by the managed object, it is single valued and read-write by management functions.; defined values: ''fullPower'': The resource runs in full power and will not consider power saving. If a large device contains parts that also support this attribute, when the container object set to full power state, all its parts shall turn into full power state; ''powerSaving'': The resource is (or may be) partially running to save power; depending on how much the payload is lower than the maximum capacity of the resource, the degree of saving will be automatically decided by the resource. If power saving is not supported by the resource, attempting to change to this state will have the same effect as full power state. If a large device contains parts that also support this attribute, when the container object is set to power saving state, its parts may still remain in full power state. But if one of the parts turns into power saving state, the container object shall turn into power saving state; ''sleeping'': The resource is not running but keeps a snapshot of its memory before sleeping, and can resume running mode quickly. In this mode, the power is only consumed to meet the need of maintaining the memory. If it is not supported by the resource, attempting to change to this state will result in a failure; ''shutdown'': The resource has been powered off and does not consume any more power; if it is not supported by the resource, attempting to change to this state will result in a failure.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/powerConsumingState
    powerConsumingLevel:
      type: integer
      minimum: 0
      maximum: 100
      description: Only for TMF sub-class PhysicalResource (flattened into Resource; set tmfType accordingly). The power consuming level attribute (defined by ITU-T M.3701) indicates the current percentage of power consuming of the resource represented by the managed object, where 100 percent represents the maximum power consumption of the device. It is single valued and read-only by management functions.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/powerConsumingLevel
    serialNumber:
      type: string
      description: Only for TMF sub-class PhysicalResource (flattened into Resource; set tmfType accordingly). This is a string that represents a manufacturer-allocated number used to identify different instances of the same hardware item. The ModelNumber and PartNumber attributes are used to identify different types of hardware items.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/serialNumber
    batchNumber:
      type: string
      description: Only for TMF sub-class PhysicalResource (flattened into Resource; set tmfType accordingly). A unique identifier assigned to a specific group of physical resources produced or received under the same conditions for tracking and traceability in the supply chain.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/PhysicalResource/properties/batchNumber
    lastUpdate:
      type: string
      format: date-time
      examples:
      - '2022-11-27T19:41:29.811Z'
      description: Only for TMF sub-class SoftwareResource (flattened into Resource; set tmfType accordingly). The time of the last update of this resource.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/SoftwareResource/properties/lastUpdate
    isDistributedCurrent:
      type: boolean
      description: Only for TMF sub-class SoftwareResource (flattened into Resource; set tmfType accordingly). True defines this SoftwareResource as being currently distributed across several Resource nodes.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/SoftwareResource/properties/isDistributedCurrent
    targetPlatform:
      type: string
      examples:
      - server
      description: Only for TMF sub-class SoftwareResource (flattened into Resource; set tmfType accordingly). Defines the target platform that the SoftwareResource will be deployed on.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/SoftwareResource/properties/targetPlatform
    connectionPoint:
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
            description: Connection point version
      description: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). External connection points of the resource function. These are the service access points (SAP) where inputs and outputs of the function are available.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/connectionPoint
    connectivity:
      type: array
      items:
        type: object
        description: Resource graph
        properties:
          name:
            description: Descriptive name for the resource graph.
            type: string
          description:
            description: Description of the resource graph.
            type: string
          graphRelationship:
            description: Relationships to other resource graphs.
            type: array
            items:
              allOf:
              - type: object
                description: Base entity schema for use in TM Forum Open APIs
                x-ngsi:
                  type: Property
                allOf:
                - $ref: '#/$defs/Extensible'
                - $ref: '#/$defs/Addressable'
              - relationshipType:
                  description: Semantic of the relationship.
                  type: string
                  enum:
                  - adjacency
                  - connectivity
                resourceGraph:
                  type: object
                  description: Resource graph reference.
                  allOf:
                  - $ref: '#/$defs/EntityRef'
          id:
            description: Unique identifier of the resource graph.
            type: string
          connection:
            description: Resource graph edges.
            type: array
            items:
              allOf:
              - type: object
                description: Base entity schema for use in TM Forum Open APIs
                x-ngsi:
                  type: Property
                allOf:
                - $ref: '#/$defs/Extensible'
                - $ref: '#/$defs/Addressable'
              - id:
                  description: Unique identifier for graph edge.
                  type: string
                name:
                  description: Descriptive name for graph edge.
                  type: string
                associationType:
                  description: Association type.
                  type: string
                  enum:
                  - pointtoPoint
                  - pointtoMultipoint
                endpoint:
                  description: Resource graph vertices connected by this edge.
                  type: array
                  items:
                    allOf:
                    - {}
                    - {}
                  minItems: 2
      description: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). Internal connectivity of contained resource functions.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/connectivity
    priority:
      type: integer
      format: int64
      description: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). Priority of the Resource Function. Decides what happens in a contention scenario.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/priority
    role:
      type: string
      description: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). Role of the Resource Function. Used when Resource Function is a component of a composite Resource Function and the exact role of the service within the composite is not clear from descriptor/location.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/role
    functionType:
      type: string
      description: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). A type of the Resource Function as specified by the provider of the API.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/functionType
    autoModification:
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
            description: Collection of characteristic relationships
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
      description: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). List of the kinds of auto-modifications that are applied to a given network service e.g what can be scaled.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/autoModification
    schedule:
      type: array
      items:
        type: object
        description: Schedule reference.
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
      description: Only for TMF sub-class ResourceFunction (flattened into Resource; set tmfType accordingly). This is a reference to a schedule. Allows consumers to schedule modifications to the service at certain times.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF639_ResourceInventory/blob/v5.0.0/TMF639-Resource_Inventory_Management-v5.0.0.oas.yaml#/components/schemas/ResourceFunction/properties/schedule
  type: object
  description: Resource is an abstract entity that describes the common set of attributes shared by all concrete resources (e.g. TPE, EQUIPMENT) in the inventory. (TM Forum TMF639 Resource Inventory Management 5.0.0, OpenAPI component Resource, with the attributes of its sub-classes LogicalResource, PhysicalResource, SoftwareResource, ResourceFunction flattened in; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.2
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Resource/schema.json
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

#### Resource NGSI-v2 key-values Example

Here is an example of a Resource in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab",
  "type": "Resource",
  "tmfId": "839933ec-4c65-4fc2-987b-58ca5ba9cfab",
  "name": "MSISDN 447700900123",
  "description": "This  logical resource describes the MSISDN 447700900123",
  "startOperatingDate": "2025-09-23T00:00:00.000Z",
  "resourceVersion": "v1",
  "tmfValue": "447700900123",
  "administrativeState": "unlocked",
  "operationalState": "disabled",
  "usageState": "idle",
  "allocationStatus": "allocated",
  "resourceCharacteristic": [
    {
      "name": "MSISDN",
      "value": "447700900123",
      "valueType": "String",
      "@type": "StringCharacteristic"
    }
  ],
  "relatedParty": [
    {
      "role": "Owner",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "href": "https://host:port/tmf-api/partyManagement/v5/individual/fcba712d-0462-40e5-8d81-6a3439980278",
        "id": "fcba712d-0462-40e5-8d81-6a3439980278",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "resourceSpecification": "urn:ngsi-ld:ResourceSpecification:ca344d7e-ea8a-49cd-9a5f-824970439c9e",
  "tmfType": "LogicalResource",
  "tmfBaseType": "Resource",
  "source": "Adapted from the example payload 'Resource_retrieve_example_response' of the TMF639 Resource Inventory Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### Resource NGSI-v2 normalized Example

Here is an example of a Resource in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab",
  "type": "Resource",
  "tmfId": {
    "type": "Text",
    "value": "839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  },
  "name": {
    "type": "Text",
    "value": "MSISDN 447700900123"
  },
  "description": {
    "type": "Text",
    "value": "This  logical resource describes the MSISDN 447700900123"
  },
  "startOperatingDate": {
    "type": "DateTime",
    "value": "2025-09-23T00:00:00.000Z"
  },
  "resourceVersion": {
    "type": "Text",
    "value": "v1"
  },
  "tmfValue": {
    "type": "Text",
    "value": "447700900123"
  },
  "administrativeState": {
    "type": "Text",
    "value": "unlocked"
  },
  "operationalState": {
    "type": "Text",
    "value": "disabled"
  },
  "usageState": {
    "type": "Text",
    "value": "idle"
  },
  "allocationStatus": {
    "type": "Text",
    "value": "allocated"
  },
  "resourceCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "MSISDN",
        "value": "447700900123",
        "valueType": "String",
        "@type": "StringCharacteristic"
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "Owner",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "href": "https://host:port/tmf-api/partyManagement/v5/individual/fcba712d-0462-40e5-8d81-6a3439980278",
          "id": "fcba712d-0462-40e5-8d81-6a3439980278",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "resourceSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:ResourceSpecification:ca344d7e-ea8a-49cd-9a5f-824970439c9e"
  },
  "tmfType": {
    "type": "Text",
    "value": "LogicalResource"
  },
  "tmfBaseType": {
    "type": "Text",
    "value": "Resource"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Resource_retrieve_example_response' of the TMF639 Resource Inventory Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### Resource NGSI-LD key-values Example

Here is an example of a Resource in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab",
  "type": "Resource",
  "tmfId": "839933ec-4c65-4fc2-987b-58ca5ba9cfab",
  "name": "MSISDN 447700900123",
  "description": "This  logical resource describes the MSISDN 447700900123",
  "startOperatingDate": "2025-09-23T00:00:00.000Z",
  "resourceVersion": "v1",
  "tmfValue": "447700900123",
  "administrativeState": "unlocked",
  "operationalState": "disabled",
  "usageState": "idle",
  "allocationStatus": "allocated",
  "resourceCharacteristic": [
    {
      "name": "MSISDN",
      "value": "447700900123",
      "valueType": "String",
      "@type": "StringCharacteristic"
    }
  ],
  "relatedParty": [
    {
      "role": "Owner",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "href": "https://host:port/tmf-api/partyManagement/v5/individual/fcba712d-0462-40e5-8d81-6a3439980278",
        "id": "fcba712d-0462-40e5-8d81-6a3439980278",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "resourceSpecification": "urn:ngsi-ld:ResourceSpecification:ca344d7e-ea8a-49cd-9a5f-824970439c9e",
  "tmfType": "LogicalResource",
  "tmfBaseType": "Resource",
  "source": "Adapted from the example payload 'Resource_retrieve_example_response' of the TMF639 Resource Inventory Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Resource/context.jsonld"
  ]
}
```

</details>

#### Resource NGSI-LD normalized Example

Here is an example of a Resource in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Resource:839933ec-4c65-4fc2-987b-58ca5ba9cfab",
  "type": "Resource",
  "tmfId": {
    "type": "Property",
    "value": "839933ec-4c65-4fc2-987b-58ca5ba9cfab"
  },
  "name": {
    "type": "Property",
    "value": "MSISDN 447700900123"
  },
  "description": {
    "type": "Property",
    "value": "This  logical resource describes the MSISDN 447700900123"
  },
  "startOperatingDate": {
    "type": "Property",
    "value": "2025-09-23T00:00:00.000Z"
  },
  "resourceVersion": {
    "type": "Property",
    "value": "v1"
  },
  "tmfValue": {
    "type": "Property",
    "value": "447700900123"
  },
  "administrativeState": {
    "type": "Property",
    "value": "unlocked"
  },
  "operationalState": {
    "type": "Property",
    "value": "disabled"
  },
  "usageState": {
    "type": "Property",
    "value": "idle"
  },
  "allocationStatus": {
    "type": "Property",
    "value": "allocated"
  },
  "resourceCharacteristic": {
    "type": "Property",
    "value": [
      {
        "name": "MSISDN",
        "value": "447700900123",
        "valueType": "String",
        "@type": "StringCharacteristic"
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "Owner",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "href": "https://host:port/tmf-api/partyManagement/v5/individual/fcba712d-0462-40e5-8d81-6a3439980278",
          "id": "fcba712d-0462-40e5-8d81-6a3439980278",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "resourceSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ResourceSpecification:ca344d7e-ea8a-49cd-9a5f-824970439c9e"
  },
  "tmfType": {
    "type": "Property",
    "value": "LogicalResource"
  },
  "tmfBaseType": {
    "type": "Property",
    "value": "Resource"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Resource_retrieve_example_response' of the TMF639 Resource Inventory Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Resource/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ServiceProblem
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A Service Problem is an indication that a service is no longer functioning according to the agreement with its client(s). It is a condition where a service fails to meet its expected performance, availability, or quality standards, resulting in a negative impact on the customer experience or business operations. (TM Forum TMF656 Service Problem Management 5.1.0, OpenAPI component ServiceProblem; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ServiceProblem:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ServiceProblem'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ServiceProblem' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceProblem:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `affectedLocation[array]`: A list of the locations affected by the problem. At least one of affectedResource, affectedService or affectedLocation should be present. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/affectedLocation](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/affectedLocation)
- `affectedNumberOfServices[integer]`: Number of affected services. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/affectedNumberOfServices](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/affectedNumberOfServices)
- `affectedResource[array]`: A list of the resources affected by the problem. At least one of affectedResource, affectedService or affectedLocation should be present. In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/affectedResource](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/affectedResource)
- `affectedService[array]`: List of affected services. At least one of affectedResource, affectedService or affectedLocation should be present. In TMF this is an array of ServiceRef objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/affectedService](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/affectedService)
- `note[array]`: A list of comments or notes made on the problem. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/note](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/note)
- `externalIdentifier[array]`: A list of external identifiers assoicated with this problem. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/externalIdentifier](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/externalIdentifier)
- `name[string]`: Name of the Service Problem. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/name](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/name)
- `characteristic[array]`: A list of additional properties/data items that describe or characterize this service problem. Please note that this list is currently unconstrained but in a future version this property might be constrained by a specification or deprecated altogether. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/characteristic](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/characteristic)
- `firstAlert[*]`: A reference to an entity, where the type of the entity is not known in advance. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/firstAlert](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/firstAlert)
- `impactImportanceFactor[integer]`: Impact Importance is characterized by an Impact Importance Factor: overall importance of the impact of all the affected services, e.g. 0 (zero impact) to 100 (worst impact). The Impact Importance is a calculated field which is set by the OSS determining the impact. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/impactImportanceFactor](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/impactImportanceFactor)
- `impactPattern[*]`: impactPattern is a used to capture the nature and scope of the impact caused by a Service Problem. It is used to describe how a service problem affects other services or components, especially when the impact cannot be fully captured by predefined attributes. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/impactPattern](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/impactPattern)
- `originatingSystem[string]`: Indicates in which system the problem was generated. Example: CRM Systems, Assurance System, etc. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/originatingSystem](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/originatingSystem)
- `parentProblem[array]`: The parent problem to which this problem is attached. In TMF this is an array of ServiceProblemRef objects; here the NGSI-LD ids of the referenced ServiceProblem entities (urn:ngsi-ld:ServiceProblem:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/parentProblem](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/parentProblem)
- `problemEscalation[integer]`: Indicates if this service problem has been escalated or not. Possible values are 0 to 10. A value of zero means no escalation. The meanings of values 1-10 are to be determined by the user of the interface, but they show increasing levels of escalation. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/problemEscalation](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/problemEscalation)
- `relatedEvent[array]`: List of events associated to this problem. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/relatedEvent](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/relatedEvent)
- `relatedEntity[array]`: List of entities associated with this problem. Example: Reference to TroubleTicket, Alarm etc. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/relatedEntity](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/relatedEntity)
- `responsibleParty[*]`: A reference to a Party or PartyRole playing a specific role in context of the entity to which it is related. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/responsibleParty](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/responsibleParty)
- `relatedParty[array]`: List of parties or party roles playing a role within the service problem. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/relatedParty](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/relatedParty)
- `rootCauseResource[array]`: Resource(s) that are associated to the underlying service problems that are the Root Cause of this one if any (used only if applicable). In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/rootCauseResource](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/rootCauseResource)
- `rootCauseService[array]`: Service(s) that are associated to the underlying service problems that are the Root Cause of this one if any (used only if applicable). In TMF this is an array of ServiceRef objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/rootCauseService](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/rootCauseService)
- `resolutionDate[date-time]`: Time the problem was resolved. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/resolutionDate](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/resolutionDate)
- `status[string]`: The life cycle status of the service problem, such as acknowledged, rejected, inProgress, resolved etc. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/status](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/status)
- `statusChangeDate[date-time]`: Time the problem was last status changed. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/statusChangeDate](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/statusChangeDate)
- `statusChangeReason[string]`: The reason of state change. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/statusChangeReason](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/statusChangeReason)
- `lastUpdate[date-time]`: Time the problem was last changed. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/lastUpdate](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/lastUpdate)
- `creationDate[date-time]`: Time the problem was created. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/creationDate](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/creationDate)
- `trackingRecord[array]`: List of tracking records that allow the tracking of modifications on the problem.The tracking records should not be embedded in the problem to allow retrieving the problem without the tracking records. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/trackingRecord](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/trackingRecord)
- `underlyingAlarm[array]`: A list of alarms underlying this problem. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/underlyingAlarm](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/underlyingAlarm)
- `slaViolation[array]`: A List of SLA violations associated with this problem. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/slaViolation](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/slaViolation)
- `troubleTicket[array]`: A list of trouble tickets associated with this problem. In TMF this is an array of TroubleTicketRef objects; here the NGSI-LD ids of the referenced TroubleTicket entities (urn:ngsi-ld:TroubleTicket:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/troubleTicket](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/troubleTicket)
- `underlyingProblem[array]`: A list of underlying problems. Relevant only if this problem is derived from other problems. In TMF this is an array of ServiceProblemRef objects; here the NGSI-LD ids of the referenced ServiceProblem entities (urn:ngsi-ld:ServiceProblem:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/underlyingProblem](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/underlyingProblem)
- `errorMessage[array]`: A list of the error(s) associated to the Service Problem. This object is used for any asynchronous errors and error information to be shared with consumer. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/errorMessage](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/errorMessage)
- `category[string]`: Classifier for the problem. Settable. For example, this is used for distinguish the category of problem originator in [role].[category] format. Example: serviceProvider.declarer, supplier.originated, system.originated. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/category](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/category)
- `description[string]`: Free form text describing the Service Problem. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/description](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/description)
- `priority[integer]`: An indication varying from 1 (highest) to 10 (lowest) of how important it is for the service provider to correct the Service Problem. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/priority](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/priority)
- `reason[string]`: Reason, if known, for the service problem that will assist the Service Provider in understanding the underlying cause or contributing factors, enabling more accurate diagnosis and resolution. This can be set to Unknown, otherwise. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/reason](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/reason)
- `originatorParty[*]`: A reference to a Party or PartyRole playing a specific role in context of the entity to which it is related. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/originatorParty](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/originatorParty)
- `originatorResource[object]`: Resource reference. A reference to a Resource or to the role that a resource plays in a specific context. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/originatorResource](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/originatorResource)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `description`
- `id`
- `priority`
- `reason`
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
ServiceProblem:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ServiceProblem:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ServiceProblem
      description: NGSI-LD Entity type. It must be equal to 'ServiceProblem'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ServiceProblem'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceProblem:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id
    affectedLocation:
      type: array
      items:
        description: Use `role` to distinguish the context of the Place being referenced (such as a `delivery-entrance`). In the context of a Ref, use `@referredType` to distinguish the specific Place sub-type (such as a `GeographicAddress`). In the context of a Value, use `@type` to specify the Place sub-type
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
            description: The context in which this Place is being used
            examples:
            - delivery-address
          place:
            type: object
            description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Place entity and not the PlaceRefOrValue class itself
            anyOf:
            - description: A GeographicLocation is a pure-virtual super-class to the GeoJSON-aligned geometries of Point (addresses and locations), MultiPoint, LineString (streets, highways and boundaries), MultiLineString and Polygon (countries, provinces, tracts of land). Use the @type attribute to specify which of these is being specified by the geometry attribute.
              allOf:
              - $ref: '#/$defs/Place'
              - bbox:
                  $ref: '#/$defs/bbox'
            - description: A GeographicSite is a managed place, such as a retail store, warehouse or data centre. It will have related responsible parties, a calendar of access times and be described by addresses and/or locations
              allOf:
              - $ref: '#/$defs/Place'
              - note:
                  type: array
                  description: Unstructured notes made about this site
                  items: {}
                capacity:
                  type: array
                  description: 'Capacities for the site indicating maximum operational thresholds (for example: people, floorspace, racks)'
                  items: {}
                creationDate:
                  type: string
                  format: date-time
                  description: Date and time when the GeographicSite was created
                  examples:
                  - '2024-09-23T00:00:00Z'
                lastUpdate:
                  type: string
                  format: date-time
                  description: Date and time when the GeographicSite was last updated
                  examples:
                  - '2024-10-03T00:00:00Z'
                status:
                  type: string
                  description: The condition of the GeographicSite, such as planned, underConstruction, cancelled, active, inactive, former
                  examples:
                  - planned
                relatedParty:
                  type: array
                  description: Collection of related roles and parties references (such as site manager, site owner, site operator)
                  items: {}
                calendar:
                  type: array
                  description: Periods of (for example) access, opening, alarm, unavailability of this site
                  items: {}
                relatedAddress:
                  type: array
                  description: Collection of related address references (such as delivery-address, office-address)
                  items: {}
                relatedLocation:
                  type: array
                  description: Collection of related location references (such as retail-complex, service-access)
                  items: {}
                geographicSiteRelationship:
                  type: array
                  description: This site might have relationships to other sites
                  items: {}
                siteCategory:
                  type: string
                  description: Site classification/category.
                  examples:
                  - ShoppingUnit
                contactMedium:
                  type: array
                  description: Contact information for people with responsibility for this site
                  items: {}
                siteFeature:
                  type: array
                  description: Collection of site features
                  items: {}
            - description: 'Structured textual way of describing how to find a Property in an urban area (country properties are often defined differently). Note : Address corresponds to SID UrbanPropertyAddress'
              allOf:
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
                geographicLocation:
                  $ref: '#/$defs/GeographicLocationRefOrValue'
                geographicSubAddress:
                  type: array
                  description: Collection of sub addresses
                  items: {}
                geographicAddressType:
                  type: string
                  description: Classification of the address, e.g., residential, industrial
                geographicSite:
                  $ref: '#/$defs/GeographicSiteRefOrValue'
                geographicAddressRelationship:
                  type: array
                  items: {}
                  description: A list of geographic addresses relationships. Represents a relationship between geographic addresses
            - description: A reference to a physical Place
              allOf:
              - $ref: '#/$defs/EntityRef'
              - '@referredType':
                  type: string
                  description: The specific sub-type of Place being referred to (such as a `GeographicAddress`)
      description: A list of the locations affected by the problem. At least one of affectedResource, affectedService or affectedLocation should be present.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/affectedLocation
    affectedNumberOfServices:
      type: integer
      description: Number of affected services
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/affectedNumberOfServices
    affectedResource:
      type: array
      items:
        type: string
        format: uri
      description: A list of the resources affected by the problem. At least one of affectedResource, affectedService or affectedLocation should be present. In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/affectedResource
    affectedService:
      type: array
      items:
        type: string
        format: uri
      description: List of affected services. At least one of affectedResource, affectedService or affectedLocation should be present. In TMF this is an array of ServiceRef objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/affectedService
    note:
      type: array
      items:
        description: Extra information about a given entity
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
      description: A list of comments or notes made on the problem
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/note
    externalIdentifier:
      type: array
      items:
        description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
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
      description: A list of external identifiers assoicated with this problem
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/externalIdentifier
    name:
      type: string
      description: Name of the Service Problem
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/name
    characteristic:
      type: array
      items:
        description: 'Describes a given characteristic of an object or entity through a name/value pair. This is an abstract base class, the actual value is in one of the strongly-typed subclasses : StringCharacteristic, ObjectCharacteristic, FloatCharacteristic, BooleanCharacteristic, NumberCharacteristic, IntegerCharacteristic, StringArrayCharacteristic, ObjectArrayCharacteristic, BooleanArrayCharacteristic, NumberArrayCharacteristic, IntegerArrayCharacteristic...'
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
              description: Another Characteristic that is related to the current Characteristic;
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
      examples:
      - - name: impactLevel
          value: high
          valueType: string
        - name: problemCategory
          value: network
          valueType: string
      description: A list of additional properties/data items that describe or characterize this service problem. Please note that this list is currently unconstrained but in a future version this property might be constrained by a specification or deprecated altogether.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/characteristic
    firstAlert:
      description: A reference to an entity, where the type of the entity is not known in advance.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/firstAlert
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
          description: Entity reference schema to be use for all entityRef class.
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
          - type: object
            description: Base schema for addressable entities
            properties:
              href:
                type: string
                description: Hyperlink reference
              id:
                type: string
                description: unique identifier
          - type: object
            properties:
              id:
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
            required:
            - id
    impactImportanceFactor:
      type: integer
      description: 'Impact Importance is characterized by an Impact Importance Factor: overall importance of the impact of all the affected services, e.g. 0 (zero impact) to 100 (worst impact). The Impact Importance is a calculated field which is set by the OSS determining the impact.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/impactImportanceFactor
    impactPattern:
      description: impactPattern is a used to capture the nature and scope of the impact caused by a Service Problem. It is used to describe how a service problem affects other services or components, especially when the impact cannot be fully captured by predefined attributes.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/impactPattern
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
          description: Locally unique identifier
        description:
          type: string
          description: Basic description of the impact pattern
        characteristic:
          type: array
          items:
            description: 'Describes a given characteristic of an object or entity through a name/value pair. This is an abstract base class, the actual value is in one of the strongly-typed subclasses : StringCharacteristic, ObjectCharacteristic, FloatCharacteristic, BooleanCharacteristic, NumberCharacteristic, IntegerCharacteristic, StringArrayCharacteristic, ObjectArrayCharacteristic, BooleanArrayCharacteristic, NumberArrayCharacteristic, IntegerArrayCharacteristic...'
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
                  description: Another Characteristic that is related to the current Characteristic;
                  allOf:
                  - {}
                  - {}
          description: A generic list of any type of elements. Used for extensions or loose element encapsulation from other namespaces
    originatingSystem:
      type: string
      description: 'Indicates in which system the problem was generated. Example: CRM Systems, Assurance System, etc.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/originatingSystem
    parentProblem:
      type: array
      items:
        type: string
        format: uri
      description: The parent problem to which this problem is attached. In TMF this is an array of ServiceProblemRef objects; here the NGSI-LD ids of the referenced ServiceProblem entities (urn:ngsi-ld:ServiceProblem:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/parentProblem
    problemEscalation:
      type: integer
      description: Indicates if this service problem has been escalated or not. Possible values are 0 to 10. A value of zero means no escalation. The meanings of values 1-10 are to be determined by the user of the interface, but they show increasing levels of escalation.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/problemEscalation
    relatedEvent:
      type: array
      items:
        description: Events linked with service problem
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
        - id:
            type: string
            description: The identifier of the referred entity.
          href:
            type: string
            description: The URI of the referred entity.
          eventTime:
            type: string
            format: date-time
            description: Time the event occurred
      description: List of events associated to this problem
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/relatedEvent
    relatedEntity:
      type: array
      items:
        description: A reference to an entity, where the type of the entity is not known in advance.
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
            description: Entity reference schema to be use for all entityRef class.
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
            - type: object
              description: Base schema for addressable entities
              properties:
                href:
                  type: string
                  description: Hyperlink reference
                id:
                  type: string
                  description: unique identifier
            - type: object
              properties:
                id:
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
              required:
              - id
      description: 'List of entities associated with this problem. Example: Reference to TroubleTicket, Alarm etc.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/relatedEntity
    responsibleParty:
      description: A reference to a Party or PartyRole playing a specific role in context of the entity to which it is related.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/responsibleParty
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
          description: 'The role the referred Party or PartyRole plays in the specific context of the entity it is linked to, such as ''initiator'', ''customer'', ''salesAgent'', ''user''; NOTE: If used to refer to a PartyRole, the PartyRole describes the role the respective engagedParty plays in a more general context, like e.g. ''Customer'', ''Manager''.'
          type: string
        partyOrPartyRole:
          type: object
          description: a reference to a Party or a PartyRole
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
    relatedParty:
      type: array
      items:
        description: A reference to a Party or PartyRole playing a specific role in context of the entity to which it is related.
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
            description: 'The role the referred Party or PartyRole plays in the specific context of the entity it is linked to, such as ''initiator'', ''customer'', ''salesAgent'', ''user''; NOTE: If used to refer to a PartyRole, the PartyRole describes the role the respective engagedParty plays in a more general context, like e.g. ''Customer'', ''Manager''.'
            type: string
          partyOrPartyRole:
            type: object
            description: a reference to a Party or a PartyRole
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
      description: List of parties or party roles playing a role within the service problem
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/relatedParty
    rootCauseResource:
      type: array
      items:
        type: string
        format: uri
      description: Resource(s) that are associated to the underlying service problems that are the Root Cause of this one if any (used only if applicable). In TMF this is an array of ResourceRef objects; here the NGSI-LD ids of the referenced Resource entities (urn:ngsi-ld:Resource:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/rootCauseResource
    rootCauseService:
      type: array
      items:
        type: string
        format: uri
      description: Service(s) that are associated to the underlying service problems that are the Root Cause of this one if any (used only if applicable). In TMF this is an array of ServiceRef objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/rootCauseService
    resolutionDate:
      type: string
      format: date-time
      description: Time the problem was resolved
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/resolutionDate
    status:
      enum:
      - acknowledged
      - rejected
      - pending
      - held
      - inProgress
      - resolved
      - cancelled
      - closed
      type: string
      description: The life cycle status of the service problem, such as acknowledged, rejected, inProgress, resolved etc...
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/status
    statusChangeDate:
      type: string
      format: date-time
      description: Time the problem was last status changed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/statusChangeDate
    statusChangeReason:
      type: string
      description: The reason of state change
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/statusChangeReason
    lastUpdate:
      type: string
      format: date-time
      description: Time the problem was last changed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/lastUpdate
    creationDate:
      type: string
      format: date-time
      description: Time the problem was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/creationDate
    trackingRecord:
      type: array
      items:
        description: Tracking records allow the tracking of modifications on the problem. The tracking records should not be embedded in the problem to allow retrieving the problem without the tracking records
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
        - description:
            type: string
            description: 'Describes the action being done, such as: ack, clear'
            examples:
            - - acknowledge
              - clear
          characteristic:
            type: array
            items:
              description: 'Describes a given characteristic of an object or entity through a name/value pair. This is an abstract base class, the actual value is in one of the strongly-typed subclasses : StringCharacteristic, ObjectCharacteristic, FloatCharacteristic, BooleanCharacteristic, NumberCharacteristic, IntegerCharacteristic, StringArrayCharacteristic, ObjectArrayCharacteristic, BooleanArrayCharacteristic, NumberArrayCharacteristic, IntegerArrayCharacteristic...'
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
            description: A generic list of any type of elements. Used for vendor Extensions or loose element encapsulation from other namespaces
          systemId:
            type: string
            description: Describes the system Id from which the action was done
          time:
            type: string
            format: date-time
            description: Describes the time at which the action was done
          user:
            type: string
            description: Describes the user doing the action
          id:
            type: string
            description: Identifier of the TrackingRecord.
      description: List of tracking records that allow the tracking of modifications on the problem.The tracking records should not be embedded in the problem to allow retrieving the problem without the tracking records
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/trackingRecord
    underlyingAlarm:
      type: array
      items:
        description: A set of alarm ids identifying the alarms that are underlying this problem.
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
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
          x-ngsi:
            type: Property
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
        - changeRequest:
            description: Entity reference schema to be use for all entityRef class.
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
            - type: object
              description: Base schema for addressable entities
              properties:
                href:
                  type: string
                  description: Hyperlink reference
                id:
                  type: string
                  description: unique identifier
            - type: object
              properties:
                id:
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
              required:
              - id
      description: A list of alarms underlying this problem.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/underlyingAlarm
    slaViolation:
      type: array
      items:
        type: object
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
      description: A List of SLA violations associated with this problem.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/slaViolation
    troubleTicket:
      type: array
      items:
        type: string
        format: uri
      description: A list of trouble tickets associated with this problem. In TMF this is an array of TroubleTicketRef objects; here the NGSI-LD ids of the referenced TroubleTicket entities (urn:ngsi-ld:TroubleTicket:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/troubleTicket
    underlyingProblem:
      type: array
      items:
        type: string
        format: uri
      description: A list of underlying problems. Relevant only if this problem is derived from other problems. In TMF this is an array of ServiceProblemRef objects; here the NGSI-LD ids of the referenced ServiceProblem entities (urn:ngsi-ld:ServiceProblem:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/underlyingProblem
    errorMessage:
      type: array
      items:
        description: represents an Error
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
        - code:
            type: string
            description: error code
          reason:
            type: string
            description: Explanation of the reason for the error
          message:
            type: string
            description: More details and corrective actions related to the error
          status:
            type: string
            description: error code extension like sys-ABC-2001
          referenceError:
            type: string
            description: URI of documentation describing the error
      description: A list of the error(s) associated to the Service Problem. This object is used for any asynchronous errors and error information to be shared with consumer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/errorMessage
    category:
      type: string
      description: 'Classifier for the problem. Settable. For example, this is used for distinguish the category of problem originator in [role].[category] format. Example: serviceProvider.declarer, supplier.originated, system.originated'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/category
    description:
      type: string
      description: Free form text describing the Service Problem
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/description
    priority:
      type: integer
      description: An indication varying from 1 (highest) to 10 (lowest) of how important it is for the service provider to correct the Service Problem.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/priority
    reason:
      type: string
      description: Reason, if known, for the service problem that will assist the Service Provider in understanding the underlying cause or contributing factors, enabling more accurate diagnosis and resolution. This can be set to Unknown, otherwise.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/reason
    originatorParty:
      description: A reference to a Party or PartyRole playing a specific role in context of the entity to which it is related.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/originatorParty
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
          description: 'The role the referred Party or PartyRole plays in the specific context of the entity it is linked to, such as ''initiator'', ''customer'', ''salesAgent'', ''user''; NOTE: If used to refer to a PartyRole, the PartyRole describes the role the respective engagedParty plays in a more general context, like e.g. ''Customer'', ''Manager''.'
          type: string
        partyOrPartyRole:
          type: object
          description: a reference to a Party or a PartyRole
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
    originatorResource:
      type: object
      description: Resource reference. A reference to a Resource or to the role that a resource plays in a specific context
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblem/properties/originatorResource
      anyOf:
      - type: object
        description: Resource reference, for when Resource is used by other entities.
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
        required:
        - '@referredType'
      - type: object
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
  type: object
  description: A Service Problem is an indication that a service is no longer functioning according to the agreement with its client(s). It is a condition where a service fails to meet its expected performance, availability, or quality standards, resulting in a negative impact on the customer experience or business operations. (TM Forum TMF656 Service Problem Management 5.1.0, OpenAPI component ServiceProblem; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  - description
  - priority
  - reason
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceProblem/schema.json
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

#### ServiceProblem NGSI-v2 key-values Example

Here is an example of a ServiceProblem in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceProblem:problemxxxx0000",
  "type": "ServiceProblem",
  "tmfId": "problemxxxx0000",
  "originatingSystem": "System_001",
  "category": "supplier.originated",
  "impactImportanceFactor": 0,
  "priority": 1,
  "description": "connection failure between Tokyo and Osaka",
  "problemEscalation": 0,
  "statusChangeDate": "2017-10-29T12:00:00.361Z",
  "statusChangeReason": "problem analysis has been completed in NP1",
  "resolutionDate": "2017-10-29T12:00:00.361Z",
  "status": "resolved",
  "reason": "Failure of resource NP1_Resource_1 in NP1",
  "affectedNumberOfServices": 2,
  "firstAlert": {
    "@type": "RelatedEntity",
    "role": "trigger",
    "entity": {
      "@type": "EntityRef",
      "@referredType": "TroubleTicket",
      "id": "NP1_TT_0000000",
      "href": "https://mycsp.com:8080/tmf-api/troubleTicketManagement/v5/troubleTicket/NP1_TT_000000"
    }
  },
  "responsibleParty": {
    "role": "Customer",
    "@type": "RelatedPartyRefOrPartyRoleRef",
    "partyOrPartyRole": {
      "@type": "PartyRef",
      "id": "456",
      "href": "http://serverlocation:port/tmf-api/partyManagement/v5/individual/456",
      "@referredType": "Individual"
    }
  },
  "originatorParty": {
    "role": "ServiceProvider",
    "@type": "RelatedPartyRefOrPartyRoleRef",
    "partyOrPartyRole": {
      "id": "SP_00001",
      "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/SP_00001",
      "name": "ABCompany",
      "@type": "PartyRef",
      "@referredType": "Organization"
    }
  },
  "relatedParty": [
    {
      "role": "Supplier",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "id": "789",
        "href": "http://serverlocation:port/tmf-api/partyManagement/v5/organization/789",
        "name": "NP1",
        "@referredType": "Organization"
      }
    },
    {
      "role": "Partner",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "id": "123",
        "href": "http://serverlocation:port/tmf-api/partyManagement/v5/organization/123",
        "name": "SP1",
        "@referredType": "Organization"
      }
    },
    {
      "role": "Partner",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "id": "321",
        "href": "http://serverlocation:port/tmf-api/partyManagement/v5/organization/321",
        "name": "SP2",
        "@referredType": "Organization"
      }
    }
  ],
  "affectedService": [
    "urn:ngsi-ld:Service:NP1_Tokyo_Osaka",
    "urn:ngsi-ld:Service:NP1_Tokyo_xxxx"
  ],
  "affectedResource": [
    "urn:ngsi-ld:Resource:NP1_RES_0001"
  ],
  "affectedLocation": [
    {
      "role": "VPN Endpoint",
      "@type": "RelatedPlaceRefOrValue",
      "place": {
        "@type": "PlaceRef",
        "@referredType": "GeographicAddress",
        "id": "Loc000000",
        "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/Loc000000/",
        "name": "144 Main Street Tokyo 51663556"
      }
    },
    {
      "role": "VPN Endpoint",
      "@type": "RelatedPlaceRefOrValue",
      "place": {
        "@type": "PlaceRef",
        "@referredType": "GeographicAddress",
        "id": "Loc000001",
        "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/Loc000001/",
        "name": "351 Main Street Osaka 3546365"
      }
    }
  ],
  "troubleTicket": [
    "urn:ngsi-ld:TroubleTicket:NP1_TT_0000000"
  ],
  "underlyingAlarm": [
    {
      "id": "NP1_A_0000000",
      "href": "https://mycsp.com:8080/tmf-api/alarmManagement/v5/resourceAlarm/NP1_A_000000",
      "@referredType": "ResourceAlarm",
      "@type": "ResourceAlarmRef"
    }
  ],
  "slaViolation": [
    {
      "id": "NP1_SLA_0000000",
      "href": "https://mycsp.com:8080/tmf-api/SLAManagement/v5/SLAViolationRef/NP1_SLA_000000",
      "@type": "SLAViolationRef",
      "@referredType": "SLAViolation"
    }
  ],
  "relatedEvent": [
    {
      "id": "prediction_0001",
      "href": "https://mycsp.com:8080/tmf-api/eventManagement/v5/event/prediction_0001",
      "eventTime": "2014-12-20T17:00:00Z",
      "@type": "EventRef",
      "@referredType": "Event"
    }
  ],
  "rootCauseService": [
    "urn:ngsi-ld:Service:NP1_Tokyo_Osaka"
  ],
  "rootCauseResource": [
    "urn:ngsi-ld:Resource:NP1_Resource_1"
  ],
  "parentProblem": [
    "urn:ngsi-ld:ServiceProblem:problemxxxx0001"
  ],
  "underlyingProblem": [
    "urn:ngsi-ld:ServiceProblem:problemxxxx0001"
  ],
  "trackingRecord": [
    {
      "description": "System cleared the problem",
      "systemId": "SNOW",
      "time": "2014-12-20T17:00:00Z",
      "user": "NPUSER1",
      "id": "TR_0001",
      "@type": "TrackingRecord"
    }
  ],
  "note": [
    {
      "id": "2241",
      "author": "customer care agent",
      "date": "2014-12-20T17:00:00Z",
      "text": "receive trouble ticket from NP1, and create this Service Problem",
      "@type": "Note"
    }
  ],
  "impactPattern": {
    "description": "Many services are at risk in this problem",
    "id": "TR_0002",
    "characteristic": [
      {
        "id": "CH_003",
        "name": "ServiceDisruption",
        "value": true,
        "valueType": "boolean",
        "@type": "BooleanCharacteristic"
      }
    ],
    "@type": "ImpactPattern"
  },
  "tmfType": "ServiceProblem",
  "source": "Adapted from the example payload 'ServiceProblem_retrieve_example_response' of the TMF656 Service Problem Management 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ServiceProblem NGSI-v2 normalized Example

Here is an example of a ServiceProblem in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceProblem:problemxxxx0000",
  "type": "ServiceProblem",
  "tmfId": {
    "type": "Text",
    "value": "problemxxxx0000"
  },
  "originatingSystem": {
    "type": "Text",
    "value": "System_001"
  },
  "category": {
    "type": "Text",
    "value": "supplier.originated"
  },
  "impactImportanceFactor": {
    "type": "Number",
    "value": 0
  },
  "priority": {
    "type": "Number",
    "value": 1
  },
  "description": {
    "type": "Text",
    "value": "connection failure between Tokyo and Osaka"
  },
  "problemEscalation": {
    "type": "Number",
    "value": 0
  },
  "statusChangeDate": {
    "type": "DateTime",
    "value": "2017-10-29T12:00:00.361Z"
  },
  "statusChangeReason": {
    "type": "Text",
    "value": "problem analysis has been completed in NP1"
  },
  "resolutionDate": {
    "type": "DateTime",
    "value": "2017-10-29T12:00:00.361Z"
  },
  "status": {
    "type": "Text",
    "value": "resolved"
  },
  "reason": {
    "type": "Text",
    "value": "Failure of resource NP1_Resource_1 in NP1"
  },
  "affectedNumberOfServices": {
    "type": "Number",
    "value": 2
  },
  "firstAlert": {
    "type": "StructuredValue",
    "value": {
      "@type": "RelatedEntity",
      "role": "trigger",
      "entity": {
        "@type": "EntityRef",
        "@referredType": "TroubleTicket",
        "id": "NP1_TT_0000000",
        "href": "https://mycsp.com:8080/tmf-api/troubleTicketManagement/v5/troubleTicket/NP1_TT_000000"
      }
    }
  },
  "responsibleParty": {
    "type": "StructuredValue",
    "value": {
      "role": "Customer",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "id": "456",
        "href": "http://serverlocation:port/tmf-api/partyManagement/v5/individual/456",
        "@referredType": "Individual"
      }
    }
  },
  "originatorParty": {
    "type": "StructuredValue",
    "value": {
      "role": "ServiceProvider",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "SP_00001",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/SP_00001",
        "name": "ABCompany",
        "@type": "PartyRef",
        "@referredType": "Organization"
      }
    }
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "Supplier",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "id": "789",
          "href": "http://serverlocation:port/tmf-api/partyManagement/v5/organization/789",
          "name": "NP1",
          "@referredType": "Organization"
        }
      },
      {
        "role": "Partner",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "id": "123",
          "href": "http://serverlocation:port/tmf-api/partyManagement/v5/organization/123",
          "name": "SP1",
          "@referredType": "Organization"
        }
      },
      {
        "role": "Partner",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "id": "321",
          "href": "http://serverlocation:port/tmf-api/partyManagement/v5/organization/321",
          "name": "SP2",
          "@referredType": "Organization"
        }
      }
    ]
  },
  "affectedService": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Service:NP1_Tokyo_Osaka",
      "urn:ngsi-ld:Service:NP1_Tokyo_xxxx"
    ]
  },
  "affectedResource": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Resource:NP1_RES_0001"
    ]
  },
  "affectedLocation": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "VPN Endpoint",
        "@type": "RelatedPlaceRefOrValue",
        "place": {
          "@type": "PlaceRef",
          "@referredType": "GeographicAddress",
          "id": "Loc000000",
          "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/Loc000000/",
          "name": "144 Main Street Tokyo 51663556"
        }
      },
      {
        "role": "VPN Endpoint",
        "@type": "RelatedPlaceRefOrValue",
        "place": {
          "@type": "PlaceRef",
          "@referredType": "GeographicAddress",
          "id": "Loc000001",
          "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/Loc000001/",
          "name": "351 Main Street Osaka 3546365"
        }
      }
    ]
  },
  "troubleTicket": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:TroubleTicket:NP1_TT_0000000"
    ]
  },
  "underlyingAlarm": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "NP1_A_0000000",
        "href": "https://mycsp.com:8080/tmf-api/alarmManagement/v5/resourceAlarm/NP1_A_000000",
        "@referredType": "ResourceAlarm",
        "@type": "ResourceAlarmRef"
      }
    ]
  },
  "slaViolation": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "NP1_SLA_0000000",
        "href": "https://mycsp.com:8080/tmf-api/SLAManagement/v5/SLAViolationRef/NP1_SLA_000000",
        "@type": "SLAViolationRef",
        "@referredType": "SLAViolation"
      }
    ]
  },
  "relatedEvent": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "prediction_0001",
        "href": "https://mycsp.com:8080/tmf-api/eventManagement/v5/event/prediction_0001",
        "eventTime": "2014-12-20T17:00:00Z",
        "@type": "EventRef",
        "@referredType": "Event"
      }
    ]
  },
  "rootCauseService": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Service:NP1_Tokyo_Osaka"
    ]
  },
  "rootCauseResource": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Resource:NP1_Resource_1"
    ]
  },
  "parentProblem": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ServiceProblem:problemxxxx0001"
    ]
  },
  "underlyingProblem": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ServiceProblem:problemxxxx0001"
    ]
  },
  "trackingRecord": {
    "type": "StructuredValue",
    "value": [
      {
        "description": "System cleared the problem",
        "systemId": "SNOW",
        "time": "2014-12-20T17:00:00Z",
        "user": "NPUSER1",
        "id": "TR_0001",
        "@type": "TrackingRecord"
      }
    ]
  },
  "note": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "2241",
        "author": "customer care agent",
        "date": "2014-12-20T17:00:00Z",
        "text": "receive trouble ticket from NP1, and create this Service Problem",
        "@type": "Note"
      }
    ]
  },
  "impactPattern": {
    "type": "StructuredValue",
    "value": {
      "description": "Many services are at risk in this problem",
      "id": "TR_0002",
      "characteristic": [
        {
          "id": "CH_003",
          "name": "ServiceDisruption",
          "value": true,
          "valueType": "boolean",
          "@type": "BooleanCharacteristic"
        }
      ],
      "@type": "ImpactPattern"
    }
  },
  "tmfType": {
    "type": "Text",
    "value": "ServiceProblem"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'ServiceProblem_retrieve_example_response' of the TMF656 Service Problem Management 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ServiceProblem NGSI-LD key-values Example

Here is an example of a ServiceProblem in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceProblem:problemxxxx0000",
  "type": "ServiceProblem",
  "tmfId": "problemxxxx0000",
  "originatingSystem": "System_001",
  "category": "supplier.originated",
  "impactImportanceFactor": 0,
  "priority": 1,
  "description": "connection failure between Tokyo and Osaka",
  "problemEscalation": 0,
  "statusChangeDate": "2017-10-29T12:00:00.361Z",
  "statusChangeReason": "problem analysis has been completed in NP1",
  "resolutionDate": "2017-10-29T12:00:00.361Z",
  "status": "resolved",
  "reason": "Failure of resource NP1_Resource_1 in NP1",
  "affectedNumberOfServices": 2,
  "firstAlert": {
    "@type": "RelatedEntity",
    "role": "trigger",
    "entity": {
      "@type": "EntityRef",
      "@referredType": "TroubleTicket",
      "id": "NP1_TT_0000000",
      "href": "https://mycsp.com:8080/tmf-api/troubleTicketManagement/v5/troubleTicket/NP1_TT_000000"
    }
  },
  "responsibleParty": {
    "role": "Customer",
    "@type": "RelatedPartyRefOrPartyRoleRef",
    "partyOrPartyRole": {
      "@type": "PartyRef",
      "id": "456",
      "href": "http://serverlocation:port/tmf-api/partyManagement/v5/individual/456",
      "@referredType": "Individual"
    }
  },
  "originatorParty": {
    "role": "ServiceProvider",
    "@type": "RelatedPartyRefOrPartyRoleRef",
    "partyOrPartyRole": {
      "id": "SP_00001",
      "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/SP_00001",
      "name": "ABCompany",
      "@type": "PartyRef",
      "@referredType": "Organization"
    }
  },
  "relatedParty": [
    {
      "role": "Supplier",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "id": "789",
        "href": "http://serverlocation:port/tmf-api/partyManagement/v5/organization/789",
        "name": "NP1",
        "@referredType": "Organization"
      }
    },
    {
      "role": "Partner",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "id": "123",
        "href": "http://serverlocation:port/tmf-api/partyManagement/v5/organization/123",
        "name": "SP1",
        "@referredType": "Organization"
      }
    },
    {
      "role": "Partner",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "id": "321",
        "href": "http://serverlocation:port/tmf-api/partyManagement/v5/organization/321",
        "name": "SP2",
        "@referredType": "Organization"
      }
    }
  ],
  "affectedService": [
    "urn:ngsi-ld:Service:NP1_Tokyo_Osaka",
    "urn:ngsi-ld:Service:NP1_Tokyo_xxxx"
  ],
  "affectedResource": [
    "urn:ngsi-ld:Resource:NP1_RES_0001"
  ],
  "affectedLocation": [
    {
      "role": "VPN Endpoint",
      "@type": "RelatedPlaceRefOrValue",
      "place": {
        "@type": "PlaceRef",
        "@referredType": "GeographicAddress",
        "id": "Loc000000",
        "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/Loc000000/",
        "name": "144 Main Street Tokyo 51663556"
      }
    },
    {
      "role": "VPN Endpoint",
      "@type": "RelatedPlaceRefOrValue",
      "place": {
        "@type": "PlaceRef",
        "@referredType": "GeographicAddress",
        "id": "Loc000001",
        "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/Loc000001/",
        "name": "351 Main Street Osaka 3546365"
      }
    }
  ],
  "troubleTicket": [
    "urn:ngsi-ld:TroubleTicket:NP1_TT_0000000"
  ],
  "underlyingAlarm": [
    {
      "id": "NP1_A_0000000",
      "href": "https://mycsp.com:8080/tmf-api/alarmManagement/v5/resourceAlarm/NP1_A_000000",
      "@referredType": "ResourceAlarm",
      "@type": "ResourceAlarmRef"
    }
  ],
  "slaViolation": [
    {
      "id": "NP1_SLA_0000000",
      "href": "https://mycsp.com:8080/tmf-api/SLAManagement/v5/SLAViolationRef/NP1_SLA_000000",
      "@type": "SLAViolationRef",
      "@referredType": "SLAViolation"
    }
  ],
  "relatedEvent": [
    {
      "id": "prediction_0001",
      "href": "https://mycsp.com:8080/tmf-api/eventManagement/v5/event/prediction_0001",
      "eventTime": "2014-12-20T17:00:00Z",
      "@type": "EventRef",
      "@referredType": "Event"
    }
  ],
  "rootCauseService": [
    "urn:ngsi-ld:Service:NP1_Tokyo_Osaka"
  ],
  "rootCauseResource": [
    "urn:ngsi-ld:Resource:NP1_Resource_1"
  ],
  "parentProblem": [
    "urn:ngsi-ld:ServiceProblem:problemxxxx0001"
  ],
  "underlyingProblem": [
    "urn:ngsi-ld:ServiceProblem:problemxxxx0001"
  ],
  "trackingRecord": [
    {
      "description": "System cleared the problem",
      "systemId": "SNOW",
      "time": "2014-12-20T17:00:00Z",
      "user": "NPUSER1",
      "id": "TR_0001",
      "@type": "TrackingRecord"
    }
  ],
  "note": [
    {
      "id": "2241",
      "author": "customer care agent",
      "date": "2014-12-20T17:00:00Z",
      "text": "receive trouble ticket from NP1, and create this Service Problem",
      "@type": "Note"
    }
  ],
  "impactPattern": {
    "description": "Many services are at risk in this problem",
    "id": "TR_0002",
    "characteristic": [
      {
        "id": "CH_003",
        "name": "ServiceDisruption",
        "value": true,
        "valueType": "boolean",
        "@type": "BooleanCharacteristic"
      }
    ],
    "@type": "ImpactPattern"
  },
  "tmfType": "ServiceProblem",
  "source": "Adapted from the example payload 'ServiceProblem_retrieve_example_response' of the TMF656 Service Problem Management 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceProblem/context.jsonld"
  ]
}
```

</details>

#### ServiceProblem NGSI-LD normalized Example

Here is an example of a ServiceProblem in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceProblem:problemxxxx0000",
  "type": "ServiceProblem",
  "tmfId": {
    "type": "Property",
    "value": "problemxxxx0000"
  },
  "originatingSystem": {
    "type": "Property",
    "value": "System_001"
  },
  "category": {
    "type": "Property",
    "value": "supplier.originated"
  },
  "impactImportanceFactor": {
    "type": "Property",
    "value": 0
  },
  "priority": {
    "type": "Property",
    "value": 1
  },
  "description": {
    "type": "Property",
    "value": "connection failure between Tokyo and Osaka"
  },
  "problemEscalation": {
    "type": "Property",
    "value": 0
  },
  "statusChangeDate": {
    "type": "Property",
    "value": "2017-10-29T12:00:00.361Z"
  },
  "statusChangeReason": {
    "type": "Property",
    "value": "problem analysis has been completed in NP1"
  },
  "resolutionDate": {
    "type": "Property",
    "value": "2017-10-29T12:00:00.361Z"
  },
  "status": {
    "type": "Property",
    "value": "resolved"
  },
  "reason": {
    "type": "Property",
    "value": "Failure of resource NP1_Resource_1 in NP1"
  },
  "affectedNumberOfServices": {
    "type": "Property",
    "value": 2
  },
  "firstAlert": {
    "type": "Property",
    "value": {
      "@type": "RelatedEntity",
      "role": "trigger",
      "entity": {
        "@type": "EntityRef",
        "@referredType": "TroubleTicket",
        "id": "NP1_TT_0000000",
        "href": "https://mycsp.com:8080/tmf-api/troubleTicketManagement/v5/troubleTicket/NP1_TT_000000"
      }
    }
  },
  "responsibleParty": {
    "type": "Property",
    "value": {
      "role": "Customer",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "id": "456",
        "href": "http://serverlocation:port/tmf-api/partyManagement/v5/individual/456",
        "@referredType": "Individual"
      }
    }
  },
  "originatorParty": {
    "type": "Property",
    "value": {
      "role": "ServiceProvider",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "SP_00001",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/SP_00001",
        "name": "ABCompany",
        "@type": "PartyRef",
        "@referredType": "Organization"
      }
    }
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "Supplier",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "id": "789",
          "href": "http://serverlocation:port/tmf-api/partyManagement/v5/organization/789",
          "name": "NP1",
          "@referredType": "Organization"
        }
      },
      {
        "role": "Partner",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "id": "123",
          "href": "http://serverlocation:port/tmf-api/partyManagement/v5/organization/123",
          "name": "SP1",
          "@referredType": "Organization"
        }
      },
      {
        "role": "Partner",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "id": "321",
          "href": "http://serverlocation:port/tmf-api/partyManagement/v5/organization/321",
          "name": "SP2",
          "@referredType": "Organization"
        }
      }
    ]
  },
  "affectedService": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Service:NP1_Tokyo_Osaka",
      "urn:ngsi-ld:Service:NP1_Tokyo_xxxx"
    ]
  },
  "affectedResource": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Resource:NP1_RES_0001"
    ]
  },
  "affectedLocation": {
    "type": "Property",
    "value": [
      {
        "role": "VPN Endpoint",
        "@type": "RelatedPlaceRefOrValue",
        "place": {
          "@type": "PlaceRef",
          "@referredType": "GeographicAddress",
          "id": "Loc000000",
          "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/Loc000000/",
          "name": "144 Main Street Tokyo 51663556"
        }
      },
      {
        "role": "VPN Endpoint",
        "@type": "RelatedPlaceRefOrValue",
        "place": {
          "@type": "PlaceRef",
          "@referredType": "GeographicAddress",
          "id": "Loc000001",
          "href": "https://mycsp.com:8080/tmf-api/geographicAddressManagement/v5/geographicAddress/Loc000001/",
          "name": "351 Main Street Osaka 3546365"
        }
      }
    ]
  },
  "troubleTicket": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:TroubleTicket:NP1_TT_0000000"
    ]
  },
  "underlyingAlarm": {
    "type": "Property",
    "value": [
      {
        "id": "NP1_A_0000000",
        "href": "https://mycsp.com:8080/tmf-api/alarmManagement/v5/resourceAlarm/NP1_A_000000",
        "@referredType": "ResourceAlarm",
        "@type": "ResourceAlarmRef"
      }
    ]
  },
  "slaViolation": {
    "type": "Property",
    "value": [
      {
        "id": "NP1_SLA_0000000",
        "href": "https://mycsp.com:8080/tmf-api/SLAManagement/v5/SLAViolationRef/NP1_SLA_000000",
        "@type": "SLAViolationRef",
        "@referredType": "SLAViolation"
      }
    ]
  },
  "relatedEvent": {
    "type": "Property",
    "value": [
      {
        "id": "prediction_0001",
        "href": "https://mycsp.com:8080/tmf-api/eventManagement/v5/event/prediction_0001",
        "eventTime": "2014-12-20T17:00:00Z",
        "@type": "EventRef",
        "@referredType": "Event"
      }
    ]
  },
  "rootCauseService": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Service:NP1_Tokyo_Osaka"
    ]
  },
  "rootCauseResource": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Resource:NP1_Resource_1"
    ]
  },
  "parentProblem": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ServiceProblem:problemxxxx0001"
    ]
  },
  "underlyingProblem": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ServiceProblem:problemxxxx0001"
    ]
  },
  "trackingRecord": {
    "type": "Property",
    "value": [
      {
        "description": "System cleared the problem",
        "systemId": "SNOW",
        "time": "2014-12-20T17:00:00Z",
        "user": "NPUSER1",
        "id": "TR_0001",
        "@type": "TrackingRecord"
      }
    ]
  },
  "note": {
    "type": "Property",
    "value": [
      {
        "id": "2241",
        "author": "customer care agent",
        "date": "2014-12-20T17:00:00Z",
        "text": "receive trouble ticket from NP1, and create this Service Problem",
        "@type": "Note"
      }
    ]
  },
  "impactPattern": {
    "type": "Property",
    "value": {
      "description": "Many services are at risk in this problem",
      "id": "TR_0002",
      "characteristic": [
        {
          "id": "CH_003",
          "name": "ServiceDisruption",
          "value": true,
          "valueType": "boolean",
          "@type": "BooleanCharacteristic"
        }
      ],
      "@type": "ImpactPattern"
    }
  },
  "tmfType": {
    "type": "Property",
    "value": "ServiceProblem"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'ServiceProblem_retrieve_example_response' of the TMF656 Service Problem Management 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceProblem/context.jsonld"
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

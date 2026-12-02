<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ServiceOrder
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **ServiceOrder (TM Forum TMF641 API ServiceOrdering 4.2.0, Swagger definition ServiceOrder; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ServiceOrder:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ServiceOrder'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceOrder:&lt;tmfId&gt;. ID created on repository side. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/id](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/id)
- `href[string]`: Hyperlink to access the order. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/href](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/href)
- `cancellationDate[date-time]`: Date when the order is cancelled. This is used when order is cancelled. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/cancellationDate](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/cancellationDate)
- `cancellationReason[string]`: Reason why the order is cancelled. This is used when order is cancelled. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/cancellationReason](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/cancellationReason)
- `category[string]`: Used to categorize the order, useful for the OM system, such as: Broadband, TVOption. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/category](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/category)
- `completionDate[date-time]`: Effective delivery date amended by the provider. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/completionDate](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/completionDate)
- `description[string]`: A free-text description of the service order. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/description](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/description)
- `expectedCompletionDate[date-time]`: Expected delivery date amended by the provider. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/expectedCompletionDate](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/expectedCompletionDate)
- `externalId[string]`: ID given by the consumer to facilitate searches. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/externalId](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/externalId)
- `lastUpdate[date-time]`: Date and time of the last update. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/lastUpdate](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/lastUpdate)
- `notificationContact[string]`: Contact attached to the order to send back information regarding this order. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/notificationContact](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/notificationContact)
- `orderDate[date-time]`: . Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/orderDate.](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/orderDate.)
- `priority[string]`: Can be used by consumers to prioritize orders in a Service Order Management system. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/priority](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/priority)
- `requestedCompletionDate[date-time]`: Requested delivery date from the requestors perspective. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/requestedCompletionDate](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/requestedCompletionDate)
- `requestedStartDate[date-time]`: Order start date wished by the requestor. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/requestedStartDate](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/requestedStartDate)
- `startDate[date-time]`: Date when the order was started for processing. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/startDate](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/startDate)
- `errorMessage[array]`: the error(s) cause an order status change. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/errorMessage](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/errorMessage)
- `externalReference[array]`: External reference of the individual or reference in other system. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/externalReference](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/externalReference)
- `jeopardyAlert[array]`: A list of jeopardy alerts related to this order. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/jeopardyAlert](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/jeopardyAlert)
- `milestone[array]`: A list of milestones related to this order. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/milestone](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/milestone)
- `note[array]`: Extra-information about the order; e.g. useful to add extra delivery information that could be useful for a human process. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/note](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/note)
- `orderCharacteristic[array]`: A list of characteristics that characterize this order. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/orderCharacteristic](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/orderCharacteristic)
- `orderRelationship[array]`: A list of service orders related to this order (e.g. prerequisite, dependent on). Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/orderRelationship](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/orderRelationship)
- `orderSpecification[uri]`: a reference to the associated order specification. In TMF this is a EntitySpecificationRef object; here the NGSI-LD id of the referenced EntitySpecification entity (urn:ngsi-ld:EntitySpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/orderSpecification](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/orderSpecification)
- `relatedEntity[array]`: A list of related entity in relationship with this service. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/relatedEntity](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/relatedEntity)
- `relatedParty[array]`: A list of parties which are involved in this order and the role they are playing. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/relatedParty](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/relatedParty)
- `serviceOrderItem[array]`: A list of service order items to be processed by this order. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/serviceOrderItem](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/serviceOrderItem)
- `state[string]`: State of the order: described in the state-machine diagram. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/state](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/state)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/@baseType](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/@schemaLocation](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ServiceOrder' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/@type](https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/@type)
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
ServiceOrder:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ServiceOrder:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ServiceOrder
      description: NGSI-LD Entity type. It must be equal to 'ServiceOrder'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceOrder:<tmfId>. ID created on repository side
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/id
    href:
      type: string
      description: Hyperlink to access the order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/href
    cancellationDate:
      type: string
      format: date-time
      description: Date when the order is cancelled. This is used when order is cancelled.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/cancellationDate
    cancellationReason:
      type: string
      description: Reason why the order is cancelled. This is used when order is cancelled.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/cancellationReason
    category:
      type: string
      description: 'Used to categorize the order, useful for the OM system, such as: Broadband, TVOption'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/category
    completionDate:
      type: string
      format: date-time
      description: Effective delivery date amended by the provider
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/completionDate
    description:
      type: string
      description: A free-text description of the service order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/description
    expectedCompletionDate:
      type: string
      format: date-time
      description: Expected delivery date amended by the provider
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/expectedCompletionDate
    externalId:
      type: string
      description: ID given by the consumer to facilitate searches
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/externalId
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/lastUpdate
    notificationContact:
      type: string
      description: Contact attached to the order to send back information regarding this order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/notificationContact
    orderDate:
      type: string
      format: date-time
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/orderDate.
    priority:
      type: string
      description: Can be used by consumers to prioritize orders in a Service Order Management system
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/priority
    requestedCompletionDate:
      type: string
      format: date-time
      description: Requested delivery date from the requestors perspective
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/requestedCompletionDate
    requestedStartDate:
      type: string
      format: date-time
      description: Order start date wished by the requestor
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/requestedStartDate
    startDate:
      type: string
      format: date-time
      description: Date when the order was started for processing
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/startDate
    errorMessage:
      type: array
      items:
        type: object
        description: A ServiceOrderErrorMessage represents an error that causes a status change in a service order.
        properties:
          code:
            type: string
            description: error code
          message:
            type: string
            description: More details and corrective actions related to the error
          reason:
            type: string
            description: Explanation of the reason for the error
          referenceError:
            type: string
            format: uri
            description: URI of documentation describing the error
          status:
            type: string
            description: error code extension like sys-ABC-2001
          timestamp:
            type: string
            format: date-time
            description: Date when the error happened
          serviceOrderItem:
            type: array
            items:
              type: object
              properties:
                itemId:
                  type: string
                  description: Identifier of the line item
                serviceOrderHref:
                  type: string
                  format: uri
                  description: Link to the order to which this item belongs to
                serviceOrderId:
                  type: string
                  description: Identifier of the order that this item belongs to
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
            description: A list of order items corresponded to this error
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
      description: the error(s) cause an order status change
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/errorMessage
    externalReference:
      type: array
      items:
        type: object
        description: External reference of the individual or reference in other system
        required:
        - name
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          externalReferenceType:
            type: string
            description: Type of the external reference
          name:
            type: string
            description: External reference name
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
      description: External reference of the individual or reference in other system
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/externalReference
    jeopardyAlert:
      type: array
      items:
        type: object
        description: A ServiceOrderJeopardyAlert represents a predicted exception during a service order processing that would brings risk to complete successfully the ordetr.
        properties:
          id:
            type: string
            description: identifier of the JeopardyAlert
          alertDate:
            type: string
            format: date-time
            description: A date time( DateTime). The date that the alert issued
          exception:
            type: string
            description: The exception associated with this jeopardy alert
          jeopardyType:
            type: string
            description: A string represents the type of jeopardy/risk like Normal, Hazard, Critical, ...
          message:
            type: string
            description: A string represents the message of the alert
          name:
            type: string
            description: A string used to give a name to the jeopardy alert
          serviceOrderItem:
            type: array
            items:
              type: object
              properties:
                itemId:
                  type: string
                  description: Identifier of the line item
                serviceOrderHref:
                  type: string
                  format: uri
                  description: Link to the order to which this item belongs to
                serviceOrderId:
                  type: string
                  description: Identifier of the order that this item belongs to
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
            description: A list of order items corresponded to this alert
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
      description: A list of jeopardy alerts related to this order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/jeopardyAlert
    milestone:
      type: array
      items:
        type: object
        description: ServiceOrderMilestone represents an action or event marking a significant change or stage in processing of a service order.
        properties:
          id:
            type: string
            description: identifier of the Milestone
          description:
            type: string
            description: free-text description of the Milestone
          message:
            type: string
            description: A string represents the message of the milestone
          milestoneDate:
            type: string
            format: date-time
            description: A date time( DateTime). The date that the milestone happens
          name:
            type: string
            description: A string used to give a name to the milestone
          status:
            type: string
            description: The milestone status
          serviceOrderItem:
            type: array
            items:
              type: object
              properties:
                itemId:
                  type: string
                  description: Identifier of the line item
                serviceOrderHref:
                  type: string
                  format: uri
                  description: Link to the order to which this item belongs to
                serviceOrderId:
                  type: string
                  description: Identifier of the order that this item belongs to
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
            description: A list of order items corresponded to this milestone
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
      description: A list of milestones related to this order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/milestone
    note:
      type: array
      items:
        type: object
        description: Extra information about a given entity
        required:
        - text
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
      description: Extra-information about the order; e.g. useful to add extra delivery information that could be useful for a human process
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/note
    orderCharacteristic:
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
              description: Another Characteristic that is related to the current Characteristic.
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
      description: A list of characteristics that characterize this order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/orderCharacteristic
    orderRelationship:
      type: array
      items:
        type: object
        description: Linked service order to the one containing this attribute
        required:
        - id
        - relationshipType
        properties:
          id:
            type: string
            description: The id of the related order
          href:
            type: string
            description: A hyperlink to the related order
          relationshipType:
            type: string
            description: 'The type of related order, such as: [dependency] if the order needs to be [not started] until another order item is complete (a service order in this case) or [cross-ref] to keep track of the source order (a productOrder)'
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
            description: The entity type of the related order
      description: A list of service orders related to this order (e.g. prerequisite, dependent on)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/orderRelationship
    orderSpecification:
      type: string
      format: uri
      description: a reference to the associated order specification. In TMF this is a EntitySpecificationRef object; here the NGSI-LD id of the referenced EntitySpecification entity (urn:ngsi-ld:EntitySpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/orderSpecification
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
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/relatedEntity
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
      description: A list of parties which are involved in this order and the role they are playing
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/relatedParty
    serviceOrderItem:
      type: array
      items:
        type: object
        required:
        - id
        - action
        - service
        properties:
          id:
            type: string
            description: Identifier of the individual line item
          name:
            type: string
            description: Name of the orderItem
          otherAction:
            type: string
            description: The type of action when action is 'other'
          quantity:
            type: integer
            description: Quantity ordered
          action:
            type: string
            description: 'The action to be carried out on the Service. Can be: add, modify, delete, noChange, other'
            enum:
            - add
            - modify
            - delete
            - noChange
            - other
          appointment:
            type: object
            description: An appointment that was set up with a related party for this order item
            properties:
              id:
                type: string
                description: The identifier of the referred appointment
              href:
                type: string
                description: The reference of the appointment
              description:
                type: string
                description: An explanatory text regarding the appointment made with a party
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
                description: The actual type of the target instance when needed for disambiguation
            required:
            - id
          errorMessage:
            type: array
            items:
              type: object
              description: A ServiceOrderItemErrorMessage represents an error that causes a status change in a service order item.
              properties:
                code:
                  type: string
                  description: error code
                message:
                  type: string
                  description: More details and corrective actions related to the error
                reason:
                  type: string
                  description: Explanation of the reason for the error
                referenceError:
                  type: string
                  format: uri
                  description: URI of documentation describing the error
                status:
                  type: string
                  description: error code extension like sys-ABC-2001
                timestamp:
                  type: string
                  format: date-time
                  description: Date when the error happened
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
            description: the error(s) cause an order item status change
          modifyPath:
            type: array
            items:
              type: object
              description: Path structure
              required:
              - op
              - path
              properties:
                from:
                  type: string
                  description: A string containing a JSON Pointer value.
                op:
                  type: string
                  description: The operation to be performed
                path:
                  type: string
                  description: A JSON-Pointer
                value:
                  type: object
                  description: The value to be used within the operations.
            description: A list of modification items provided for the service update when serviceOrderItem action is modify
          orderItemCharacteristic:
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
                    description: Another Characteristic that is related to the current Characteristic.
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
            description: A list of characteristics that characterize this order item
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
            description: A list of parties which are involved in this order and the role they are playing
          service:
            type: object
            description: The Service to be acted on by the order item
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
              externalIdentifier:
                type: array
                items:
                  type: object
                  description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
                  required:
                  - id
                  properties:
                    id:
                      examples:
                      - MC2255771199555
                      type: string
                      description: identification of the entity within the external system.
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    externalIdentifierType:
                      examples:
                      - ProductOrder
                      type: string
                      description: Type of the identification, typically would be the type of the entity within the external system
                    owner:
                      examples:
                      - MagentoCommerce
                      type: string
                      description: Name of the external system that owns the entity.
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
                description: A list of external identifiers assoicated with this service
              feature:
                type: array
                items:
                  type: object
                  description: Configuration feature.
                  required:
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
                      description: When sub-classing, this defines the sub-class Extensible name
                description: A list of feature associated with this service
              note:
                type: array
                items:
                  type: object
                  description: Extra information about a given entity
                  required:
                  - text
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
              operatingStatus:
                type: string
                description: Indicates how a service is currently performing or operating. It is a logical representation of the service operating behaviour and is determined/managed by the service provider.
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
              operatingStatusContextUpdate:
                type: object
                description: Additional information describing the context of operatingStatus and is determined/managed by the service provider.
                properties:
                  id:
                    type: string
                    description: Identifier of the context update
                  lastUpdate:
                    type: string
                    format: date-time
                    description: The date and time the status/state last changed.
                  reason:
                    type: string
                    description: The reason/context for the current value of the status/state.
                  relatedEntity:
                    type: array
                    items:
                      $ref: '#/$defs/EntityRef'
                    description: A list of entities that represent observations, anomalies or managing entities etc associated to the current status/state value.
                  relatedParty:
                    type: array
                    items:
                      $ref: '#/$defs/RelatedParty'
                    description: List of parties associated to the current status/state value.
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
                  required:
                  - itemId
                  properties:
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
                      $ref: '#/$defs/ServiceOrderItemActionType'
                      description: Action of the related order item for this service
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
                  type: object
                  required:
                  - relationshipType
                  properties:
                    relationshipType:
                      type: string
                    service:
                      $ref: '#/$defs/ServiceRefOrValue'
                    serviceRelationshipCharacteristic:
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
                      description: When sub-classing, this defines the sub-class Extensible name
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
                - suspended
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
          serviceOrderItem:
            type: array
            items:
              $ref: '#/$defs/ServiceOrderItem'
            description: A list of order items embedded to this order item
          serviceOrderItemRelationship:
            type: array
            items:
              type: object
              description: Linked service order item to the one containing this attribute
              properties:
                relationshipType:
                  type: string
                  description: 'The type of related order item, can be: dependency if the order item needs to be not started until another order item is complete'
                orderItem:
                  type: object
                  properties:
                    itemId:
                      type: string
                      description: Identifier of the line item
                    serviceOrderHref:
                      type: string
                      format: uri
                      description: Link to the order to which this item belongs to
                    serviceOrderId:
                      type: string
                      description: Identifier of the order that this item belongs to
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
                  description: A service order item in relationship with this order item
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
            description: A list of order items related to this order item
          state:
            type: string
            description: 'State of the order item: described in the state machine diagram. This is the requested state.'
            enum:
            - acknowledged
            - rejected
            - pending
            - held
            - inProgress
            - cancelled
            - completed
            - failed
            - assessingCancellation
            - pendingCancellation
            - partial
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
      description: A list of service order items to be processed by this order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/serviceOrderItem
    state:
      type: string
      enum:
      - acknowledged
      - rejected
      - pending
      - held
      - inProgress
      - cancelled
      - completed
      - failed
      - partial
      - assessingCancellation
      - pendingCancellation
      description: 'State of the order: described in the state-machine diagram'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/state
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ServiceOrder'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF641_ServiceOrder/blob/v4.2.0/TMF641-ServiceOrdering-v4.2.0.swagger.json#/definitions/ServiceOrder/properties/@type
  type: object
  description: ServiceOrder (TM Forum TMF641 API ServiceOrdering 4.2.0, Swagger definition ServiceOrder; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceOrder/schema.json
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

#### ServiceOrder NGSI-v2 key-values Example

Here is an example of a ServiceOrder in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceOrder:1de859e8-0000-4000-8000-1740ba669e0e",
  "type": "ServiceOrder",
  "tmfId": "1de859e8-0000-4000-8000-1740ba669e0e",
  "tmfType": "ServiceOrder",
  "cancellationDate": "2026-01-15T10:00:00Z",
  "cancellationReason": "example cancellationReason",
  "category": "example category",
  "completionDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative ServiceOrder (synthetic example generated from the TMF641 schema).",
  "expectedCompletionDate": "2026-01-15T10:00:00Z",
  "externalId": "example externalId",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "notificationContact": "example notificationContact",
  "orderDate": "2026-01-15T10:00:00Z",
  "priority": "example priority",
  "requestedCompletionDate": "2026-01-15T10:00:00Z",
  "requestedStartDate": "2026-01-15T10:00:00Z",
  "startDate": "2026-01-15T10:00:00Z",
  "orderSpecification": "urn:ngsi-ld:EntitySpecification:594a3f20-0000-4000-8000-f4c459a87659",
  "state": "acknowledged",
  "source": "Synthetic example generated from the TMF641 API ServiceOrdering 4.2.0 Swagger schema (the specification has no example payload for ServiceOrder); values are placeholders, not real data."
}
```

</details>

#### ServiceOrder NGSI-v2 normalized Example

Here is an example of a ServiceOrder in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceOrder:1de859e8-0000-4000-8000-1740ba669e0e",
  "type": "ServiceOrder",
  "tmfId": {
    "type": "Text",
    "value": "1de859e8-0000-4000-8000-1740ba669e0e"
  },
  "tmfType": {
    "type": "Text",
    "value": "ServiceOrder"
  },
  "cancellationDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "cancellationReason": {
    "type": "Text",
    "value": "example cancellationReason"
  },
  "category": {
    "type": "Text",
    "value": "example category"
  },
  "completionDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative ServiceOrder (synthetic example generated from the TMF641 schema)."
  },
  "expectedCompletionDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "externalId": {
    "type": "Text",
    "value": "example externalId"
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "notificationContact": {
    "type": "Text",
    "value": "example notificationContact"
  },
  "orderDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "priority": {
    "type": "Text",
    "value": "example priority"
  },
  "requestedCompletionDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "requestedStartDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "startDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "orderSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:EntitySpecification:594a3f20-0000-4000-8000-f4c459a87659"
  },
  "state": {
    "type": "Text",
    "value": "acknowledged"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF641 API ServiceOrdering 4.2.0 Swagger schema (the specification has no example payload for ServiceOrder); values are placeholders, not real data."
  }
}
```

</details>

#### ServiceOrder NGSI-LD key-values Example

Here is an example of a ServiceOrder in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceOrder:1de859e8-0000-4000-8000-1740ba669e0e",
  "type": "ServiceOrder",
  "tmfId": "1de859e8-0000-4000-8000-1740ba669e0e",
  "tmfType": "ServiceOrder",
  "cancellationDate": "2026-01-15T10:00:00Z",
  "cancellationReason": "example cancellationReason",
  "category": "example category",
  "completionDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative ServiceOrder (synthetic example generated from the TMF641 schema).",
  "expectedCompletionDate": "2026-01-15T10:00:00Z",
  "externalId": "example externalId",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "notificationContact": "example notificationContact",
  "orderDate": "2026-01-15T10:00:00Z",
  "priority": "example priority",
  "requestedCompletionDate": "2026-01-15T10:00:00Z",
  "requestedStartDate": "2026-01-15T10:00:00Z",
  "startDate": "2026-01-15T10:00:00Z",
  "orderSpecification": "urn:ngsi-ld:EntitySpecification:594a3f20-0000-4000-8000-f4c459a87659",
  "state": "acknowledged",
  "source": "Synthetic example generated from the TMF641 API ServiceOrdering 4.2.0 Swagger schema (the specification has no example payload for ServiceOrder); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceOrder/context.jsonld"
  ]
}
```

</details>

#### ServiceOrder NGSI-LD normalized Example

Here is an example of a ServiceOrder in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceOrder:1de859e8-0000-4000-8000-1740ba669e0e",
  "type": "ServiceOrder",
  "tmfId": {
    "type": "Property",
    "value": "1de859e8-0000-4000-8000-1740ba669e0e"
  },
  "tmfType": {
    "type": "Property",
    "value": "ServiceOrder"
  },
  "cancellationDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "cancellationReason": {
    "type": "Property",
    "value": "example cancellationReason"
  },
  "category": {
    "type": "Property",
    "value": "example category"
  },
  "completionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative ServiceOrder (synthetic example generated from the TMF641 schema)."
  },
  "expectedCompletionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "externalId": {
    "type": "Property",
    "value": "example externalId"
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "notificationContact": {
    "type": "Property",
    "value": "example notificationContact"
  },
  "orderDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "priority": {
    "type": "Property",
    "value": "example priority"
  },
  "requestedCompletionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "requestedStartDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "startDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "orderSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:EntitySpecification:594a3f20-0000-4000-8000-f4c459a87659"
  },
  "state": {
    "type": "Property",
    "value": "acknowledged"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF641 API ServiceOrdering 4.2.0 Swagger schema (the specification has no example payload for ServiceOrder); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceOrder/context.jsonld"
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

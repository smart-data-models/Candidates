<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: WorkOrder
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **WorkOrder (TM Forum TMF697 Work Order 4.0.0, Swagger definition WorkOrder; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:WorkOrder:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'WorkOrder'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:WorkOrder:&lt;tmfId&gt;. ID created on repository side. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/id](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/id)
- `href[string]`: Hyperlink to access the order. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/href](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/href)
- `cancellationDate[date-time]`: Date when the order is cancelled. This is used when order is cancelled. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/cancellationDate](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/cancellationDate)
- `cancellationReason[string]`: Reason why the order is cancelled. This is used when order is cancelled. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/cancellationReason](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/cancellationReason)
- `category[string]`: Used to categorize the order from a business perspective that can be useful for the OM system (e.g. enterprise, residential, ...). Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/category](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/category)
- `completionDate[date-time]`: Date when the order was completed. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/completionDate](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/completionDate)
- `description[string]`: A free-text description of the order. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/description](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/description)
- `expectedCompletionDate[date-time]`: Expected completion date amended by the provider. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/expectedCompletionDate](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/expectedCompletionDate)
- `externalId[string]`: ID given by the consumer to facilitate searches. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/externalId](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/externalId)
- `notificationContact[string]`: Contact attached to the order to send back information regarding this order. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/notificationContact](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/notificationContact)
- `orderDate[date-time]`: Date when the order was created. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/orderDate](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/orderDate)
- `priority[string]`: A way that can be used by consumers to prioritize orders in OM system (from 0 to 4 : 0 is the highest priority, and 4 the lowest). Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/priority](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/priority)
- `requestedCompletionDate[date-time]`: Requested completion date from the requestors perspective. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/requestedCompletionDate](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/requestedCompletionDate)
- `requestedStartDate[date-time]`: Order fulfillment start date wished by the requestor. This is used when, for any reason, requestor cannot allow provider to begin to operationally begin the fulfillment before a date. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/requestedStartDate](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/requestedStartDate)
- `startDate[date-time]`: Date when the order started. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/startDate](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/startDate)
- `stateChangeDate[date-time]`: Last change date of the order state. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/stateChangeDate](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/stateChangeDate)
- `version[string]`: The version number allows for the tracking of multiple evolution steps during the lifecycle of the entity. It can be correlated to the revision number related to the lifecycle management change of the entity. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/version](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/version)
- `agreement[array]`: A reference to an agreement defined in the context of the work order. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/agreement](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/agreement)
- `appointment[uri]`: Refers an appointment, such as a Customer presentation or internal meeting or site visit. In TMF this is a AppointmentRef object; here the NGSI-LD id of the referenced Appointment entity (urn:ngsi-ld:Appointment:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/appointment](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/appointment)
- `billingAccount[uri]`: BillingAccount reference. A BillingAccount is a detailed description of a bill structure. In TMF this is a BillingAccountRef object; here the NGSI-LD id of the referenced BillingAccount entity (urn:ngsi-ld:BillingAccount:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/billingAccount](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/billingAccount)
- `channel[array]`: Related channel to another entity. May be online web, mobile app, social ,etc. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/channel](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/channel)
- `note[object]`: Extra information about a given entity. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/note](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/note)
  - `id[string]`: Identifier of the note within its containing entity
  - `author[string]`: Author of the note
  - `date[date-time]`: Date of the note
  - `text[string]`: Text of the note
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
- `order[array]`: ProductOrder (ProductOrder) .The product order which the recommendation is related with. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/order](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/order)
- `orderTotalPrice[array]`: An amount, usually of money, that represents the actual price paid by the Customer for this item or this order. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/orderTotalPrice](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/orderTotalPrice)
- `payment[array]`: If an immediate payment has been done at the product order submission, the payment information are captured and stored (as a reference) in the order. In TMF this is an array of PaymentRef objects; here the NGSI-LD ids of the referenced Payment entities (urn:ngsi-ld:Payment:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/payment](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/payment)
- `place[object]`: A place defines a place described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the place entity and not the RelatedPlaceRefOrValue class itself. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/place](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/place)
  - `id[string]`: Unique identifier of the place
  - `href[string]`: Unique reference of the place
  - `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `quote[array]`: It's a Quote that has been executed previously. In TMF this is an array of QuoteRef objects; here the NGSI-LD ids of the referenced Quote entities (urn:ngsi-ld:Quote:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/quote](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/quote)
- `relatedEntity[array]`: A reference to an entity, where the type of the entity is not known in advance. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/relatedEntity](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/relatedEntity)
- `relatedParty[array]`: Related Entity reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/relatedParty](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/relatedParty)
- `state[string]`: Possible values for the state of the order. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/state](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/state)
- `workOrderItem[array]`: An identified part of the order. A work order is decomposed into one or more order items. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/workOrderItem](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/workOrderItem)
- `workOrderRelationship[array]`: . Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/workOrderRelationship.](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/workOrderRelationship.)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/@baseType](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/@schemaLocation](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'WorkOrder' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/@type](https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `type`
- `workOrderItem`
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
WorkOrder:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:WorkOrder:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - WorkOrder
      description: NGSI-LD Entity type. It must be equal to 'WorkOrder'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:WorkOrder:<tmfId>. ID created on repository side
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/id
    href:
      type: string
      description: Hyperlink to access the order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/href
    cancellationDate:
      type: string
      format: date-time
      description: Date when the order is cancelled. This is used when order is cancelled.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/cancellationDate
    cancellationReason:
      type: string
      description: Reason why the order is cancelled. This is used when order is cancelled.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/cancellationReason
    category:
      type: string
      description: Used to categorize the order from a business perspective that can be useful for the OM system (e.g. enterprise, residential, ...)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/category
    completionDate:
      type: string
      format: date-time
      description: Date when the order was completed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/completionDate
    description:
      type: string
      description: A free-text description of the order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/description
    expectedCompletionDate:
      type: string
      format: date-time
      description: Expected completion date amended by the provider
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/expectedCompletionDate
    externalId:
      type: string
      description: ID given by the consumer to facilitate searches
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/externalId
    notificationContact:
      type: string
      description: Contact attached to the order to send back information regarding this order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/notificationContact
    orderDate:
      type: string
      format: date-time
      description: Date when the order was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/orderDate
    priority:
      type: string
      description: 'A way that can be used by consumers to prioritize orders in OM system (from 0 to 4 : 0 is the highest priority, and 4 the lowest)'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/priority
    requestedCompletionDate:
      type: string
      format: date-time
      description: Requested completion date from the requestors perspective
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/requestedCompletionDate
    requestedStartDate:
      type: string
      format: date-time
      description: Order fulfillment start date wished by the requestor. This is used when, for any reason, requestor cannot allow provider to begin to operationally begin the fulfillment before a date.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/requestedStartDate
    startDate:
      type: string
      format: date-time
      description: Date when the order started
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/startDate
    stateChangeDate:
      type: string
      format: date-time
      description: Last change date of the order state.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/stateChangeDate
    version:
      type: string
      description: The version number allows for the tracking of multiple evolution steps during the lifecycle of the entity. It can be correlated to the revision number related to the lifecycle management change of the entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/version
    agreement:
      type: array
      items:
        type: string
        format: uri
      description: A reference to an agreement defined in the context of the work order. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/agreement
    appointment:
      type: string
      format: uri
      description: Refers an appointment, such as a Customer presentation or internal meeting or site visit. In TMF this is a AppointmentRef object; here the NGSI-LD id of the referenced Appointment entity (urn:ngsi-ld:Appointment:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/appointment
    billingAccount:
      type: string
      format: uri
      description: BillingAccount reference. A BillingAccount is a detailed description of a bill structure. In TMF this is a BillingAccountRef object; here the NGSI-LD id of the referenced BillingAccount entity (urn:ngsi-ld:BillingAccount:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/billingAccount
    channel:
      type: array
      items:
        type: object
        description: Related channel to another entity. May be online web, mobile app, social ,etc.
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
            description: Name of the channel.
          role:
            type: string
            description: Role playing by the channel.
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
      description: Related channel to another entity. May be online web, mobile app, social ,etc.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/channel
    note:
      type: object
      description: Extra information about a given entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/note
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
    order:
      type: array
      items:
        type: object
        description: ProductOrder (ProductOrder) .The product order which the recommendation is related with.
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
      description: ProductOrder (ProductOrder) .The product order which the recommendation is related with.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/order
    orderTotalPrice:
      type: array
      items:
        type: object
        description: An amount, usually of money, that represents the actual price paid by the Customer for this item or this order
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          description:
            type: string
            description: A narrative that explains in detail the semantics of this order item price.
          name:
            type: string
            description: A short descriptive name such as Subscription price.
          priceType:
            type: string
            description: A category that describes the price, such as recurring, discount, allowance, penalty, and so forth
          recurringChargePeriod:
            type: string
            description: Could be month, week...
          unitOfMeasure:
            type: string
            description: Could be minutes, GB...
          billingAccount:
            type: object
            description: A reference to a billing account used for paid the order price charge
            required:
            - id
            properties:
              id:
                type: string
                description: Unique identifier of the billing account
              href:
                type: string
                description: Reference of the billing account
              name:
                type: string
                description: Name of the billing account
              ratingType:
                type: string
                description: Indicates whether the account follows a specific payment option such as prepaid or postpaid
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
          price:
            type: object
            description: a structure used to define price amount
            properties:
              id:
                type: string
                description: unique identifier
              href:
                type: string
                format: uri
                description: Hyperlink reference
              percentage:
                type: number
                format: float
                description: Percentage to apply for ProdOfferPriceAlteration
              taxRate:
                type: number
                format: float
                description: Tax rate
              dutyFreeAmount:
                type: object
                description: All taxes excluded amount (expressed in the given currency)
                properties:
                  unit:
                    type: string
                    description: Currency (ISO4217 norm uses 3 letters to define the currency)
                  value:
                    type: number
                    format: float
                    description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
              taxIncludedAmount:
                type: object
                description: All taxes included amount (expressed in the given currency)
                properties:
                  unit:
                    type: string
                    description: Currency (ISO4217 norm uses 3 letters to define the currency)
                  value:
                    type: number
                    format: float
                    description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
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
          priceAlteration:
            type: array
            items:
              type: object
              description: Is an amount, usually of money, that modifies the price charged for an order item.
              required:
              - price
              - priceType
              properties:
                id:
                  type: string
                  description: unique identifier
                href:
                  type: string
                  format: uri
                  description: Hyperlink reference
                applicationDuration:
                  type: integer
                  description: Duration during which the alteration applies on the order item price (for instance 2 months free of charge for the recurring charge)
                description:
                  type: string
                  description: A narrative that explains in detail the semantics of this order item price alteration
                name:
                  type: string
                  description: Name of the order item price alteration
                priceType:
                  type: string
                  description: A category that describes the price such as recurring, one time and usage.
                priority:
                  type: integer
                  description: Priority level for applying this alteration among all the defined alterations on the order item price
                recurringChargePeriod:
                  type: string
                  description: Could be month, week...
                unitOfMeasure:
                  type: string
                  description: Could be minutes, GB...
                price:
                  type: object
                  description: Provides all amounts (tax included, duty free, tax rate), used currency and percentage to apply for Price Alteration.
                  properties:
                    id:
                      type: string
                      description: unique identifier
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    percentage:
                      type: number
                      format: float
                      description: Percentage to apply for ProdOfferPriceAlteration
                    taxRate:
                      type: number
                      format: float
                      description: Tax rate
                    dutyFreeAmount:
                      $ref: '#/$defs/Money'
                      description: All taxes excluded amount (expressed in the given currency)
                    taxIncludedAmount:
                      $ref: '#/$defs/Money'
                      description: All taxes included amount (expressed in the given currency)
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
                productOfferingPrice:
                  type: object
                  description: ProductPriceOffering reference. An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased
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
            description: a strucuture used to describe a price alteration
          productOfferingPrice:
            type: object
            description: An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased. The price is valid for a defined period of time.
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
      description: An amount, usually of money, that represents the actual price paid by the Customer for this item or this order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/orderTotalPrice
    payment:
      type: array
      items:
        type: string
        format: uri
      description: If an immediate payment has been done at the product order submission, the payment information are captured and stored (as a reference) in the order. In TMF this is an array of PaymentRef objects; here the NGSI-LD ids of the referenced Payment entities (urn:ngsi-ld:Payment:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/payment
    place:
      type: object
      description: A place defines a place described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the place entity and not the RelatedPlaceRefOrValue class itself
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/place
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
    quote:
      type: array
      items:
        type: string
        format: uri
      description: It's a Quote that has been executed previously. In TMF this is an array of QuoteRef objects; here the NGSI-LD ids of the referenced Quote entities (urn:ngsi-ld:Quote:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/quote
    relatedEntity:
      type: array
      items:
        type: object
        description: A reference to an entity, where the type of the entity is not known in advance.
        required:
        - '@referredType'
        - id
        - role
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
            description: The role of an entity.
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
      description: A reference to an entity, where the type of the entity is not known in advance.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/relatedEntity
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
      description: Related Entity reference. A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/relatedParty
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
      description: Possible values for the state of the order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/state
    workOrderItem:
      type: array
      items:
        type: object
        description: An identified part of the order. A work order is decomposed into one or more order items.
        required:
        - id
        - action
        properties:
          id:
            type: string
            description: Identifier of the line item (generally it is a sequence number 01, 02, 03, ...)
          description:
            type: string
            description: Description of the Order Item
          action:
            type: string
            description: action to be performed on the product
            enum:
            - add
            - modify
            - delete
            - noChange
          appointment:
            type: object
            description: Refers an appointment, such as a Customer presentation or internal meeting or site visit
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
          billingAccount:
            type: object
            description: BillingAccount reference. A BillingAccount is a detailed description of a bill structure.
            required:
            - id
            properties:
              id:
                type: string
                description: Unique identifier of the billing account
              href:
                type: string
                description: Reference of the billing account
              name:
                type: string
                description: Name of the billing account
              ratingType:
                type: string
                description: Indicates whether the account follows a specific payment option such as prepaid or postpaid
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
          itemPrice:
            type: array
            items:
              type: object
              description: An amount, usually of money, that represents the actual price paid by the Customer for this item or this order
              required:
              - price
              - priceType
              properties:
                id:
                  type: string
                  description: unique identifier
                href:
                  type: string
                  format: uri
                  description: Hyperlink reference
                description:
                  type: string
                  description: A narrative that explains in detail the semantics of this order item price.
                name:
                  type: string
                  description: Name of the order item price
                priceType:
                  type: string
                  description: A category that describes the price, such as recurring, discount, allowance, penalty, and so forth
                recurringChargePeriod:
                  type: string
                  description: Could be month, week...
                unitOfMeasure:
                  type: string
                  description: Could be minutes, GB...
                billingAccount:
                  type: object
                  description: BillingAccount reference. A BillingAccount is a detailed description of a bill structure.
                  required:
                  - id
                  properties:
                    id:
                      type: string
                      description: Unique identifier of the billing account
                    href:
                      type: string
                      description: Reference of the billing account
                    name:
                      type: string
                      description: Name of the billing account
                    ratingType:
                      type: string
                      description: Indicates whether the account follows a specific payment option such as prepaid or postpaid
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
                price:
                  type: object
                  description: Provides all amounts (tax included, duty free, tax rate), used currency and percentage to apply for Price Alteration.
                  properties:
                    id:
                      type: string
                      description: unique identifier
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    percentage:
                      type: number
                      format: float
                      description: Percentage to apply for ProdOfferPriceAlteration
                    taxRate:
                      type: number
                      format: float
                      description: Tax rate
                    dutyFreeAmount:
                      $ref: '#/$defs/Money'
                      description: All taxes excluded amount (expressed in the given currency)
                    taxIncludedAmount:
                      $ref: '#/$defs/Money'
                      description: All taxes included amount (expressed in the given currency)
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
                priceAlteration:
                  type: array
                  items:
                    type: object
                    description: Is an amount, usually of money, that modifies the price charged for an order item.
                    required:
                    - price
                    - priceType
                    properties:
                      id:
                        type: string
                        description: unique identifier
                      href:
                        type: string
                        format: uri
                        description: Hyperlink reference
                      applicationDuration:
                        type: integer
                        description: Duration during which the alteration applies on the order item price (for instance 2 months free of charge for the recurring charge)
                      description:
                        type: string
                        description: A narrative that explains in detail the semantics of this order item price alteration
                      name:
                        type: string
                        description: Name of the order item price alteration
                      priceType:
                        type: string
                        description: A category that describes the price such as recurring, one time and usage.
                      priority:
                        type: integer
                        description: Priority level for applying this alteration among all the defined alterations on the order item price
                      recurringChargePeriod:
                        type: string
                        description: Could be month, week...
                      unitOfMeasure:
                        type: string
                        description: Could be minutes, GB...
                      price:
                        $ref: '#/$defs/Price'
                      productOfferingPrice:
                        $ref: '#/$defs/ProductOfferingPriceRef'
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
                productOfferingPrice:
                  type: object
                  description: ProductPriceOffering reference. An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased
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
          itemTotalPrice:
            type: array
            items:
              type: object
              description: An amount, usually of money, that represents the actual price paid by the Customer for this item or this order
              required:
              - price
              - priceType
              properties:
                id:
                  type: string
                  description: unique identifier
                href:
                  type: string
                  format: uri
                  description: Hyperlink reference
                description:
                  type: string
                  description: A narrative that explains in detail the semantics of this order item price.
                name:
                  type: string
                  description: Name of the order item price
                priceType:
                  type: string
                  description: A category that describes the price, such as recurring, discount, allowance, penalty, and so forth
                recurringChargePeriod:
                  type: string
                  description: Could be month, week...
                unitOfMeasure:
                  type: string
                  description: Could be minutes, GB...
                billingAccount:
                  type: object
                  description: BillingAccount reference. A BillingAccount is a detailed description of a bill structure.
                  required:
                  - id
                  properties:
                    id:
                      type: string
                      description: Unique identifier of the billing account
                    href:
                      type: string
                      description: Reference of the billing account
                    name:
                      type: string
                      description: Name of the billing account
                    ratingType:
                      type: string
                      description: Indicates whether the account follows a specific payment option such as prepaid or postpaid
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
                price:
                  type: object
                  description: Provides all amounts (tax included, duty free, tax rate), used currency and percentage to apply for Price Alteration.
                  properties:
                    id:
                      type: string
                      description: unique identifier
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    percentage:
                      type: number
                      format: float
                      description: Percentage to apply for ProdOfferPriceAlteration
                    taxRate:
                      type: number
                      format: float
                      description: Tax rate
                    dutyFreeAmount:
                      $ref: '#/$defs/Money'
                      description: All taxes excluded amount (expressed in the given currency)
                    taxIncludedAmount:
                      $ref: '#/$defs/Money'
                      description: All taxes included amount (expressed in the given currency)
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
                priceAlteration:
                  type: array
                  items:
                    type: object
                    description: Is an amount, usually of money, that modifies the price charged for an order item.
                    required:
                    - price
                    - priceType
                    properties:
                      id:
                        type: string
                        description: unique identifier
                      href:
                        type: string
                        format: uri
                        description: Hyperlink reference
                      applicationDuration:
                        type: integer
                        description: Duration during which the alteration applies on the order item price (for instance 2 months free of charge for the recurring charge)
                      description:
                        type: string
                        description: A narrative that explains in detail the semantics of this order item price alteration
                      name:
                        type: string
                        description: Name of the order item price alteration
                      priceType:
                        type: string
                        description: A category that describes the price such as recurring, one time and usage.
                      priority:
                        type: integer
                        description: Priority level for applying this alteration among all the defined alterations on the order item price
                      recurringChargePeriod:
                        type: string
                        description: Could be month, week...
                      unitOfMeasure:
                        type: string
                        description: Could be minutes, GB...
                      price:
                        $ref: '#/$defs/Price'
                      productOfferingPrice:
                        $ref: '#/$defs/ProductOfferingPriceRef'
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
                productOfferingPrice:
                  type: object
                  description: ProductPriceOffering reference. An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased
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
          note:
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
          orderItem:
            type: array
            items:
              type: object
              description: ProductOrder (ProductOrder) .The product order which the recommendation is related with.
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
          payment:
            type: array
            items:
              type: object
              description: If an immediate payment has been done at the product order submission, the payment information are captured and stored (as a reference) in the order.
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
                  description: A name for the payment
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
          relatedEntity:
            type: array
            items:
              type: object
              description: A reference to an entity, where the type of the entity is not known in advance.
              required:
              - '@referredType'
              - id
              - role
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
                  description: The role of an entity.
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
          state:
            type: string
            description: Possible values for the state of the order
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
          work:
            type: object
            description: A Unit of Work defined by value or existing defined by reference. The polymorphic attributes @type, @schemaLocation &amp; @referredType are related to the work entity and not the related WorkRefOrValue class itself
            properties:
              id:
                type: string
                description: unique identifier
              href:
                type: string
                format: uri
                description: Hyperlink reference
              completionDate:
                type: string
                format: date-time
                description: Date when the order was completed
              description:
                type: string
                description: Is the description of the work unit. It could be the same as the description of the work specification.
              expectedCompletionDate:
                type: string
                format: date-time
                description: Date when the requester expects the work to be completed
              name:
                type: string
                description: Name of the related entity.
              orderDate:
                type: string
                format: date-time
                description: Date at which the work order which triggered this unit of work's creation/change/termination was created.
              percentageComplete:
                type: number
                format: float
              workPriority:
                type: string
              workType:
                type: string
              actualDuration:
                type: object
                description: An amount in a given unit
                properties:
                  amount:
                    default: 1
                    type: number
                    format: float
                    description: Numeric value in a given unit
                  units:
                    type: string
                    description: Unit
              agreement:
                type: array
                items:
                  type: object
                  description: Agreement reference. An agreement represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications.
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
                      description: Name of the agreement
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
              appointment:
                type: object
                description: Refers an appointment, such as a Customer presentation or internal meeting or site visit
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
              currentDuration:
                type: object
                description: An amount in a given unit
                properties:
                  amount:
                    default: 1
                    type: number
                    format: float
                    description: Numeric value in a given unit
                  units:
                    type: string
                    description: Unit
              deliveryTimeSlot:
                type: object
                description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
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
              note:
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
              plannedDuration:
                type: object
                description: An amount in a given unit
                properties:
                  amount:
                    default: 1
                    type: number
                    format: float
                    description: Numeric value in a given unit
                  units:
                    type: string
                    description: Unit
              quantity:
                type: object
                description: An amount in a given unit
                properties:
                  amount:
                    default: 1
                    type: number
                    format: float
                    description: Numeric value in a given unit
                  units:
                    type: string
                    description: Unit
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
              scheduledDuration:
                type: object
                description: An amount in a given unit
                properties:
                  amount:
                    default: 1
                    type: number
                    format: float
                    description: Numeric value in a given unit
                  units:
                    type: string
                    description: Unit
              state:
                type: string
                description: ''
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
              work:
                type: array
                items:
                  $ref: '#/$defs/WorkRefOrValue'
              workCharacteristic:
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
              workOrderItem:
                type: array
                items:
                  type: object
                  description: RelatedWorkOrderItem (WorkOrder item). The work order item which triggered this unit of work's creation/change/termination.
                  required:
                  - orderItemId
                  - workOrderId
                  properties:
                    orderItemAction:
                      type: string
                      description: Action of the order item for this unit of work
                    orderItemId:
                      type: string
                      description: Identifier of the work order item where the unit of work was managed
                    role:
                      type: string
                      description: Role of the work order item for this unitof work
                    workOrderHref:
                      type: string
                      description: Reference of the related entity.
                    workOrderId:
                      type: string
                      description: Unique identifier of a related entity.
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
              workPrice:
                type: array
                items:
                  type: object
                  description: An amount, usually of money, that represents the actual price paid by the Customer for this item or this order.
                  properties:
                    description:
                      type: string
                      description: A narrative that explains in detail the semantics of this shipment price.
                    name:
                      type: string
                      description: A short descriptive name such as Subscription price.
                    recurringChargePeriod:
                      type: string
                      description: Could be month, week...
                    unitOfMeasure:
                      type: string
                      description: Could be minutes, GB...
                    billingAccount:
                      $ref: '#/$defs/BillingAccountRef'
                    price:
                      $ref: '#/$defs/Price'
                    priceAlteration:
                      type: array
                      items: {}
                    priceType:
                      $ref: '#/$defs/PriceType'
                    productOfferingPrice:
                      $ref: '#/$defs/ProductOfferingPriceRef'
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
              workRelationship:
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
                    work:
                      $ref: '#/$defs/WorkRefOrValue'
                    workRelationshipCharacteristic:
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
              workSpecification:
                type: object
                description: Work specification reference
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
              workforceEmployeeAssignment:
                type: array
                items:
                  type: object
                  description: Represents an assignment of a particular WorforceEmployeeRole for a particular unit of work in a specific timeframe. For example, assignment of a person in a network engineer role to a trouble shooting unit of work for at least 2 hours. The assignment is associated with a TimeSlot.
                  required:
                  - description
                  - id
                  - skillType
                  - workforceEmployee
                  properties:
                    id:
                      type: string
                    description:
                      type: string
                    skillType:
                      type: string
                      description: 'Ex: primarySkill, secondarySkill'
                    state:
                      $ref: '#/$defs/WorkforceEmployeeAssignmentStateType'
                      description: 'Ex: primarySkill, secondarySkill'
                    timeSlot:
                      type: array
                      items: {}
                    workforceEmployee:
                      $ref: '#/$defs/PartyRefOrValue'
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
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
          workOrderItem:
            type: array
            items:
              $ref: '#/$defs/WorkOrderItem'
          workOrderItemRelationship:
            type: array
            items:
              type: object
              properties:
                id:
                  type: string
                href:
                  type: string
                  format: uri
                  description: Hyperlink reference
                relationshipType:
                  type: string
                  description: The type of order item relationship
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
      minItems: 1
      description: An identified part of the order. A work order is decomposed into one or more order items.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/workOrderItem
    workOrderRelationship:
      type: array
      items:
        type: object
        properties:
          id:
            type: string
          href:
            type: string
          relationshipType:
            type: string
            description: The type of order relationship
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
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/workOrderRelationship.
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''WorkOrder'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF697_Work_Order/blob/cb36aedeb26537d3eb5876bf6ba98abb6fddf0c5/TMF697-WorkOrder-v4.0.0.swagger.json#/definitions/WorkOrder/properties/@type
  type: object
  description: WorkOrder (TM Forum TMF697 Work Order 4.0.0, Swagger definition WorkOrder; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - workOrderItem
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/WorkOrder/schema.json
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

#### WorkOrder NGSI-v2 key-values Example

Here is an example of a WorkOrder in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WorkOrder:2e922a02-0000-4000-8000-bf3eeef6e9b7",
  "type": "WorkOrder",
  "tmfId": "2e922a02-0000-4000-8000-bf3eeef6e9b7",
  "tmfType": "WorkOrder",
  "cancellationDate": "2026-01-15T10:00:00Z",
  "cancellationReason": "example cancellationReason",
  "category": "example category",
  "completionDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative WorkOrder (synthetic example generated from the TMF697 schema).",
  "expectedCompletionDate": "2026-01-15T10:00:00Z",
  "externalId": "example externalId",
  "notificationContact": "example notificationContact",
  "orderDate": "2026-01-15T10:00:00Z",
  "priority": "example priority",
  "requestedCompletionDate": "2026-01-15T10:00:00Z",
  "requestedStartDate": "2026-01-15T10:00:00Z",
  "startDate": "2026-01-15T10:00:00Z",
  "stateChangeDate": "2026-01-15T10:00:00Z",
  "version": "example version",
  "agreement": [
    "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c"
  ],
  "appointment": "urn:ngsi-ld:Appointment:7b0eae0c-0000-4000-8000-cc6c8fd0e13d",
  "billingAccount": "urn:ngsi-ld:BillingAccount:5430",
  "payment": [
    "urn:ngsi-ld:Payment:c453a4b8-0000-4000-8000-e8d98e82f35b"
  ],
  "quote": [
    "urn:ngsi-ld:Quote:c48e929b-0000-4000-8000-2b1eabba2ba0"
  ],
  "state": "acknowledged",
  "workOrderItem": [
    {
      "id": "1",
      "action": "add",
      "@type": "WorkOrderItem"
    }
  ],
  "source": "Synthetic example generated from the TMF697 Work Order 4.0.0 Swagger schema (the specification has no example payload for WorkOrder); values are placeholders, not real data."
}
```

</details>

#### WorkOrder NGSI-v2 normalized Example

Here is an example of a WorkOrder in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WorkOrder:2e922a02-0000-4000-8000-bf3eeef6e9b7",
  "type": "WorkOrder",
  "tmfId": {
    "type": "Text",
    "value": "2e922a02-0000-4000-8000-bf3eeef6e9b7"
  },
  "tmfType": {
    "type": "Text",
    "value": "WorkOrder"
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
    "value": "Illustrative WorkOrder (synthetic example generated from the TMF697 schema)."
  },
  "expectedCompletionDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "externalId": {
    "type": "Text",
    "value": "example externalId"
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
  "stateChangeDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "version": {
    "type": "Text",
    "value": "example version"
  },
  "agreement": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c"
    ]
  },
  "appointment": {
    "type": "URL",
    "value": "urn:ngsi-ld:Appointment:7b0eae0c-0000-4000-8000-cc6c8fd0e13d"
  },
  "billingAccount": {
    "type": "URL",
    "value": "urn:ngsi-ld:BillingAccount:5430"
  },
  "payment": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Payment:c453a4b8-0000-4000-8000-e8d98e82f35b"
    ]
  },
  "quote": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Quote:c48e929b-0000-4000-8000-2b1eabba2ba0"
    ]
  },
  "state": {
    "type": "Text",
    "value": "acknowledged"
  },
  "workOrderItem": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1",
        "action": "add",
        "@type": "WorkOrderItem"
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF697 Work Order 4.0.0 Swagger schema (the specification has no example payload for WorkOrder); values are placeholders, not real data."
  }
}
```

</details>

#### WorkOrder NGSI-LD key-values Example

Here is an example of a WorkOrder in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WorkOrder:2e922a02-0000-4000-8000-bf3eeef6e9b7",
  "type": "WorkOrder",
  "tmfId": "2e922a02-0000-4000-8000-bf3eeef6e9b7",
  "tmfType": "WorkOrder",
  "cancellationDate": "2026-01-15T10:00:00Z",
  "cancellationReason": "example cancellationReason",
  "category": "example category",
  "completionDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative WorkOrder (synthetic example generated from the TMF697 schema).",
  "expectedCompletionDate": "2026-01-15T10:00:00Z",
  "externalId": "example externalId",
  "notificationContact": "example notificationContact",
  "orderDate": "2026-01-15T10:00:00Z",
  "priority": "example priority",
  "requestedCompletionDate": "2026-01-15T10:00:00Z",
  "requestedStartDate": "2026-01-15T10:00:00Z",
  "startDate": "2026-01-15T10:00:00Z",
  "stateChangeDate": "2026-01-15T10:00:00Z",
  "version": "example version",
  "agreement": [
    "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c"
  ],
  "appointment": "urn:ngsi-ld:Appointment:7b0eae0c-0000-4000-8000-cc6c8fd0e13d",
  "billingAccount": "urn:ngsi-ld:BillingAccount:5430",
  "payment": [
    "urn:ngsi-ld:Payment:c453a4b8-0000-4000-8000-e8d98e82f35b"
  ],
  "quote": [
    "urn:ngsi-ld:Quote:c48e929b-0000-4000-8000-2b1eabba2ba0"
  ],
  "state": "acknowledged",
  "workOrderItem": [
    {
      "id": "1",
      "action": "add",
      "@type": "WorkOrderItem"
    }
  ],
  "source": "Synthetic example generated from the TMF697 Work Order 4.0.0 Swagger schema (the specification has no example payload for WorkOrder); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/WorkOrder/context.jsonld"
  ]
}
```

</details>

#### WorkOrder NGSI-LD normalized Example

Here is an example of a WorkOrder in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WorkOrder:2e922a02-0000-4000-8000-bf3eeef6e9b7",
  "type": "WorkOrder",
  "tmfId": {
    "type": "Property",
    "value": "2e922a02-0000-4000-8000-bf3eeef6e9b7"
  },
  "tmfType": {
    "type": "Property",
    "value": "WorkOrder"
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
    "value": "Illustrative WorkOrder (synthetic example generated from the TMF697 schema)."
  },
  "expectedCompletionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "externalId": {
    "type": "Property",
    "value": "example externalId"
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
  "stateChangeDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "version": {
    "type": "Property",
    "value": "example version"
  },
  "agreement": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c"
    ]
  },
  "appointment": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Appointment:7b0eae0c-0000-4000-8000-cc6c8fd0e13d"
  },
  "billingAccount": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:BillingAccount:5430"
  },
  "payment": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Payment:c453a4b8-0000-4000-8000-e8d98e82f35b"
    ]
  },
  "quote": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Quote:c48e929b-0000-4000-8000-2b1eabba2ba0"
    ]
  },
  "state": {
    "type": "Property",
    "value": "acknowledged"
  },
  "workOrderItem": {
    "type": "Property",
    "value": [
      {
        "id": "1",
        "action": "add",
        "@type": "WorkOrderItem"
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF697 Work Order 4.0.0 Swagger schema (the specification has no example payload for WorkOrder); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/WorkOrder/context.jsonld"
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

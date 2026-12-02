<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ProductOrder
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A Product Order is a type of order which can be used to place an order between a customer and a service provider or between a service provider and a partner and vice versa, (TM Forum TMF622 ProductOrdering 5.0.0, OpenAPI component ProductOrder; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.2
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ProductOrder:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ProductOrder'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ProductOrder' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductOrder:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `agreement[array]`: A reference to an agreement defined in the context of the product order. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/agreement](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/agreement)
- `billingAccount[uri]`: BillingAccount reference. A BillingAccount is a detailed description of a bill structure. In TMF this is a BillingAccountRef object; here the NGSI-LD id of the referenced BillingAccount entity (urn:ngsi-ld:BillingAccount:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/billingAccount](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/billingAccount)
- `state[string]`: Possible values for the state of the order. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/state](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/state)
- `requestedInitialState[string]`: Possible values for the requested initial state of the order from client- by default acknowledged is considered. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/requestedInitialState](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/requestedInitialState)
- `cancellationDate[date-time]`: Date when the order is cancelled. This is used when order is cancelled. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/cancellationDate](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/cancellationDate)
- `cancellationReason[string]`: Reason why the order is cancelled. This is used when order is cancelled. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/cancellationReason](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/cancellationReason)
- `category[string]`: Used to categorize the order from a business perspective that can be useful for the OM system (e.g. enterprise, residential, ...). Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/category](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/category)
- `channel[array]`: Related channel to another entity. May be online web, mobile app, social ,etc. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/channel](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/channel)
- `description[string]`: Description of the product order. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/description](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/description)
- `expectedCompletionDate[date-time]`: Expected delivery date amended by the provider. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/expectedCompletionDate](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/expectedCompletionDate)
- `externalId[array]`: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/externalId](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/externalId)
- `note[array]`: Extra information about a given entity. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/note](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/note)
- `notificationContact[string]`: Contact attached to the order to send back information regarding this order. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/notificationContact](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/notificationContact)
- `orderTotalPrice[array]`: An amount, usually of money, that represents the actual price paid by the Customer for this item or this order. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/orderTotalPrice](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/orderTotalPrice)
- `payment[array]`: If an immediate payment has been done at the product order submission, the payment information are captured and stored (as a reference) in the order. In TMF this is an array of PaymentRef objects; here the NGSI-LD ids of the referenced Payment entities (urn:ngsi-ld:Payment:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/payment](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/payment)
- `orderRelationship[array]`: Used to describe relationship between order. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/orderRelationship](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/orderRelationship)
- `priority[string]`: A way that can be used by consumers to prioritize orders in OM system (from 0 to 4 : 0 is the highest priority, and 4 the lowest). Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/priority](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/priority)
- `productOfferingQualification[array]`: A productOfferingQualification that has been executed previously. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOfferingQualification](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOfferingQualification)
- `quote[array]`: Quote reference. It's a Quote that has been executed previously. In TMF this is an array of QuoteRef objects; here the NGSI-LD ids of the referenced Quote entities (urn:ngsi-ld:Quote:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/quote](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/quote)
- `productOrderErrorMessage[array]`: A ProductOrderErrorMessage represents an error that causes a status change in a product order. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOrderErrorMessage](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOrderErrorMessage)
- `productOrderJeopardyAlert[array]`: A ProductOrderJeopardyAlert represents a predicted exception during a product order processing that would brings risk to complete successfully the order. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOrderJeopardyAlert](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOrderJeopardyAlert)
- `productOrderMilestone[array]`: A ProductOrderMilestone represents an action or event marking a significant change or stage in processing of a product order. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOrderMilestone](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOrderMilestone)
- `productOrderItem[array]`: An identified part of the order. A product order is decomposed into one or more order items. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOrderItem](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOrderItem)
- `relatedParty[array]`: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/relatedParty](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/relatedParty)
- `requestedCompletionDate[date-time]`: Requested delivery date from the requestor perspective. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/requestedCompletionDate](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/requestedCompletionDate)
- `requestedStartDate[date-time]`: Order fulfillment start date wished by the requestor. This is used when, for any reason, requestor cannot allow seller to begin to operationally begin the fulfillment before a date. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/requestedStartDate](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/requestedStartDate)
- `creationDate[date-time]`: Date and time when the ProductOrder was created. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/creationDate](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/creationDate)
- `completionDate[date-time]`: Date when the ProductOrder was completed. Model: [https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/completionDate](https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/completionDate)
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
ProductOrder:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ProductOrder:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ProductOrder
      description: NGSI-LD Entity type. It must be equal to 'ProductOrder'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ProductOrder'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductOrder:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    agreement:
      type: array
      items:
        type: string
        format: uri
      description: A reference to an agreement defined in the context of the product order. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/agreement
    billingAccount:
      type: string
      format: uri
      description: BillingAccount reference. A BillingAccount is a detailed description of a bill structure. In TMF this is a BillingAccountRef object; here the NGSI-LD id of the referenced BillingAccount entity (urn:ngsi-ld:BillingAccount:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/billingAccount
    state:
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
      - draft
      - inProgress.accepted
      type: string
      description: Possible values for the state of the order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/state
    requestedInitialState:
      default: acknowledged
      enum:
      - acknowledged
      - draft
      type: string
      description: Possible values for the requested initial state of the order from client- by default acknowledged is considered
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/requestedInitialState
    cancellationDate:
      type: string
      format: date-time
      description: Date when the order is cancelled. This is used when order is cancelled.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/cancellationDate
    cancellationReason:
      type: string
      description: Reason why the order is cancelled. This is used when order is cancelled.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/cancellationReason
    category:
      type: string
      description: Used to categorize the order from a business perspective that can be useful for the OM system (e.g. enterprise, residential, ...)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/category
    channel:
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
          channel:
            type: object
            description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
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
      description: Related channel to another entity. May be online web, mobile app, social ,etc.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/channel
    description:
      type: string
      description: Description of the product order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/description
    expectedCompletionDate:
      type: string
      format: date-time
      description: Expected delivery date amended by the provider
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/expectedCompletionDate
    externalId:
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
      description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/externalId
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
      description: Extra information about a given entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/note
    notificationContact:
      type: string
      description: Contact attached to the order to send back information regarding this order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/notificationContact
    orderTotalPrice:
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
        - description:
            type: string
            description: A narrative that explains in detail the semantics of this order item price.
          name:
            type: string
            description: A short descriptive name such as Subscription price.
          productOfferingPrice:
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
            - type: object
              description: ProductPriceOffering reference. An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased
              properties:
                version:
                  type: string
                  description: Version of the product offering price
          recurringChargePeriod:
            type: string
            description: Could be month, week...
          unitOfMeasure:
            type: string
            description: Could be minutes, GB...
          billingAccount:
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
            - type: object
              description: BillingAccount reference. A BillingAccount is a detailed description of a bill structure.
              properties:
                ratingType:
                  type: string
                  description: Indicates whether the account follows a specific payment option such as prepaid or postpaid
          priceAlteration:
            type: array
            description: a strucuture used to describe a price alteration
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
              - applicationDuration:
                  type: integer
                  description: Duration during which the alteration applies on the order item price (for instance 2 months free of charge for the recurring charge)
                description:
                  type: string
                  description: A narrative that explains in detail the semantics of this order item price alteration
                name:
                  type: string
                  description: Name of the order item price alteration
                productOfferingPrice:
                  allOf:
                  - {}
                  - {}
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
                  allOf:
                  - {}
                  - {}
          price:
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
              description: Provides all amounts (tax included, duty free, tax rate), used currency and percentage to apply for Price and Price Alteration.
              properties:
                dutyFreeAmount:
                  type: object
                  description: A base / value business entity used to represent money
                  properties:
                    unit: {}
                    value: {}
                percentage:
                  type: number
                  format: float
                  description: Percentage to apply for ProdOfferPriceAlteration
                taxIncludedAmount:
                  type: object
                  description: A base / value business entity used to represent money
                  properties:
                    unit: {}
                    value: {}
                taxRate:
                  type: number
                  format: float
                  description: Tax rate
          priceType:
            type: string
            description: indicate if the price is for recurrent or no-recurrent charge
      description: An amount, usually of money, that represents the actual price paid by the Customer for this item or this order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/orderTotalPrice
    payment:
      type: array
      items:
        type: string
        format: uri
      description: If an immediate payment has been done at the product order submission, the payment information are captured and stored (as a reference) in the order. In TMF this is an array of PaymentRef objects; here the NGSI-LD ids of the referenced Payment entities (urn:ngsi-ld:Payment:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/payment
    orderRelationship:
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
        - '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
          id:
            type: string
            description: Id of the related order
          relationshipType:
            type: string
            description: Relationship type as correlates, triggers, etc...
      description: Used to describe relationship between order.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/orderRelationship
    priority:
      type: string
      description: 'A way that can be used by consumers to prioritize orders in OM system (from 0 to 4 : 0 is the highest priority, and 4 the lowest)'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/priority
    productOfferingQualification:
      type: array
      items:
        type: object
        description: A productOfferingQualification that has been executed previously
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
      description: A productOfferingQualification that has been executed previously
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOfferingQualification
    quote:
      type: array
      items:
        type: string
        format: uri
      description: Quote reference. It's a Quote that has been executed previously. In TMF this is an array of QuoteRef objects; here the NGSI-LD ids of the referenced Quote entities (urn:ngsi-ld:Quote:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/quote
    productOrderErrorMessage:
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
        - '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
        - timestamp:
            type: string
            format: date-time
            description: Date when the error happened
          productOrderItem:
            type: array
            description: A list of order item references corresponded to this error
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
              - ProductOrderHref:
                  type: string
                  description: Reference of the related ProductOrder.
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
                productOrderId:
                  type: string
                  description: Unique identifier of a refered product order.
                productOrderItemId:
                  type: string
                  description: Identifier of a product order item.
      description: A ProductOrderErrorMessage represents an error that causes a status change in a product order.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOrderErrorMessage
    productOrderJeopardyAlert:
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
          - id:
              type: string
              description: identifier of the JeopardyAlert
            alertDate:
              type: string
              format: date-time
              description: A date time( DateTime). The date that the alert issued
            name:
              type: string
              description: A string used to give a name to the jeopardy alert
            jeopardyType:
              type: string
              description: A string represents the type of jeopardy/risk like Normal, Hazard, Critical, ...
            exception:
              type: string
              description: The exception associated with this jeopardy alert
            message:
              type: string
              description: A string represents the message of the alert
        - productOrderItem:
            type: array
            description: A list of order item references corresponded to this alert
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
              - ProductOrderHref:
                  type: string
                  description: Reference of the related ProductOrder.
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
                productOrderId:
                  type: string
                  description: Unique identifier of a refered product order.
                productOrderItemId:
                  type: string
                  description: Identifier of a product order item.
      description: A ProductOrderJeopardyAlert represents a predicted exception during a product order processing that would brings risk to complete successfully the order.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOrderJeopardyAlert
    productOrderMilestone:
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
          - description:
              type: string
              description: free-text description of the Milestone
            id:
              type: string
              description: identifier of the Milestone
            status:
              description: The milestone status
              type: string
              enum:
              - Yet-To-Reach
              - Completed
              - Violated
            milestoneDate:
              type: string
              format: date-time
              description: A date time( DateTime). The date that the milestone happens
            name:
              type: string
              description: A string used to give a name to the milestone
            message:
              type: string
              description: A string represents the message of the milestone
        - productOrderItem:
            type: array
            description: A list of order item references corresponded to this alert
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
              - ProductOrderHref:
                  type: string
                  description: Reference of the related ProductOrder.
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
                productOrderId:
                  type: string
                  description: Unique identifier of a refered product order.
                productOrderItemId:
                  type: string
                  description: Identifier of a product order item.
      description: A ProductOrderMilestone represents an action or event marking a significant change or stage in processing of a product order.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOrderMilestone
    productOrderItem:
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
        - quantity:
            type: integer
            description: Quantity ordered
          action:
            enum:
            - add
            - modify
            - delete
            - noChange
            type: string
            description: action to be performed on the entity managed by the item
          appointment:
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
            - type: object
              description: Refers an appointment, such as a Customer presentation or internal meeting or site visit
              properties:
                description:
                  type: string
                  description: An explanatory text regarding the appointment made with a party
          billingAccount:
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
            - type: object
              description: BillingAccount reference. A BillingAccount is a detailed description of a bill structure.
              properties:
                ratingType:
                  type: string
                  description: Indicates whether the account follows a specific payment option such as prepaid or postpaid
          itemPrice:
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
              - description:
                  type: string
                  description: A narrative that explains in detail the semantics of this order item price.
                name:
                  type: string
                  description: A short descriptive name such as Subscription price.
                productOfferingPrice:
                  allOf:
                  - {}
                  - {}
                recurringChargePeriod:
                  type: string
                  description: Could be month, week...
                unitOfMeasure:
                  type: string
                  description: Could be minutes, GB...
                billingAccount:
                  allOf:
                  - {}
                  - {}
                  - {}
                priceAlteration:
                  type: array
                  description: a strucuture used to describe a price alteration
                  items: {}
                price:
                  allOf:
                  - {}
                  - {}
                priceType:
                  type: string
                  description: indicate if the price is for recurrent or no-recurrent charge
          itemTerm:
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
              - description:
                  type: string
                  description: Description of the productOrderTerm
                duration:
                  type: object
                  description: A time interval in a given unit of time
                  properties: {}
                name:
                  type: string
                  description: Name of the productOrderTerm
          itemTotalPrice:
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
              - description:
                  type: string
                  description: A narrative that explains in detail the semantics of this order item price.
                name:
                  type: string
                  description: A short descriptive name such as Subscription price.
                productOfferingPrice:
                  allOf:
                  - {}
                  - {}
                recurringChargePeriod:
                  type: string
                  description: Could be month, week...
                unitOfMeasure:
                  type: string
                  description: Could be minutes, GB...
                billingAccount:
                  allOf:
                  - {}
                  - {}
                  - {}
                priceAlteration:
                  type: array
                  description: a strucuture used to describe a price alteration
                  items: {}
                price:
                  allOf:
                  - {}
                  - {}
                priceType:
                  type: string
                  description: indicate if the price is for recurrent or no-recurrent charge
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
          payment:
            type: array
            items:
              type: object
              description: If an immediate payment has been done at the product order submission, the payment information are captured and stored (as a reference) in the order.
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
              - allOf:
                - {}
                - {}
                - {}
          product:
            type: object
            description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Product entity and not the ProductRefOrValue class itself
            anyOf:
            - allOf:
              - $ref: '#/$defs/Entity'
              - agreementItem:
                  type: array
                  items: {}
                billingAccount:
                  $ref: '#/$defs/BillingAccountRef'
                creationDate:
                  type: string
                  format: date-time
                  description: Date and time when the product was created
                description:
                  type: string
                  description: Is the description of the product. It could be copied from the description of the Product Offering.
                isBundle:
                  type: boolean
                  description: If true, the product is a ProductBundle which is an instantiation of a BundledProductOffering. If false, the product is a ProductComponent which is an instantiation of a SimpleProductOffering.
                isCustomerVisible:
                  type: boolean
                  description: If true, the product is visible by the customer.
                name:
                  type: string
                  description: Name of the product. It could be the same as the name of the product offering
                orderDate:
                  type: string
                  format: date-time
                  description: Is the date when the product was ordered
                productCharacteristic:
                  type: array
                  items: {}
                productOffering:
                  $ref: '#/$defs/ProductOfferingRef'
                productOrderItem:
                  type: array
                  items: {}
                product:
                  type: array
                  items: {}
                productPrice:
                  type: array
                  items: {}
                productRelationship:
                  type: array
                  items: {}
                productSerialNumber:
                  type: string
                  description: Is the serial number for the product. This is typically applicable to tangible products e.g. Broadband Router.
                productSpecification:
                  $ref: '#/$defs/ProductSpecificationRef'
                productTerm:
                  type: array
                  items: {}
                realizingResource:
                  type: array
                  items: {}
                realizingService:
                  type: array
                  items: {}
                relatedParty:
                  type: array
                  items: {}
                place:
                  type: array
                  items: {}
                startDate:
                  type: string
                  format: date-time
                  description: Is the date from which the product starts
                status:
                  $ref: '#/$defs/ProductStatusType'
                terminationDate:
                  type: string
                  format: date-time
                  description: Is the date when the product was terminated
                intent:
                  $ref: '#/$defs/IntentRefOrValue'
            - type: object
              description: A Product reference
              allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/EntityRef'
          productOffering:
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
            - type: object
              description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information.
              properties:
                version:
                  type: string
                  description: Version of the product offering
          productOfferingQualificationItem:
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
              description: It's a productOfferingQualification item that has been executed previously.
              properties:
                productOfferingQualificationName:
                  type: string
                  description: Name of the related entity.
                productOfferingQualificationHref:
                  type: string
                  description: Reference of the related entity.
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
                productOfferingQualificationId:
                  type: string
                  description: Unique identifier of a related entity.
                itemId:
                  type: string
                  description: Id of an item of a product offering qualification
          quoteItem:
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
              description: A reference to Quote item that has been executed previously.
              properties:
                quoteHref:
                  type: string
                  description: Reference of the related quote.
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
                quoteId:
                  type: string
                  description: Unique identifier of a refered quote.
                quoteItemId:
                  type: string
                  description: Identifier of a quote item.
          productOrderItem:
            type: array
            items:
              $ref: '#/$defs/ProductOrderItem'
          productOrderItemRelationship:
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
                  description: Id of the related Order item (must be in the same Order)
                relationshipType:
                  type: string
                  description: Relationship type as relies on, bundles, etc...
          state:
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
            type: string
            description: Possible values for the state of the product order item
          qualification:
            type: array
            items:
              type: object
              description: A productOfferingQualification that has been executed previously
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
              - allOf:
                - {}
                - {}
                - {}
          id:
            type: string
            description: Identifier of the ProductOrder item (generally it is a sequence number 01, 02, 03, ...)
      minItems: 1
      description: An identified part of the order. A product order is decomposed into one or more order items.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/productOrderItem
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
      description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/relatedParty
    requestedCompletionDate:
      type: string
      format: date-time
      description: Requested delivery date from the requestor perspective
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/requestedCompletionDate
    requestedStartDate:
      type: string
      format: date-time
      description: Order fulfillment start date wished by the requestor. This is used when, for any reason, requestor cannot allow seller to begin to operationally begin the fulfillment before a date.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/requestedStartDate
    creationDate:
      type: string
      format: date-time
      description: Date and time when the ProductOrder was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/creationDate
    completionDate:
      type: string
      format: date-time
      description: Date when the ProductOrder was completed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF622_ProductOrder/blob/v5.0.0/TMF622-ProductOrdering-v5.0.0.oas.yaml#/components/schemas/ProductOrder/properties/completionDate
  type: object
  description: A Product Order is a type of order which can be used to place an order between a customer and a service provider or between a service provider and a partner and vice versa, (TM Forum TMF622 ProductOrdering 5.0.0, OpenAPI component ProductOrder; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.2
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductOrder/schema.json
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

#### ProductOrder NGSI-v2 key-values Example

Here is an example of a ProductOrder in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOrder:30001",
  "type": "ProductOrder",
  "tmfId": "30001",
  "category": "B2C product order",
  "completionDate": "2019-05-02T08:13:59.506Z",
  "description": "Product Order illustration sample",
  "expectedCompletionDate": "2019-05-02T08:13:59.506Z",
  "externalId": [
    {
      "@type": "ExternalIdentifier",
      "owner": "TMF",
      "externalIdentifierType": "POnumber",
      "id": "456"
    }
  ],
  "creationDate": "2019-04-30T08:13:59.506Z",
  "priority": "1",
  "requestedCompletionDate": "2019-05-02T08:13:59.506Z",
  "requestedStartDate": "2019-05-03T08:13:59.506Z",
  "channel": [
    {
      "role": "Used channel for order capture",
      "@type": "RelatedChannel",
      "channel": {
        "id": "1",
        "name": "Online channel",
        "@type": "ChannelRef"
      }
    }
  ],
  "note": [
    {
      "id": "1",
      "author": "customer care agent",
      "date": "2019-04-30T08:13:59.509Z",
      "text": "This is a TMF product order illustration",
      "@type": "Note"
    }
  ],
  "productOrderItem": [
    {
      "id": "100",
      "quantity": 1,
      "action": "add",
      "productOffering": {
        "id": "14277",
        "href": "https://host:port/productCatalogManagement/v5/productOffering/14277",
        "name": "TMF25",
        "@type": "ProductOfferingRef"
      },
      "productOrderItemRelationship": [
        {
          "id": "110",
          "relationshipType": "bundles",
          "@type": "OrderItemRelationship"
        },
        {
          "id": "120",
          "relationshipType": "bundles",
          "@type": "OrderItemRelationship"
        },
        {
          "id": "130",
          "relationshipType": "bundles",
          "@type": "OrderItemRelationship"
        }
      ],
      "state": "completed",
      "@type": "ProductOrderItem"
    },
    {
      "id": "110",
      "quantity": 1,
      "action": "add",
      "itemPrice": [
        {
          "description": "Access Fee",
          "name": "Access Fee",
          "priceType": "nonRecurring",
          "@type": "OrderPrice",
          "price": {
            "taxRate": 0,
            "@type": "Price",
            "dutyFreeAmount": {
              "unit": "EUR",
              "value": 0.99
            },
            "taxIncludedAmount": {
              "unit": "EUR",
              "value": 0.99
            }
          }
        }
      ],
      "payment": [
        {
          "id": "2365",
          "href": "https://host:port/paymentManagement/v5/cashPayment/2365",
          "name": "Cash payment for access fee",
          "@type": "PaymentRef",
          "@referredType": "CashPayment"
        }
      ],
      "product": {
        "isBundle": false,
        "@type": "Product",
        "productCharacteristic": [
          {
            "name": "TEL_MSISDN",
            "id": "Char6",
            "@type": "StringCharacteristic",
            "value": "415 555 0139",
            "valueType": "string"
          }
        ],
        "productSpecification": {
          "id": "14307",
          "href": "https://host:port/productCatalogManagement/v5/productSpecification/14307",
          "name": "Mobile Telephony",
          "version": "1",
          "@type": "ProductSpecificationRef"
        }
      },
      "productOffering": {
        "id": "14305",
        "href": "https://host:port/productCatalogManagement/v5/productOffering/14305",
        "name": "TMF Mobile Telephony",
        "@type": "ProductOfferingRef"
      },
      "state": "completed",
      "@type": "ProductOrderItem"
    },
    {
      "id": "120",
      "quantity": 1,
      "action": "add",
      "billingAccount": {
        "id": "1513",
        "href": "https://host:port/billingAccountManagement/v5/billingAccount/1513",
        "@type": "BillingAccountRef"
      },
      "itemPrice": [
        {
          "description": "Tariff plan monthly fee",
          "name": "MonthlyFee",
          "priceType": "recurring",
          "@type": "OrderPrice",
          "recurringChargePeriod": "month",
          "price": {
            "taxRate": 0,
            "@type": "Price",
            "dutyFreeAmount": {
              "unit": "EUR",
              "value": 20
            },
            "taxIncludedAmount": {
              "unit": "EUR",
              "value": 20
            }
          },
          "priceAlteration": [
            {
              "applicationDuration": 3,
              "description": "20% for first 3 months",
              "name": "WelcomeDiscount",
              "priceType": "recurring",
              "priority": 1,
              "recurringChargePeriod": "month",
              "@type": "PriceAlteration",
              "price": {
                "percentage": 20,
                "taxRate": 0,
                "@type": "Price"
              }
            }
          ]
        }
      ],
      "itemTerm": [
        {
          "description": "Tariff plan 12 Months commitment",
          "name": "12Months",
          "@type": "OrderTerm",
          "duration": {
            "amount": 12,
            "units": "month",
            "@type": "Duration"
          }
        }
      ],
      "product": {
        "isBundle": false,
        "@type": "Product",
        "productSpecification": {
          "id": "14395",
          "href": "https://host:port/productCatalogManagement/v5/productSpecification/14395",
          "name": "TMF Tariff plan",
          "version": "1",
          "@type": "ProductSpecificationRef"
        }
      },
      "productOffering": {
        "id": "14344",
        "href": "https://host:port/productCatalogManagement/v5/productOffering/14344",
        "name": "TMF Tariff Plan",
        "@type": "ProductOfferingRef"
      },
      "productOrderItemRelationship": [
        {
          "id": "110",
          "relationshipType": "reliesOn",
          "@type": "OrderItemRelationship"
        }
      ],
      "state": "completed",
      "@type": "ProductOrderItem"
    },
    {
      "id": "130",
      "quantity": 1,
      "action": "add",
      "product": {
        "isBundle": false,
        "@type": "Product",
        "productCharacteristic": [
          {
            "name": "CoverageOptions",
            "id": "Char7",
            "@type": "StringCharacteristic",
            "value": "National",
            "valueType": "string"
          }
        ],
        "productSpecification": {
          "id": "14353",
          "href": "https://host:port/productCatalogManagement/v5/productSpecification/14353",
          "name": "Coverage",
          "version": "1",
          "@type": "ProductSpecificationRef"
        }
      },
      "productOffering": {
        "id": "14354",
        "href": "https://host:port/productCatalogManagement/v5/productOffering/14354",
        "name": "Coverage Options",
        "@type": "ProductOfferingRef"
      },
      "productOrderItemRelationship": [
        {
          "id": "110",
          "relationshipType": "reliesOn",
          "@type": "OrderItemRelationship"
        }
      ],
      "state": "completed",
      "@type": "ProductOrderItem"
    }
  ],
  "relatedParty": [
    {
      "role": "Seller",
      "partyOrPartyRole": {
        "id": "456-dd-df45",
        "href": "https://host:port/partyManagement/v5/individual/456-dd-df45",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    },
    {
      "role": "Customer",
      "partyOrPartyRole": {
        "id": "ff55-hjy4",
        "href": "https://host:port/partyRoleManagement/v5/customer/ff55-hjy4",
        "@type": "PartyRoleRef",
        "@referredType": "Customer"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    }
  ],
  "state": "completed",
  "tmfType": "ProductOrder",
  "source": "Adapted from the example payload 'retrieveProductOrderById1_response' of the TMF622 ProductOrdering 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ProductOrder NGSI-v2 normalized Example

Here is an example of a ProductOrder in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOrder:30001",
  "type": "ProductOrder",
  "tmfId": {
    "type": "Text",
    "value": "30001"
  },
  "category": {
    "type": "Text",
    "value": "B2C product order"
  },
  "completionDate": {
    "type": "DateTime",
    "value": "2019-05-02T08:13:59.506Z"
  },
  "description": {
    "type": "Text",
    "value": "Product Order illustration sample"
  },
  "expectedCompletionDate": {
    "type": "DateTime",
    "value": "2019-05-02T08:13:59.506Z"
  },
  "externalId": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "ExternalIdentifier",
        "owner": "TMF",
        "externalIdentifierType": "POnumber",
        "id": "456"
      }
    ]
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2019-04-30T08:13:59.506Z"
  },
  "priority": {
    "type": "Text",
    "value": "1"
  },
  "requestedCompletionDate": {
    "type": "DateTime",
    "value": "2019-05-02T08:13:59.506Z"
  },
  "requestedStartDate": {
    "type": "DateTime",
    "value": "2019-05-03T08:13:59.506Z"
  },
  "channel": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "Used channel for order capture",
        "@type": "RelatedChannel",
        "channel": {
          "id": "1",
          "name": "Online channel",
          "@type": "ChannelRef"
        }
      }
    ]
  },
  "note": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1",
        "author": "customer care agent",
        "date": "2019-04-30T08:13:59.509Z",
        "text": "This is a TMF product order illustration",
        "@type": "Note"
      }
    ]
  },
  "productOrderItem": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "100",
        "quantity": 1,
        "action": "add",
        "productOffering": {
          "id": "14277",
          "href": "https://host:port/productCatalogManagement/v5/productOffering/14277",
          "name": "TMF25",
          "@type": "ProductOfferingRef"
        },
        "productOrderItemRelationship": [
          {
            "id": "110",
            "relationshipType": "bundles",
            "@type": "OrderItemRelationship"
          },
          {
            "id": "120",
            "relationshipType": "bundles",
            "@type": "OrderItemRelationship"
          },
          {
            "id": "130",
            "relationshipType": "bundles",
            "@type": "OrderItemRelationship"
          }
        ],
        "state": "completed",
        "@type": "ProductOrderItem"
      },
      {
        "id": "110",
        "quantity": 1,
        "action": "add",
        "itemPrice": [
          {
            "description": "Access Fee",
            "name": "Access Fee",
            "priceType": "nonRecurring",
            "@type": "OrderPrice",
            "price": {
              "taxRate": 0,
              "@type": "Price",
              "dutyFreeAmount": {
                "unit": "EUR",
                "value": 0.99
              },
              "taxIncludedAmount": {
                "unit": "EUR",
                "value": 0.99
              }
            }
          }
        ],
        "payment": [
          {
            "id": "2365",
            "href": "https://host:port/paymentManagement/v5/cashPayment/2365",
            "name": "Cash payment for access fee",
            "@type": "PaymentRef",
            "@referredType": "CashPayment"
          }
        ],
        "product": {
          "isBundle": false,
          "@type": "Product",
          "productCharacteristic": [
            {
              "name": "TEL_MSISDN",
              "id": "Char6",
              "@type": "StringCharacteristic",
              "value": "415 555 0139",
              "valueType": "string"
            }
          ],
          "productSpecification": {
            "id": "14307",
            "href": "https://host:port/productCatalogManagement/v5/productSpecification/14307",
            "name": "Mobile Telephony",
            "version": "1",
            "@type": "ProductSpecificationRef"
          }
        },
        "productOffering": {
          "id": "14305",
          "href": "https://host:port/productCatalogManagement/v5/productOffering/14305",
          "name": "TMF Mobile Telephony",
          "@type": "ProductOfferingRef"
        },
        "state": "completed",
        "@type": "ProductOrderItem"
      },
      {
        "id": "120",
        "quantity": 1,
        "action": "add",
        "billingAccount": {
          "id": "1513",
          "href": "https://host:port/billingAccountManagement/v5/billingAccount/1513",
          "@type": "BillingAccountRef"
        },
        "itemPrice": [
          {
            "description": "Tariff plan monthly fee",
            "name": "MonthlyFee",
            "priceType": "recurring",
            "@type": "OrderPrice",
            "recurringChargePeriod": "month",
            "price": {
              "taxRate": 0,
              "@type": "Price",
              "dutyFreeAmount": {
                "unit": "EUR",
                "value": 20
              },
              "taxIncludedAmount": {
                "unit": "EUR",
                "value": 20
              }
            },
            "priceAlteration": [
              {
                "applicationDuration": 3,
                "description": "20% for first 3 months",
                "name": "WelcomeDiscount",
                "priceType": "recurring",
                "priority": 1,
                "recurringChargePeriod": "month",
                "@type": "PriceAlteration",
                "price": {
                  "percentage": 20,
                  "taxRate": 0,
                  "@type": "Price"
                }
              }
            ]
          }
        ],
        "itemTerm": [
          {
            "description": "Tariff plan 12 Months commitment",
            "name": "12Months",
            "@type": "OrderTerm",
            "duration": {
              "amount": 12,
              "units": "month",
              "@type": "Duration"
            }
          }
        ],
        "product": {
          "isBundle": false,
          "@type": "Product",
          "productSpecification": {
            "id": "14395",
            "href": "https://host:port/productCatalogManagement/v5/productSpecification/14395",
            "name": "TMF Tariff plan",
            "version": "1",
            "@type": "ProductSpecificationRef"
          }
        },
        "productOffering": {
          "id": "14344",
          "href": "https://host:port/productCatalogManagement/v5/productOffering/14344",
          "name": "TMF Tariff Plan",
          "@type": "ProductOfferingRef"
        },
        "productOrderItemRelationship": [
          {
            "id": "110",
            "relationshipType": "reliesOn",
            "@type": "OrderItemRelationship"
          }
        ],
        "state": "completed",
        "@type": "ProductOrderItem"
      },
      {
        "id": "130",
        "quantity": 1,
        "action": "add",
        "product": {
          "isBundle": false,
          "@type": "Product",
          "productCharacteristic": [
            {
              "name": "CoverageOptions",
              "id": "Char7",
              "@type": "StringCharacteristic",
              "value": "National",
              "valueType": "string"
            }
          ],
          "productSpecification": {
            "id": "14353",
            "href": "https://host:port/productCatalogManagement/v5/productSpecification/14353",
            "name": "Coverage",
            "version": "1",
            "@type": "ProductSpecificationRef"
          }
        },
        "productOffering": {
          "id": "14354",
          "href": "https://host:port/productCatalogManagement/v5/productOffering/14354",
          "name": "Coverage Options",
          "@type": "ProductOfferingRef"
        },
        "productOrderItemRelationship": [
          {
            "id": "110",
            "relationshipType": "reliesOn",
            "@type": "OrderItemRelationship"
          }
        ],
        "state": "completed",
        "@type": "ProductOrderItem"
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "Seller",
        "partyOrPartyRole": {
          "id": "456-dd-df45",
          "href": "https://host:port/partyManagement/v5/individual/456-dd-df45",
          "@type": "PartyRef",
          "@referredType": "Individual"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      },
      {
        "role": "Customer",
        "partyOrPartyRole": {
          "id": "ff55-hjy4",
          "href": "https://host:port/partyRoleManagement/v5/customer/ff55-hjy4",
          "@type": "PartyRoleRef",
          "@referredType": "Customer"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      }
    ]
  },
  "state": {
    "type": "Text",
    "value": "completed"
  },
  "tmfType": {
    "type": "Text",
    "value": "ProductOrder"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'retrieveProductOrderById1_response' of the TMF622 ProductOrdering 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ProductOrder NGSI-LD key-values Example

Here is an example of a ProductOrder in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOrder:30001",
  "type": "ProductOrder",
  "tmfId": "30001",
  "category": "B2C product order",
  "completionDate": "2019-05-02T08:13:59.506Z",
  "description": "Product Order illustration sample",
  "expectedCompletionDate": "2019-05-02T08:13:59.506Z",
  "externalId": [
    {
      "@type": "ExternalIdentifier",
      "owner": "TMF",
      "externalIdentifierType": "POnumber",
      "id": "456"
    }
  ],
  "creationDate": "2019-04-30T08:13:59.506Z",
  "priority": "1",
  "requestedCompletionDate": "2019-05-02T08:13:59.506Z",
  "requestedStartDate": "2019-05-03T08:13:59.506Z",
  "channel": [
    {
      "role": "Used channel for order capture",
      "@type": "RelatedChannel",
      "channel": {
        "id": "1",
        "name": "Online channel",
        "@type": "ChannelRef"
      }
    }
  ],
  "note": [
    {
      "id": "1",
      "author": "customer care agent",
      "date": "2019-04-30T08:13:59.509Z",
      "text": "This is a TMF product order illustration",
      "@type": "Note"
    }
  ],
  "productOrderItem": [
    {
      "id": "100",
      "quantity": 1,
      "action": "add",
      "productOffering": {
        "id": "14277",
        "href": "https://host:port/productCatalogManagement/v5/productOffering/14277",
        "name": "TMF25",
        "@type": "ProductOfferingRef"
      },
      "productOrderItemRelationship": [
        {
          "id": "110",
          "relationshipType": "bundles",
          "@type": "OrderItemRelationship"
        },
        {
          "id": "120",
          "relationshipType": "bundles",
          "@type": "OrderItemRelationship"
        },
        {
          "id": "130",
          "relationshipType": "bundles",
          "@type": "OrderItemRelationship"
        }
      ],
      "state": "completed",
      "@type": "ProductOrderItem"
    },
    {
      "id": "110",
      "quantity": 1,
      "action": "add",
      "itemPrice": [
        {
          "description": "Access Fee",
          "name": "Access Fee",
          "priceType": "nonRecurring",
          "@type": "OrderPrice",
          "price": {
            "taxRate": 0,
            "@type": "Price",
            "dutyFreeAmount": {
              "unit": "EUR",
              "value": 0.99
            },
            "taxIncludedAmount": {
              "unit": "EUR",
              "value": 0.99
            }
          }
        }
      ],
      "payment": [
        {
          "id": "2365",
          "href": "https://host:port/paymentManagement/v5/cashPayment/2365",
          "name": "Cash payment for access fee",
          "@type": "PaymentRef",
          "@referredType": "CashPayment"
        }
      ],
      "product": {
        "isBundle": false,
        "@type": "Product",
        "productCharacteristic": [
          {
            "name": "TEL_MSISDN",
            "id": "Char6",
            "@type": "StringCharacteristic",
            "value": "415 555 0139",
            "valueType": "string"
          }
        ],
        "productSpecification": {
          "id": "14307",
          "href": "https://host:port/productCatalogManagement/v5/productSpecification/14307",
          "name": "Mobile Telephony",
          "version": "1",
          "@type": "ProductSpecificationRef"
        }
      },
      "productOffering": {
        "id": "14305",
        "href": "https://host:port/productCatalogManagement/v5/productOffering/14305",
        "name": "TMF Mobile Telephony",
        "@type": "ProductOfferingRef"
      },
      "state": "completed",
      "@type": "ProductOrderItem"
    },
    {
      "id": "120",
      "quantity": 1,
      "action": "add",
      "billingAccount": {
        "id": "1513",
        "href": "https://host:port/billingAccountManagement/v5/billingAccount/1513",
        "@type": "BillingAccountRef"
      },
      "itemPrice": [
        {
          "description": "Tariff plan monthly fee",
          "name": "MonthlyFee",
          "priceType": "recurring",
          "@type": "OrderPrice",
          "recurringChargePeriod": "month",
          "price": {
            "taxRate": 0,
            "@type": "Price",
            "dutyFreeAmount": {
              "unit": "EUR",
              "value": 20
            },
            "taxIncludedAmount": {
              "unit": "EUR",
              "value": 20
            }
          },
          "priceAlteration": [
            {
              "applicationDuration": 3,
              "description": "20% for first 3 months",
              "name": "WelcomeDiscount",
              "priceType": "recurring",
              "priority": 1,
              "recurringChargePeriod": "month",
              "@type": "PriceAlteration",
              "price": {
                "percentage": 20,
                "taxRate": 0,
                "@type": "Price"
              }
            }
          ]
        }
      ],
      "itemTerm": [
        {
          "description": "Tariff plan 12 Months commitment",
          "name": "12Months",
          "@type": "OrderTerm",
          "duration": {
            "amount": 12,
            "units": "month",
            "@type": "Duration"
          }
        }
      ],
      "product": {
        "isBundle": false,
        "@type": "Product",
        "productSpecification": {
          "id": "14395",
          "href": "https://host:port/productCatalogManagement/v5/productSpecification/14395",
          "name": "TMF Tariff plan",
          "version": "1",
          "@type": "ProductSpecificationRef"
        }
      },
      "productOffering": {
        "id": "14344",
        "href": "https://host:port/productCatalogManagement/v5/productOffering/14344",
        "name": "TMF Tariff Plan",
        "@type": "ProductOfferingRef"
      },
      "productOrderItemRelationship": [
        {
          "id": "110",
          "relationshipType": "reliesOn",
          "@type": "OrderItemRelationship"
        }
      ],
      "state": "completed",
      "@type": "ProductOrderItem"
    },
    {
      "id": "130",
      "quantity": 1,
      "action": "add",
      "product": {
        "isBundle": false,
        "@type": "Product",
        "productCharacteristic": [
          {
            "name": "CoverageOptions",
            "id": "Char7",
            "@type": "StringCharacteristic",
            "value": "National",
            "valueType": "string"
          }
        ],
        "productSpecification": {
          "id": "14353",
          "href": "https://host:port/productCatalogManagement/v5/productSpecification/14353",
          "name": "Coverage",
          "version": "1",
          "@type": "ProductSpecificationRef"
        }
      },
      "productOffering": {
        "id": "14354",
        "href": "https://host:port/productCatalogManagement/v5/productOffering/14354",
        "name": "Coverage Options",
        "@type": "ProductOfferingRef"
      },
      "productOrderItemRelationship": [
        {
          "id": "110",
          "relationshipType": "reliesOn",
          "@type": "OrderItemRelationship"
        }
      ],
      "state": "completed",
      "@type": "ProductOrderItem"
    }
  ],
  "relatedParty": [
    {
      "role": "Seller",
      "partyOrPartyRole": {
        "id": "456-dd-df45",
        "href": "https://host:port/partyManagement/v5/individual/456-dd-df45",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    },
    {
      "role": "Customer",
      "partyOrPartyRole": {
        "id": "ff55-hjy4",
        "href": "https://host:port/partyRoleManagement/v5/customer/ff55-hjy4",
        "@type": "PartyRoleRef",
        "@referredType": "Customer"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    }
  ],
  "state": "completed",
  "tmfType": "ProductOrder",
  "source": "Adapted from the example payload 'retrieveProductOrderById1_response' of the TMF622 ProductOrdering 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductOrder/context.jsonld"
  ]
}
```

</details>

#### ProductOrder NGSI-LD normalized Example

Here is an example of a ProductOrder in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOrder:30001",
  "type": "ProductOrder",
  "tmfId": {
    "type": "Property",
    "value": "30001"
  },
  "category": {
    "type": "Property",
    "value": "B2C product order"
  },
  "completionDate": {
    "type": "Property",
    "value": "2019-05-02T08:13:59.506Z"
  },
  "description": {
    "type": "Property",
    "value": "Product Order illustration sample"
  },
  "expectedCompletionDate": {
    "type": "Property",
    "value": "2019-05-02T08:13:59.506Z"
  },
  "externalId": {
    "type": "Property",
    "value": [
      {
        "@type": "ExternalIdentifier",
        "owner": "TMF",
        "externalIdentifierType": "POnumber",
        "id": "456"
      }
    ]
  },
  "creationDate": {
    "type": "Property",
    "value": "2019-04-30T08:13:59.506Z"
  },
  "priority": {
    "type": "Property",
    "value": "1"
  },
  "requestedCompletionDate": {
    "type": "Property",
    "value": "2019-05-02T08:13:59.506Z"
  },
  "requestedStartDate": {
    "type": "Property",
    "value": "2019-05-03T08:13:59.506Z"
  },
  "channel": {
    "type": "Property",
    "value": [
      {
        "role": "Used channel for order capture",
        "@type": "RelatedChannel",
        "channel": {
          "id": "1",
          "name": "Online channel",
          "@type": "ChannelRef"
        }
      }
    ]
  },
  "note": {
    "type": "Property",
    "value": [
      {
        "id": "1",
        "author": "customer care agent",
        "date": "2019-04-30T08:13:59.509Z",
        "text": "This is a TMF product order illustration",
        "@type": "Note"
      }
    ]
  },
  "productOrderItem": {
    "type": "Property",
    "value": [
      {
        "id": "100",
        "quantity": 1,
        "action": "add",
        "productOffering": {
          "id": "14277",
          "href": "https://host:port/productCatalogManagement/v5/productOffering/14277",
          "name": "TMF25",
          "@type": "ProductOfferingRef"
        },
        "productOrderItemRelationship": [
          {
            "id": "110",
            "relationshipType": "bundles",
            "@type": "OrderItemRelationship"
          },
          {
            "id": "120",
            "relationshipType": "bundles",
            "@type": "OrderItemRelationship"
          },
          {
            "id": "130",
            "relationshipType": "bundles",
            "@type": "OrderItemRelationship"
          }
        ],
        "state": "completed",
        "@type": "ProductOrderItem"
      },
      {
        "id": "110",
        "quantity": 1,
        "action": "add",
        "itemPrice": [
          {
            "description": "Access Fee",
            "name": "Access Fee",
            "priceType": "nonRecurring",
            "@type": "OrderPrice",
            "price": {
              "taxRate": 0,
              "@type": "Price",
              "dutyFreeAmount": {
                "unit": "EUR",
                "value": 0.99
              },
              "taxIncludedAmount": {
                "unit": "EUR",
                "value": 0.99
              }
            }
          }
        ],
        "payment": [
          {
            "id": "2365",
            "href": "https://host:port/paymentManagement/v5/cashPayment/2365",
            "name": "Cash payment for access fee",
            "@type": "PaymentRef",
            "@referredType": "CashPayment"
          }
        ],
        "product": {
          "isBundle": false,
          "@type": "Product",
          "productCharacteristic": [
            {
              "name": "TEL_MSISDN",
              "id": "Char6",
              "@type": "StringCharacteristic",
              "value": "415 555 0139",
              "valueType": "string"
            }
          ],
          "productSpecification": {
            "id": "14307",
            "href": "https://host:port/productCatalogManagement/v5/productSpecification/14307",
            "name": "Mobile Telephony",
            "version": "1",
            "@type": "ProductSpecificationRef"
          }
        },
        "productOffering": {
          "id": "14305",
          "href": "https://host:port/productCatalogManagement/v5/productOffering/14305",
          "name": "TMF Mobile Telephony",
          "@type": "ProductOfferingRef"
        },
        "state": "completed",
        "@type": "ProductOrderItem"
      },
      {
        "id": "120",
        "quantity": 1,
        "action": "add",
        "billingAccount": {
          "id": "1513",
          "href": "https://host:port/billingAccountManagement/v5/billingAccount/1513",
          "@type": "BillingAccountRef"
        },
        "itemPrice": [
          {
            "description": "Tariff plan monthly fee",
            "name": "MonthlyFee",
            "priceType": "recurring",
            "@type": "OrderPrice",
            "recurringChargePeriod": "month",
            "price": {
              "taxRate": 0,
              "@type": "Price",
              "dutyFreeAmount": {
                "unit": "EUR",
                "value": 20
              },
              "taxIncludedAmount": {
                "unit": "EUR",
                "value": 20
              }
            },
            "priceAlteration": [
              {
                "applicationDuration": 3,
                "description": "20% for first 3 months",
                "name": "WelcomeDiscount",
                "priceType": "recurring",
                "priority": 1,
                "recurringChargePeriod": "month",
                "@type": "PriceAlteration",
                "price": {
                  "percentage": 20,
                  "taxRate": 0,
                  "@type": "Price"
                }
              }
            ]
          }
        ],
        "itemTerm": [
          {
            "description": "Tariff plan 12 Months commitment",
            "name": "12Months",
            "@type": "OrderTerm",
            "duration": {
              "amount": 12,
              "units": "month",
              "@type": "Duration"
            }
          }
        ],
        "product": {
          "isBundle": false,
          "@type": "Product",
          "productSpecification": {
            "id": "14395",
            "href": "https://host:port/productCatalogManagement/v5/productSpecification/14395",
            "name": "TMF Tariff plan",
            "version": "1",
            "@type": "ProductSpecificationRef"
          }
        },
        "productOffering": {
          "id": "14344",
          "href": "https://host:port/productCatalogManagement/v5/productOffering/14344",
          "name": "TMF Tariff Plan",
          "@type": "ProductOfferingRef"
        },
        "productOrderItemRelationship": [
          {
            "id": "110",
            "relationshipType": "reliesOn",
            "@type": "OrderItemRelationship"
          }
        ],
        "state": "completed",
        "@type": "ProductOrderItem"
      },
      {
        "id": "130",
        "quantity": 1,
        "action": "add",
        "product": {
          "isBundle": false,
          "@type": "Product",
          "productCharacteristic": [
            {
              "name": "CoverageOptions",
              "id": "Char7",
              "@type": "StringCharacteristic",
              "value": "National",
              "valueType": "string"
            }
          ],
          "productSpecification": {
            "id": "14353",
            "href": "https://host:port/productCatalogManagement/v5/productSpecification/14353",
            "name": "Coverage",
            "version": "1",
            "@type": "ProductSpecificationRef"
          }
        },
        "productOffering": {
          "id": "14354",
          "href": "https://host:port/productCatalogManagement/v5/productOffering/14354",
          "name": "Coverage Options",
          "@type": "ProductOfferingRef"
        },
        "productOrderItemRelationship": [
          {
            "id": "110",
            "relationshipType": "reliesOn",
            "@type": "OrderItemRelationship"
          }
        ],
        "state": "completed",
        "@type": "ProductOrderItem"
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "Seller",
        "partyOrPartyRole": {
          "id": "456-dd-df45",
          "href": "https://host:port/partyManagement/v5/individual/456-dd-df45",
          "@type": "PartyRef",
          "@referredType": "Individual"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      },
      {
        "role": "Customer",
        "partyOrPartyRole": {
          "id": "ff55-hjy4",
          "href": "https://host:port/partyRoleManagement/v5/customer/ff55-hjy4",
          "@type": "PartyRoleRef",
          "@referredType": "Customer"
        },
        "@type": "RelatedPartyRefOrPartyRoleRef"
      }
    ]
  },
  "state": {
    "type": "Property",
    "value": "completed"
  },
  "tmfType": {
    "type": "Property",
    "value": "ProductOrder"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'retrieveProductOrderById1_response' of the TMF622 ProductOrdering 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductOrder/context.jsonld"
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

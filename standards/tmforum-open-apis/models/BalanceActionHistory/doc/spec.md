<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: BalanceActionHistory
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A history of the following operations performed on the bucket: TopupBalance, AdjustBalance and TransferBalance (TM Forum TMF654 Prepay Balance Management 4.0.0, Swagger definition BalanceActionHistory; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:BalanceActionHistory:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'BalanceActionHistory'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:BalanceActionHistory:&lt;tmfId&gt;. Unique Identifier for the resource. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/id](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/id)
- `href[string]`: A reference to the resource. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/href](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/href)
- `confirmationDate[date-time]`: Date when the deduction was confirmed in the server. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/confirmationDate](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/confirmationDate)
- `description[string]`: Description of the recharge operation. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/description](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/description)
- `isAutoTopup[boolean]`: Indicates if the topup requested is an autotopup (to be processed periodically). Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/isAutoTopup](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/isAutoTopup)
- `numberOfPeriods[integer]`: For autotopup indicates the number of occurrences of the period the recharge operation must be executed. If not included then no limit is set to stop the executionof the topup every period. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/numberOfPeriods](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/numberOfPeriods)
- `reason[string]`: Text describing the reason for the action/task. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/reason](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/reason)
- `requestedDate[date-time]`: Date when the deduction request was received in the server. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/requestedDate](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/requestedDate)
- `voucher[string]`: Identifier for a voucher when the topup can be performed by this means. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/voucher](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/voucher)
- `adjustType[string]`: valid values are RecurringCharge or OneTimeCharge. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/adjustType](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/adjustType)
- `amount[object]`: Indicate the amount on the bucket. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/amount](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/amount)
  - `amount[float]`: Numeric value in a given unit
  - `units[string]`: Unit
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `balanceTopup[object]`: Related Entity reference. A related balance topup defines a relationship via a role to another balance topup. Used in the PrepayBalanceManagement API to track child topups that are related to the parent (initiating balance topup resource). PrepayBalanceManagement defines the child role. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/balanceTopup](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/balanceTopup)
  - `id[string]`: unique identifier
  - `href[string]`: Hyperlink reference
  - `name[string]`: Name of the related entity.
  - `role[string]`: Role played by the TopupBalance. In the PrepayBalanceManagement API this is parent or child
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `bucket[uri]`: A reference to the bucket impacted by the request or the value itself. In TMF this is a BucketRef object; here the NGSI-LD id of the referenced Bucket entity (urn:ngsi-ld:Bucket:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/bucket](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/bucket)
- `channel[object]`: Indicator for the channel used to request the transfer operation. Structure including at least attribute name. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/channel](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/channel)
  - `id[string]`: unique identifier
  - `href[string]`: Hyperlink reference
  - `name[string]`: Name of the channel.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `costOwner[string]`: Indicates which related party will bear the costs of the transfer. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/costOwner](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/costOwner)
- `logicalResource[array]`: reference to the LogicalResource eg MSISDN. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/logicalResource](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/logicalResource)
- `partyAccount[uri]`: A reference to the account that owns the bucket impacted by the balance related operation. In TMF this is a PartyAccountRef object; here the NGSI-LD id of the referenced PartyAccount entity (urn:ngsi-ld:PartyAccount:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/partyAccount](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/partyAccount)
- `paymentMethod[uri]`: Payment method used for the recharge operation (e.g.: cash, credit card). Structure including at least attribute dname. Notice that the use of a voucher can be managed as a specific methodtype, where he voucher code can be passed as value. In TMF this is a PaymentMethodRef object; here the NGSI-LD id of the referenced PaymentMethod entity (urn:ngsi-ld:PaymentMethod:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/paymentMethod](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/paymentMethod)
- `product[array]`: In TMF this is an array of ProductRef objects; here the NGSI-LD ids of the referenced Product entities (urn:ngsi-ld:Product:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/product](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/product)
- `receiver[object]`: Identifier for the user/customer/entity that receives the transfer when it is required to indicate additional customer hierarchy information regarding the entity receiving the balance transfer Structure including at least attributes “role” and “name”. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiver](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiver)
  - `id[string]`: unique identifier
  - `href[string]`: Hyperlink reference
  - `name[string]`: Name of the related entity.
  - `role[string]`: Role played by the related party
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `receiverBucket[uri]`: A reference to the bucket to which the balance will be transferred. In TMF this is a BucketRef object; here the NGSI-LD id of the referenced Bucket entity (urn:ngsi-ld:Bucket:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiverBucket](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiverBucket)
- `receiverBucketUsageType[string]`: Type of prepay balance bucket (e.g.: roaming-data, data, roaming-voice etc). Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiverBucketUsageType](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiverBucketUsageType)
- `receiverLogicalResource[object]`: A reference to the logical resource that can be used to identify the bucket balance for example where product ids are not unique. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiverLogicalResource](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiverLogicalResource)
  - `id[string]`: unique identifier
  - `href[string]`: Hyperlink reference
  - `name[string]`: Name of the related entity.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `receiverProduct[uri]`: In TMF this is a ProductRef object; here the NGSI-LD id of the referenced Product entity (urn:ngsi-ld:Product:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiverProduct](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiverProduct)
- `recurringPeriod[string]`: For autotopup indicates the periodicity for the recharge operation (monthly, weekly, ). Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/recurringPeriod](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/recurringPeriod)
- `relatedParty[array]`: Used to provide information about any other entity with relation to the operation. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/relatedParty](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/relatedParty)
- `requestor[object]`: Identifier for the user/customer/entity that performs the transfer action.This can be used to indicate the identifier of an agent that performs the operation on behalf of a user via a customer service channel Structure including at least attributes “role” and “name”. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/requestor](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/requestor)
  - `id[string]`: unique identifier
  - `href[string]`: Hyperlink reference
  - `name[string]`: Name of the related entity.
  - `role[string]`: Role played by the related party
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `status[string]`: Status of the operation. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/status](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/status)
- `transferCost[object]`: Associated cost to be charged for the transfer operation (can be monetary or non-monetary). Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/transferCost](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/transferCost)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A positive floating point number
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `usageType[string]`: defines the type of the underlying Balance eg data,voice, any currency eg EUR, USD etc. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/usageType](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/usageType)
- `validFor[object]`: The period for which the balance in the bucket is valid. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/validFor](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/@baseType](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/@schemaLocation](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'BalanceActionHistory' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/@type](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `receiverLogicalResource`
- `status`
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
BalanceActionHistory:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:BalanceActionHistory:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - BalanceActionHistory
      description: NGSI-LD Entity type. It must be equal to 'BalanceActionHistory'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:BalanceActionHistory:<tmfId>. Unique Identifier for the resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/id
    href:
      type: string
      description: A reference to the resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/href
    confirmationDate:
      type: string
      format: date-time
      description: Date when the deduction was confirmed in the server
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/confirmationDate
    description:
      type: string
      description: Description of the recharge operation
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/description
    isAutoTopup:
      type: boolean
      description: Indicates if the topup requested is an autotopup (to be processed periodically)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/isAutoTopup
    numberOfPeriods:
      type: integer
      description: For autotopup indicates the number of occurrences of the period the recharge operation must be executed. If not included then no limit is set to stop the executionof the topup every period
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/numberOfPeriods
    reason:
      type: string
      description: Text describing the reason for the action/task
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/reason
    requestedDate:
      type: string
      format: date-time
      description: Date when the deduction request was received in the server
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/requestedDate
    voucher:
      type: string
      description: Identifier for a voucher when the topup can be performed by this means
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/voucher
    adjustType:
      type: string
      enum:
      - recurring
      - oneTime
      description: valid values are RecurringCharge or OneTimeCharge
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/adjustType
    amount:
      type: object
      description: Indicate the amount on the bucket
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/amount
      properties:
        amount:
          default: 1
          type: number
          format: float
          description: Numeric value in a given unit
        units:
          type: string
          description: Unit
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
    balanceTopup:
      type: object
      description: Related Entity reference. A related balance topup defines a relationship via a role to another balance topup. Used in the PrepayBalanceManagement API to track child topups that are related to the parent (initiating balance topup resource). PrepayBalanceManagement defines the child role
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/balanceTopup
      required:
      - '@referredType'
      - id
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          description: Hyperlink reference
        name:
          type: string
          description: Name of the related entity.
        role:
          type: string
          description: Role played by the TopupBalance. In the PrepayBalanceManagement API this is parent or child
        '@baseType':
          examples:
          - ResourceSpecification
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          examples:
          - https://mycsp.com:8080/tmf-api/schema/Resource/LogicalResourceSpecification.schema.json
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          examples:
          - LogicalResourceSpecification
          type: string
          description: When sub-classing, this defines the sub-class Extensible name
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
    bucket:
      type: string
      format: uri
      description: A reference to the bucket impacted by the request or the value itself. In TMF this is a BucketRef object; here the NGSI-LD id of the referenced Bucket entity (urn:ngsi-ld:Bucket:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/bucket
    channel:
      type: object
      description: Indicator for the channel used to request the transfer operation. Structure including at least attribute name
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/channel
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          description: Hyperlink reference
        name:
          type: string
          description: Name of the channel.
        '@baseType':
          examples:
          - ResourceSpecification
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          examples:
          - https://mycsp.com:8080/tmf-api/schema/Resource/LogicalResourceSpecification.schema.json
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          examples:
          - LogicalResourceSpecification
          type: string
          description: When sub-classing, this defines the sub-class Extensible name
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
      required:
      - id
    costOwner:
      type: string
      enum:
      - originator
      - receiver
      description: Indicates which related party will bear the costs of the transfer
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/costOwner
    logicalResource:
      type: array
      items:
        type: object
        description: reference to the LogicalResource eg MSISDN
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            description: Hyperlink reference
          name:
            type: string
            description: Name of the related entity.
          '@baseType':
            examples:
            - ResourceSpecification
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            examples:
            - https://mycsp.com:8080/tmf-api/schema/Resource/LogicalResourceSpecification.schema.json
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            examples:
            - LogicalResourceSpecification
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
        required:
        - id
      description: reference to the LogicalResource eg MSISDN
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/logicalResource
    partyAccount:
      type: string
      format: uri
      description: A reference to the account that owns the bucket impacted by the balance related operation. In TMF this is a PartyAccountRef object; here the NGSI-LD id of the referenced PartyAccount entity (urn:ngsi-ld:PartyAccount:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/partyAccount
    paymentMethod:
      type: string
      format: uri
      description: 'Payment method used for the recharge operation (e.g.: cash, credit card). Structure including at least attribute dname. Notice that the use of a voucher can be managed as a specific methodtype, where he voucher code can be passed as value. In TMF this is a PaymentMethodRef object; here the NGSI-LD id of the referenced PaymentMethod entity (urn:ngsi-ld:PaymentMethod:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.'
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/paymentMethod
    product:
      type: array
      items:
        type: string
        format: uri
      description: In TMF this is an array of ProductRef objects; here the NGSI-LD ids of the referenced Product entities (urn:ngsi-ld:Product:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/product
    receiver:
      type: object
      description: Identifier for the user/customer/entity that receives the transfer when it is required to indicate additional customer hierarchy information regarding the entity receiving the balance transfer Structure including at least attributes “role” and “name”
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiver
      required:
      - '@referredType'
      - id
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          description: Hyperlink reference
        name:
          type: string
          description: Name of the related entity.
        role:
          type: string
          description: Role played by the related party
        '@baseType':
          examples:
          - ResourceSpecification
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          examples:
          - https://mycsp.com:8080/tmf-api/schema/Resource/LogicalResourceSpecification.schema.json
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          examples:
          - LogicalResourceSpecification
          type: string
          description: When sub-classing, this defines the sub-class Extensible name
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
    receiverBucket:
      type: string
      format: uri
      description: A reference to the bucket to which the balance will be transferred. In TMF this is a BucketRef object; here the NGSI-LD id of the referenced Bucket entity (urn:ngsi-ld:Bucket:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiverBucket
    receiverBucketUsageType:
      type: string
      enum:
      - monetary
      - voice
      - data
      - sms
      - other
      description: 'Type of prepay balance bucket (e.g.: roaming-data, data, roaming-voice etc)'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiverBucketUsageType
    receiverLogicalResource:
      type: object
      description: A reference to the logical resource that can be used to identify the bucket balance for example where product ids are not unique.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiverLogicalResource
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          description: Hyperlink reference
        name:
          type: string
          description: Name of the related entity.
        '@baseType':
          examples:
          - ResourceSpecification
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          examples:
          - https://mycsp.com:8080/tmf-api/schema/Resource/LogicalResourceSpecification.schema.json
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          examples:
          - LogicalResourceSpecification
          type: string
          description: When sub-classing, this defines the sub-class Extensible name
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
      required:
      - id
    receiverProduct:
      type: string
      format: uri
      description: In TMF this is a ProductRef object; here the NGSI-LD id of the referenced Product entity (urn:ngsi-ld:Product:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/receiverProduct
    recurringPeriod:
      type: string
      enum:
      - weekly
      - fortnightly
      - monthly
      description: For autotopup indicates the periodicity for the recharge operation (monthly, weekly, )
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/recurringPeriod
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
            description: Hyperlink reference
          name:
            type: string
            description: Name of the related entity.
          role:
            type: string
            description: Role played by the related party
          '@baseType':
            examples:
            - ResourceSpecification
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            examples:
            - https://mycsp.com:8080/tmf-api/schema/Resource/LogicalResourceSpecification.schema.json
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            examples:
            - LogicalResourceSpecification
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: Used to provide information about any other entity with relation to the operation
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/relatedParty
    requestor:
      type: object
      description: Identifier for the user/customer/entity that performs the transfer action.This can be used to indicate the identifier of an agent that performs the operation on behalf of a user via a customer service channel Structure including at least attributes “role” and “name”
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/requestor
      required:
      - '@referredType'
      - id
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          description: Hyperlink reference
        name:
          type: string
          description: Name of the related entity.
        role:
          type: string
          description: Role played by the related party
        '@baseType':
          examples:
          - ResourceSpecification
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          examples:
          - https://mycsp.com:8080/tmf-api/schema/Resource/LogicalResourceSpecification.schema.json
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          examples:
          - LogicalResourceSpecification
          type: string
          description: When sub-classing, this defines the sub-class Extensible name
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
    status:
      type: string
      enum:
      - created
      - failed
      - cancelled
      - completed
      description: Status of the operation
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/status
    transferCost:
      type: object
      description: Associated cost to be charged for the transfer operation (can be monetary or non-monetary)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/transferCost
      properties:
        unit:
          type: string
          description: Currency (ISO4217 norm uses 3 letters to define the currency)
        value:
          type: number
          format: float
          description: A positive floating point number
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
    usageType:
      type: string
      enum:
      - monetary
      - voice
      - data
      - sms
      - other
      description: defines the type of the underlying Balance eg data,voice, any currency eg EUR, USD etc
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/usageType
    validFor:
      type: object
      description: The period for which the balance in the bucket is valid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/validFor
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
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''BalanceActionHistory'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/BalanceActionHistory/properties/@type
  type: object
  description: 'A history of the following operations performed on the bucket: TopupBalance, AdjustBalance and TransferBalance (TM Forum TMF654 Prepay Balance Management 4.0.0, Swagger definition BalanceActionHistory; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)'
  required:
  - id
  - type
  - status
  - receiverLogicalResource
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BalanceActionHistory/schema.json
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

#### BalanceActionHistory NGSI-v2 key-values Example

Here is an example of a BalanceActionHistory in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BalanceActionHistory:3af9e178-0000-4000-8000-947d02aea686",
  "type": "BalanceActionHistory",
  "tmfId": "3af9e178-0000-4000-8000-947d02aea686",
  "tmfType": "BalanceActionHistory",
  "confirmationDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative BalanceActionHistory (synthetic example generated from the TMF654 schema).",
  "isAutoTopup": true,
  "numberOfPeriods": 1,
  "reason": "example reason",
  "requestedDate": "2026-01-15T10:00:00Z",
  "voucher": "example voucher",
  "adjustType": "recurring",
  "bucket": "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3",
  "costOwner": "originator",
  "partyAccount": "urn:ngsi-ld:PartyAccount:4458",
  "paymentMethod": "urn:ngsi-ld:PaymentMethod:da8da156-0000-4000-8000-9e6bef3249a7",
  "product": [
    "urn:ngsi-ld:Product:g265-tf85"
  ],
  "receiverBucket": "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3",
  "receiverBucketUsageType": "monetary",
  "receiverLogicalResource": {
    "id": "1",
    "name": "example name",
    "@type": "LogicalResourceSpecification",
    "@referredType": "Organization"
  },
  "receiverProduct": "urn:ngsi-ld:Product:g265-tf85",
  "recurringPeriod": "weekly",
  "status": "created",
  "usageType": "monetary",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z",
    "@type": "TimePeriod"
  },
  "source": "Synthetic example generated from the TMF654 Prepay Balance Management 4.0.0 Swagger schema (the specification has no example payload for BalanceActionHistory); values are placeholders, not real data."
}
```

</details>

#### BalanceActionHistory NGSI-v2 normalized Example

Here is an example of a BalanceActionHistory in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BalanceActionHistory:3af9e178-0000-4000-8000-947d02aea686",
  "type": "BalanceActionHistory",
  "tmfId": {
    "type": "Text",
    "value": "3af9e178-0000-4000-8000-947d02aea686"
  },
  "tmfType": {
    "type": "Text",
    "value": "BalanceActionHistory"
  },
  "confirmationDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative BalanceActionHistory (synthetic example generated from the TMF654 schema)."
  },
  "isAutoTopup": {
    "type": "Boolean",
    "value": true
  },
  "numberOfPeriods": {
    "type": "Number",
    "value": 1
  },
  "reason": {
    "type": "Text",
    "value": "example reason"
  },
  "requestedDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "voucher": {
    "type": "Text",
    "value": "example voucher"
  },
  "adjustType": {
    "type": "Text",
    "value": "recurring"
  },
  "bucket": {
    "type": "URL",
    "value": "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3"
  },
  "costOwner": {
    "type": "Text",
    "value": "originator"
  },
  "partyAccount": {
    "type": "URL",
    "value": "urn:ngsi-ld:PartyAccount:4458"
  },
  "paymentMethod": {
    "type": "URL",
    "value": "urn:ngsi-ld:PaymentMethod:da8da156-0000-4000-8000-9e6bef3249a7"
  },
  "product": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Product:g265-tf85"
    ]
  },
  "receiverBucket": {
    "type": "URL",
    "value": "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3"
  },
  "receiverBucketUsageType": {
    "type": "Text",
    "value": "monetary"
  },
  "receiverLogicalResource": {
    "type": "StructuredValue",
    "value": {
      "id": "1",
      "name": "example name",
      "@type": "LogicalResourceSpecification",
      "@referredType": "Organization"
    }
  },
  "receiverProduct": {
    "type": "URL",
    "value": "urn:ngsi-ld:Product:g265-tf85"
  },
  "recurringPeriod": {
    "type": "Text",
    "value": "weekly"
  },
  "status": {
    "type": "Text",
    "value": "created"
  },
  "usageType": {
    "type": "Text",
    "value": "monetary"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z",
      "@type": "TimePeriod"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF654 Prepay Balance Management 4.0.0 Swagger schema (the specification has no example payload for BalanceActionHistory); values are placeholders, not real data."
  }
}
```

</details>

#### BalanceActionHistory NGSI-LD key-values Example

Here is an example of a BalanceActionHistory in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BalanceActionHistory:3af9e178-0000-4000-8000-947d02aea686",
  "type": "BalanceActionHistory",
  "tmfId": "3af9e178-0000-4000-8000-947d02aea686",
  "tmfType": "BalanceActionHistory",
  "confirmationDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative BalanceActionHistory (synthetic example generated from the TMF654 schema).",
  "isAutoTopup": true,
  "numberOfPeriods": 1,
  "reason": "example reason",
  "requestedDate": "2026-01-15T10:00:00Z",
  "voucher": "example voucher",
  "adjustType": "recurring",
  "bucket": "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3",
  "costOwner": "originator",
  "partyAccount": "urn:ngsi-ld:PartyAccount:4458",
  "paymentMethod": "urn:ngsi-ld:PaymentMethod:da8da156-0000-4000-8000-9e6bef3249a7",
  "product": [
    "urn:ngsi-ld:Product:g265-tf85"
  ],
  "receiverBucket": "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3",
  "receiverBucketUsageType": "monetary",
  "receiverLogicalResource": {
    "id": "1",
    "name": "example name",
    "@type": "LogicalResourceSpecification",
    "@referredType": "Organization"
  },
  "receiverProduct": "urn:ngsi-ld:Product:g265-tf85",
  "recurringPeriod": "weekly",
  "status": "created",
  "usageType": "monetary",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z",
    "@type": "TimePeriod"
  },
  "source": "Synthetic example generated from the TMF654 Prepay Balance Management 4.0.0 Swagger schema (the specification has no example payload for BalanceActionHistory); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BalanceActionHistory/context.jsonld"
  ]
}
```

</details>

#### BalanceActionHistory NGSI-LD normalized Example

Here is an example of a BalanceActionHistory in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BalanceActionHistory:3af9e178-0000-4000-8000-947d02aea686",
  "type": "BalanceActionHistory",
  "tmfId": {
    "type": "Property",
    "value": "3af9e178-0000-4000-8000-947d02aea686"
  },
  "tmfType": {
    "type": "Property",
    "value": "BalanceActionHistory"
  },
  "confirmationDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative BalanceActionHistory (synthetic example generated from the TMF654 schema)."
  },
  "isAutoTopup": {
    "type": "Property",
    "value": true
  },
  "numberOfPeriods": {
    "type": "Property",
    "value": 1
  },
  "reason": {
    "type": "Property",
    "value": "example reason"
  },
  "requestedDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "voucher": {
    "type": "Property",
    "value": "example voucher"
  },
  "adjustType": {
    "type": "Property",
    "value": "recurring"
  },
  "bucket": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3"
  },
  "costOwner": {
    "type": "Property",
    "value": "originator"
  },
  "partyAccount": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PartyAccount:4458"
  },
  "paymentMethod": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PaymentMethod:da8da156-0000-4000-8000-9e6bef3249a7"
  },
  "product": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Product:g265-tf85"
    ]
  },
  "receiverBucket": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3"
  },
  "receiverBucketUsageType": {
    "type": "Property",
    "value": "monetary"
  },
  "receiverLogicalResource": {
    "type": "Property",
    "value": {
      "id": "1",
      "name": "example name",
      "@type": "LogicalResourceSpecification",
      "@referredType": "Organization"
    }
  },
  "receiverProduct": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Product:g265-tf85"
  },
  "recurringPeriod": {
    "type": "Property",
    "value": "weekly"
  },
  "status": {
    "type": "Property",
    "value": "created"
  },
  "usageType": {
    "type": "Property",
    "value": "monetary"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z",
      "@type": "TimePeriod"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF654 Prepay Balance Management 4.0.0 Swagger schema (the specification has no example payload for BalanceActionHistory); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BalanceActionHistory/context.jsonld"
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

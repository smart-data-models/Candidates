<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CustomerBill
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The customer bill. Can be a regular recurring bill or an extra bill on demand by the customer or the csp. (TM Forum TMF678 CustomerBill 5.0.0, OpenAPI component CustomerBill; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:CustomerBill:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CustomerBill'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'CustomerBill' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:CustomerBill:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `amountDue[object]`: A base / value business entity used to represent money. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/amountDue](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/amountDue)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
- `appliedPayment[array]`: Applied payment is a payment associated with the bill. There may be a partial payment, then there should be several applied payments available. On the other hand, more than one bill could be payed by one payment. In general there is an n:m relation between payment and bill. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/appliedPayment](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/appliedPayment)
- `billDate[date-time]`: Bill date, external customer view (in consequence: different to the production date of the bill). Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billDate](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billDate)
- `billDocument[array]`: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billDocument](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billDocument)
- `billNo[string]`: Bill reference known by the customer or the party and displayed on the bill. Could be different from the id. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billNo](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billNo)
- `billingAccount[uri]`: BillingAccount reference. A BillingAccount is a detailed description of a bill structure. In TMF this is a BillingAccountRef object; here the NGSI-LD id of the referenced BillingAccount entity (urn:ngsi-ld:BillingAccount:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billingAccount](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billingAccount)
- `billingPeriod[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billingPeriod](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billingPeriod)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `billCycle[uri]`: In TMF this is a BillCycleRef object; here the NGSI-LD id of the referenced BillCycle entity (urn:ngsi-ld:BillCycle:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billCycle](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billCycle)
- `category[string]`: Category of the bill produced : normal, duplicate, interim, last, trial customer or credit note for example. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/category](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/category)
- `financialAccount[uri]`: AccountReceivable reference. An account of money owed by a party to another entity in exchange for goods or services that have been delivered or used. An account receivable aggregates the amounts of one or more party accounts (billing or settlement) owned by a given party. In TMF this is a FinancialAccountRef object; here the NGSI-LD id of the referenced FinancialAccount entity (urn:ngsi-ld:FinancialAccount:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/financialAccount](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/financialAccount)
- `lastUpdate[date-time]`: Date of bill last update. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/lastUpdate](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/lastUpdate)
- `nextBillDate[date-time]`: ). Approximate date of the next bill production given for information (only used/meaningful for on cycle / regular bills). Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/nextBillDate](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/nextBillDate)
- `paymentDueDate[date-time]`: Date at which the amount due should have been paid. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/paymentDueDate](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/paymentDueDate)
- `paymentMethod[uri]`: PaymentMethod reference. A payment method defines a specific mean of payment (e.g direct debit). In TMF this is a PaymentMethodRef object; here the NGSI-LD id of the referenced PaymentMethod entity (urn:ngsi-ld:PaymentMethod:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/paymentMethod](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/paymentMethod)
- `relatedParty[array]`: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/relatedParty](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/relatedParty)
- `remainingAmount[object]`: A base / value business entity used to represent money. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/remainingAmount](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/remainingAmount)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
- `runType[string]`: Recommended Enumeration Type (not formal forced in standard): Valid values for the runType of a bill. The bill could be produced in a regular bill cycle 'onCycle'. Otherwise the bill is produced on a request (e.g. customer request). This could be indicated by 'offCycle'. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/runType](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/runType)
- `taxExcludedAmount[object]`: A base / value business entity used to represent money. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/taxExcludedAmount](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/taxExcludedAmount)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
- `taxIncludedAmount[object]`: A base / value business entity used to represent money. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/taxIncludedAmount](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/taxIncludedAmount)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
- `taxItem[array]`: A tax item is created for each tax rate and tax type used in the bill. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/taxItem](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/taxItem)
- `state[string]`: Recommended Enumeration Type (not formal forced in standard): Valid values for the lifecycle state of the bill: new = 'bill is ready to validate or to sent', validated = 'bill is checked (manual / automatic)', sent = 'bill is sent with the channel defined in the billingaccount', settled = 'bill is payed', partiallySettled = 'bill is partially payed', onHold = 'bill will not be in further processing until open issues connected to the bill are solved'. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/state](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/state)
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
CustomerBill:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:CustomerBill:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - CustomerBill
      description: NGSI-LD Entity type. It must be equal to 'CustomerBill'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''CustomerBill'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:CustomerBill:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    amountDue:
      type: object
      description: A base / value business entity used to represent money
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/amountDue
      properties:
        unit:
          type: string
          description: Currency (ISO4217 norm uses 3 letters to define the currency)
        value:
          type: number
          format: float
          description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
    appliedPayment:
      type: array
      items:
        type: object
        description: The applied payment is the result of lettering process. It enables to assign automatically or manually part of incoming payment amount to a bill.
        properties:
          appliedAmount:
            type: object
            description: A base / value business entity used to represent money
            properties:
              unit:
                type: string
                description: Currency (ISO4217 norm uses 3 letters to define the currency)
              value:
                type: number
                format: float
                description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
          payment:
            type: object
            description: If an immediate payment has been done at the product order submission, the payment information are captured and stored (as a reference) in the order.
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
      description: Applied payment is a payment associated with the bill. There may be a partial payment, then there should be several applied payments available. On the other hand, more than one bill could be payed by one payment. In general there is an n:m relation between payment and bill.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/appliedPayment
    billDate:
      type: string
      format: date-time
      description: 'Bill date, external customer view (in consequence: different to the production date of the bill)'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billDate
    billDocument:
      type: array
      items:
        type: object
        description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself
        anyOf:
        - allOf:
          - type: object
            description: Base entity schema for use in TMForum Open-APIs
            x-ngsi:
              type: Property
            allOf:
            - $ref: '#/$defs/Extensible'
            - $ref: '#/$defs/Addressable'
          - name:
              type: string
              description: The name of the attachment
            description:
              type: string
              description: A narrative text describing the content of the attachment
              examples:
              - Photograph of the Product
            url:
              type: string
              description: Uniform Resource Locator, is a web page address (a subset of URI)
              examples:
              - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
            content:
              type: string
              format: base64
              description: The actual contents of the attachment object, if embedded, encoded as base64
            size:
              type: object
              description: An amount in a given unit
              properties:
                amount: {}
                units: {}
            validFor:
              type: object
              description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
              properties:
                startDateTime: {}
                endDateTime: {}
            attachmentType:
              type: string
              description: a business characterization of the purpose of the attachment, for example logo, instructionManual, contractCopy
            mimeType:
              type: string
              description: a technical characterization of the attachment content format using IETF Mime Types
        - allOf:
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
          - description:
              type: string
              description: A narrative text describing the content of the attachment
            url:
              description: Link to the attachment media/content
              type: string
      description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billDocument
    billNo:
      type: string
      description: Bill reference known by the customer or the party and displayed on the bill. Could be different from the id
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billNo
    billingAccount:
      type: string
      format: uri
      description: BillingAccount reference. A BillingAccount is a detailed description of a bill structure. In TMF this is a BillingAccountRef object; here the NGSI-LD id of the referenced BillingAccount entity (urn:ngsi-ld:BillingAccount:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billingAccount
    billingPeriod:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billingPeriod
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
    billCycle:
      type: string
      format: uri
      description: In TMF this is a BillCycleRef object; here the NGSI-LD id of the referenced BillCycle entity (urn:ngsi-ld:BillCycle:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/billCycle
    category:
      type: string
      description: 'Category of the bill produced : normal, duplicate, interim, last, trial customer or credit note for example'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/category
    financialAccount:
      type: string
      format: uri
      description: AccountReceivable reference. An account of money owed by a party to another entity in exchange for goods or services that have been delivered or used. An account receivable aggregates the amounts of one or more party accounts (billing or settlement) owned by a given party. In TMF this is a FinancialAccountRef object; here the NGSI-LD id of the referenced FinancialAccount entity (urn:ngsi-ld:FinancialAccount:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/financialAccount
    lastUpdate:
      type: string
      format: date-time
      description: Date of bill last update
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/lastUpdate
    nextBillDate:
      type: string
      format: date-time
      description: ). Approximate date of the next bill production given for information (only used/meaningful for on cycle / regular bills)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/nextBillDate
    paymentDueDate:
      type: string
      format: date-time
      description: Date at which the amount due should have been paid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/paymentDueDate
    paymentMethod:
      type: string
      format: uri
      description: PaymentMethod reference. A payment method defines a specific mean of payment (e.g direct debit). In TMF this is a PaymentMethodRef object; here the NGSI-LD id of the referenced PaymentMethod entity (urn:ngsi-ld:PaymentMethod:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/paymentMethod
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
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/relatedParty
    remainingAmount:
      type: object
      description: A base / value business entity used to represent money
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/remainingAmount
      properties:
        unit:
          type: string
          description: Currency (ISO4217 norm uses 3 letters to define the currency)
        value:
          type: number
          format: float
          description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
    runType:
      enum:
      - onCycle
      - offCycle
      type: string
      description: 'Recommended Enumeration Type (not formal forced in standard): Valid values for the runType of a bill. The bill could be produced in a regular bill cycle ''onCycle''. Otherwise the bill is produced on a request (e.g. customer request). This could be indicated by ''offCycle'''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/runType
    taxExcludedAmount:
      type: object
      description: A base / value business entity used to represent money
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/taxExcludedAmount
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
      description: A base / value business entity used to represent money
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/taxIncludedAmount
      properties:
        unit:
          type: string
          description: Currency (ISO4217 norm uses 3 letters to define the currency)
        value:
          type: number
          format: float
          description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
    taxItem:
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
        - taxAmount:
            type: object
            description: A base / value business entity used to represent money
            properties:
              unit:
                type: string
                description: Currency (ISO4217 norm uses 3 letters to define the currency)
              value:
                type: number
                format: float
                description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
          taxCategory:
            type: string
            description: Tax category
          taxRate:
            type: number
            format: float
            description: Applied rate of the tax
      description: A tax item is created for each tax rate and tax type used in the bill.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/taxItem
    state:
      enum:
      - new
      - onHold
      - validated
      - sent
      - settled
      - partiallyPaid
      type: string
      description: 'Recommended Enumeration Type (not formal forced in standard): Valid values for the lifecycle state of the bill: new = ''bill is ready to validate or to sent'', validated = ''bill is checked (manual / automatic)'', sent = ''bill is sent with the channel defined in the billingaccount'', settled = ''bill is payed'', partiallySettled = ''bill is partially payed'', onHold = ''bill will not be in further processing until open issues connected to the bill are solved'''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/CustomerBill/properties/state
  type: object
  description: The customer bill. Can be a regular recurring bill or an extra bill on demand by the customer or the csp. (TM Forum TMF678 CustomerBill 5.0.0, OpenAPI component CustomerBill; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CustomerBill/schema.json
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

#### CustomerBill NGSI-v2 key-values Example

Here is an example of a CustomerBill in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CustomerBill:CB-123",
  "type": "CustomerBill",
  "tmfId": "CB-123",
  "billingAccount": "urn:ngsi-ld:BillingAccount:A0815",
  "taxIncludedAmount": {
    "unit": "EUR",
    "value": 50
  },
  "tmfType": "CustomerBill",
  "source": "Adapted from the example payload 'CustomerBill_retrieve_example_response' of the TMF678 CustomerBill 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### CustomerBill NGSI-v2 normalized Example

Here is an example of a CustomerBill in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CustomerBill:CB-123",
  "type": "CustomerBill",
  "tmfId": {
    "type": "Text",
    "value": "CB-123"
  },
  "billingAccount": {
    "type": "URL",
    "value": "urn:ngsi-ld:BillingAccount:A0815"
  },
  "taxIncludedAmount": {
    "type": "StructuredValue",
    "value": {
      "unit": "EUR",
      "value": 50
    }
  },
  "tmfType": {
    "type": "Text",
    "value": "CustomerBill"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'CustomerBill_retrieve_example_response' of the TMF678 CustomerBill 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### CustomerBill NGSI-LD key-values Example

Here is an example of a CustomerBill in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CustomerBill:CB-123",
  "type": "CustomerBill",
  "tmfId": "CB-123",
  "billingAccount": "urn:ngsi-ld:BillingAccount:A0815",
  "taxIncludedAmount": {
    "unit": "EUR",
    "value": 50
  },
  "tmfType": "CustomerBill",
  "source": "Adapted from the example payload 'CustomerBill_retrieve_example_response' of the TMF678 CustomerBill 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CustomerBill/context.jsonld"
  ]
}
```

</details>

#### CustomerBill NGSI-LD normalized Example

Here is an example of a CustomerBill in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CustomerBill:CB-123",
  "type": "CustomerBill",
  "tmfId": {
    "type": "Property",
    "value": "CB-123"
  },
  "billingAccount": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:BillingAccount:A0815"
  },
  "taxIncludedAmount": {
    "type": "Property",
    "value": {
      "unit": "EUR",
      "value": 50
    }
  },
  "tmfType": {
    "type": "Property",
    "value": "CustomerBill"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'CustomerBill_retrieve_example_response' of the TMF678 CustomerBill 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CustomerBill/context.jsonld"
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

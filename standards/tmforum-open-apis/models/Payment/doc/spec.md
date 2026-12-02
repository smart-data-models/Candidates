<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Payment
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The Payment resource represents a performed payment. It contains both information about the payment and the payment method used to perform it. (TM Forum TMF676 Payment 4.0.0, Swagger definition Payment; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Payment:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Payment'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Payment:&lt;tmfId&gt;. Unique identifier of Payment. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/id](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/id)
- `href[string]`: Hypertext Reference of the Payment. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/href](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/href)
- `authorizationCode[string]`: Authorization code retrieved from an external payment gateway that could be used for conciliation. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/authorizationCode](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/authorizationCode)
- `correlatorId[string]`: Unique identifier in the client for the payment in case it is needed to correlate. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/correlatorId](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/correlatorId)
- `description[string]`: Text describing the contents of the payment. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/description](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/description)
- `name[string]`: Screen name of the payment. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/name](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/name)
- `paymentDate[date-time]`: Date when the payment was performed. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/paymentDate](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/paymentDate)
- `status[string]`: Status of the payment. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/status](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/status)
- `statusDate[date-time]`: Date when the status was recorded. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/statusDate](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/statusDate)
- `account[object]`: Account reference. A account may be a party account or a financial account. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/account](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/account)
  - `id[string]`: Unique identifier of the account
  - `href[string]`: Reference of the account
  - `description[string]`: Detailed description of the account
  - `name[string]`: Name of the account
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `amount[object]`: Amount to be paid (net of taxes). Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/amount](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/amount)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A positive floating point number
- `channel[object]`: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/channel](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/channel)
  - `id[string]`: Unique identifier of a related entity.
  - `href[string]`: Reference of the related entity.
  - `name[string]`: Name of the channel.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `payer[object]`: Related Entity reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/payer](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/payer)
  - `id[string]`: Unique identifier of a related entity.
  - `href[string]`: Reference of the related entity.
  - `name[string]`: Name of the related entity.
  - `role[string]`: Role played by the related party
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `paymentItem[array]`: The paymentItem is the result of lettering process. It enables to assign automatically or manually part of incoming payment amount to a bill. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/paymentItem](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/paymentItem)
- `paymentMethod[uri]`: link to the resource that holds information about the payment mean used to complete the operation. In TMF this is a PaymentMethodRefOrValue object; here the NGSI-LD id of the referenced PaymentMethod entity (urn:ngsi-ld:PaymentMethod:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/paymentMethod](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/paymentMethod)
- `taxAmount[object]`: Tax applied. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/taxAmount](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/taxAmount)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A positive floating point number
- `totalAmount[object]`: Amount to be paid (including taxes). Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/totalAmount](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/totalAmount)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A positive floating point number
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/@baseType](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/@schemaLocation](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Payment' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/@type](https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `account`
- `id`
- `paymentMethod`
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
Payment:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Payment:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Payment
      description: NGSI-LD Entity type. It must be equal to 'Payment'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Payment:<tmfId>. Unique identifier of Payment
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/id
    href:
      type: string
      description: Hypertext Reference of the Payment
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/href
    authorizationCode:
      type: string
      description: Authorization code retrieved from an external payment gateway that could be used for conciliation
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/authorizationCode
    correlatorId:
      type: string
      description: Unique identifier in the client for the payment in case it is needed to correlate
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/correlatorId
    description:
      type: string
      description: Text describing the contents of the payment
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/description
    name:
      type: string
      description: Screen name of the payment
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/name
    paymentDate:
      type: string
      format: date-time
      description: Date when the payment was performed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/paymentDate
    status:
      type: string
      description: Status of the payment
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/status
    statusDate:
      type: string
      format: date-time
      description: Date when the status was recorded
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/statusDate
    account:
      type: object
      description: Account reference. A account may be a party account or a financial account.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/account
      properties:
        id:
          type: string
          description: Unique identifier of the account
        href:
          type: string
          description: Reference of the account
        description:
          type: string
          description: Detailed description of the account
        name:
          type: string
          description: Name of the account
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
    amount:
      type: object
      description: Amount to be paid (net of taxes)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/amount
      properties:
        unit:
          type: string
          description: Currency (ISO4217 norm uses 3 letters to define the currency)
        value:
          type: number
          format: float
          description: A positive floating point number
    channel:
      type: object
      description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/channel
      properties:
        id:
          type: string
          description: Unique identifier of a related entity.
        href:
          type: string
          description: Reference of the related entity.
        name:
          type: string
          description: Name of the channel.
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
    payer:
      type: object
      description: Related Entity reference. A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/payer
      required:
      - '@referredType'
      - id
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
    paymentItem:
      type: array
      items:
        type: object
        description: The paymentItem is the result of lettering process. It enables to assign automatically or manually part of incoming payment amount to a bill
        required:
        - item
        properties:
          id:
            type: string
            description: Unique identifier of the payment Item
          amount:
            type: object
            description: Amount to be paid (net of taxes)
            properties:
              unit:
                type: string
                description: Currency (ISO4217 norm uses 3 letters to define the currency)
              value:
                type: number
                format: float
                description: A positive floating point number
          item:
            type: object
            description: Entity reference schema to be use for all entityRef class.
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
          taxAmount:
            type: object
            description: Tax applied
            properties:
              unit:
                type: string
                description: Currency (ISO4217 norm uses 3 letters to define the currency)
              value:
                type: number
                format: float
                description: A positive floating point number
          totalAmount:
            type: object
            description: Amount to be paid (including taxes)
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
      description: The paymentItem is the result of lettering process. It enables to assign automatically or manually part of incoming payment amount to a bill
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/paymentItem
    paymentMethod:
      type: string
      format: uri
      description: link to the resource that holds information about the payment mean used to complete the operation. In TMF this is a PaymentMethodRefOrValue object; here the NGSI-LD id of the referenced PaymentMethod entity (urn:ngsi-ld:PaymentMethod:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/paymentMethod
    taxAmount:
      type: object
      description: Tax applied
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/taxAmount
      properties:
        unit:
          type: string
          description: Currency (ISO4217 norm uses 3 letters to define the currency)
        value:
          type: number
          format: float
          description: A positive floating point number
    totalAmount:
      type: object
      description: Amount to be paid (including taxes)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/totalAmount
      properties:
        unit:
          type: string
          description: Currency (ISO4217 norm uses 3 letters to define the currency)
        value:
          type: number
          format: float
          description: A positive floating point number
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Payment'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF676_PaymentManagement/blob/v4.0.0/TMF676-Payment-v4.0.0.swagger.json#/definitions/Payment/properties/@type
  type: object
  description: The Payment resource represents a performed payment. It contains both information about the payment and the payment method used to perform it. (TM Forum TMF676 Payment 4.0.0, Swagger definition Payment; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - account
  - paymentMethod
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Payment/schema.json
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

#### Payment NGSI-v2 key-values Example

Here is an example of a Payment in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Payment:c453a4b8-0000-4000-8000-e8d98e82f35b",
  "type": "Payment",
  "tmfId": "c453a4b8-0000-4000-8000-e8d98e82f35b",
  "tmfType": "Payment",
  "authorizationCode": "example authorizationCode",
  "correlatorId": "example correlatorId",
  "description": "Illustrative Payment (synthetic example generated from the TMF676 schema).",
  "name": "Example Payment",
  "paymentDate": "2026-01-15T10:00:00Z",
  "status": "example status",
  "statusDate": "2026-01-15T10:00:00Z",
  "account": {
    "id": "1",
    "name": "example name",
    "@referredType": "Organization",
    "@type": "AccountRef"
  },
  "paymentMethod": "urn:ngsi-ld:PaymentMethod:da8da156-0000-4000-8000-9e6bef3249a7",
  "source": "Synthetic example generated from the TMF676 Payment 4.0.0 Swagger schema (the specification has no example payload for Payment); values are placeholders, not real data."
}
```

</details>

#### Payment NGSI-v2 normalized Example

Here is an example of a Payment in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Payment:c453a4b8-0000-4000-8000-e8d98e82f35b",
  "type": "Payment",
  "tmfId": {
    "type": "Text",
    "value": "c453a4b8-0000-4000-8000-e8d98e82f35b"
  },
  "tmfType": {
    "type": "Text",
    "value": "Payment"
  },
  "authorizationCode": {
    "type": "Text",
    "value": "example authorizationCode"
  },
  "correlatorId": {
    "type": "Text",
    "value": "example correlatorId"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative Payment (synthetic example generated from the TMF676 schema)."
  },
  "name": {
    "type": "Text",
    "value": "Example Payment"
  },
  "paymentDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "status": {
    "type": "Text",
    "value": "example status"
  },
  "statusDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "account": {
    "type": "StructuredValue",
    "value": {
      "id": "1",
      "name": "example name",
      "@referredType": "Organization",
      "@type": "AccountRef"
    }
  },
  "paymentMethod": {
    "type": "URL",
    "value": "urn:ngsi-ld:PaymentMethod:da8da156-0000-4000-8000-9e6bef3249a7"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF676 Payment 4.0.0 Swagger schema (the specification has no example payload for Payment); values are placeholders, not real data."
  }
}
```

</details>

#### Payment NGSI-LD key-values Example

Here is an example of a Payment in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Payment:c453a4b8-0000-4000-8000-e8d98e82f35b",
  "type": "Payment",
  "tmfId": "c453a4b8-0000-4000-8000-e8d98e82f35b",
  "tmfType": "Payment",
  "authorizationCode": "example authorizationCode",
  "correlatorId": "example correlatorId",
  "description": "Illustrative Payment (synthetic example generated from the TMF676 schema).",
  "name": "Example Payment",
  "paymentDate": "2026-01-15T10:00:00Z",
  "status": "example status",
  "statusDate": "2026-01-15T10:00:00Z",
  "account": {
    "id": "1",
    "name": "example name",
    "@referredType": "Organization",
    "@type": "AccountRef"
  },
  "paymentMethod": "urn:ngsi-ld:PaymentMethod:da8da156-0000-4000-8000-9e6bef3249a7",
  "source": "Synthetic example generated from the TMF676 Payment 4.0.0 Swagger schema (the specification has no example payload for Payment); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Payment/context.jsonld"
  ]
}
```

</details>

#### Payment NGSI-LD normalized Example

Here is an example of a Payment in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Payment:c453a4b8-0000-4000-8000-e8d98e82f35b",
  "type": "Payment",
  "tmfId": {
    "type": "Property",
    "value": "c453a4b8-0000-4000-8000-e8d98e82f35b"
  },
  "tmfType": {
    "type": "Property",
    "value": "Payment"
  },
  "authorizationCode": {
    "type": "Property",
    "value": "example authorizationCode"
  },
  "correlatorId": {
    "type": "Property",
    "value": "example correlatorId"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative Payment (synthetic example generated from the TMF676 schema)."
  },
  "name": {
    "type": "Property",
    "value": "Example Payment"
  },
  "paymentDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "status": {
    "type": "Property",
    "value": "example status"
  },
  "statusDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "account": {
    "type": "Property",
    "value": {
      "id": "1",
      "name": "example name",
      "@referredType": "Organization",
      "@type": "AccountRef"
    }
  },
  "paymentMethod": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PaymentMethod:da8da156-0000-4000-8000-9e6bef3249a7"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF676 Payment 4.0.0 Swagger schema (the specification has no example payload for Payment); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Payment/context.jsonld"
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

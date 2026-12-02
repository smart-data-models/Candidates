<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AppliedCustomerBillingRate
==================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A customer bill displays applied billing rates created before or during the billing process. (TM Forum TMF678 CustomerBill 5.0.0, OpenAPI component AppliedCustomerBillingRate; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:AppliedCustomerBillingRate:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AppliedCustomerBillingRate'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'AppliedCustomerBillingRate' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AppliedCustomerBillingRate:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `appliedTax[array]`: The applied billing tax rate represents taxes applied billing rate it refers to. It is calculated during the billing process. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/appliedTax](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/appliedTax)
- `bill[uri]`: Bill reference. In TMF this is a CustomerBillRef object; here the NGSI-LD id of the referenced CustomerBill entity (urn:ngsi-ld:CustomerBill:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/bill](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/bill)
- `date[date-time]`: Creation date of the applied billing rate. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/date](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/date)
- `description[string]`: Additional data to be displayed on the bill for this customer applied billing rate. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/description](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/description)
- `isBilled[boolean]`: Indicates if this applied billing rate has been presented on a bill or not. If isBilled = true then bill should be provided, if false then billingAccount should be provided. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/isBilled](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/isBilled)
- `name[string]`: Name of the customer applied billing rate. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/name](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/name)
- `periodCoverage[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/periodCoverage](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/periodCoverage)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `taxExcludedAmount[object]`: A base / value business entity used to represent money. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/taxExcludedAmount](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/taxExcludedAmount)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
- `taxIncludedAmount[object]`: A base / value business entity used to represent money. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/taxIncludedAmount](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/taxIncludedAmount)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
- `appliedBillingRateType[string]`: Type of the applied billing rate : appliedBillingCharge (any kind of charge except taxation charges : recurringCharge, oneTimeCharge, usageCharge), appliedBillingCredit (any kind of credit : rebate or productAlteration) or appliedPenaltyCharge (penalty charges such as late fees, payment rejection fees,...). Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/appliedBillingRateType](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/appliedBillingRateType)
- `billingAccount[uri]`: BillingAccount reference. A BillingAccount is a detailed description of a bill structure. In TMF this is a BillingAccountRef object; here the NGSI-LD id of the referenced BillingAccount entity (urn:ngsi-ld:BillingAccount:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/billingAccount](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/billingAccount)
- `product[uri]`: A Product reference. In TMF this is a ProductRef object; here the NGSI-LD id of the referenced Product entity (urn:ngsi-ld:Product:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/product](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/product)
- `characteristic[array]`: Describes a given characteristic of an object or entity through a name/value pair. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/characteristic](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/characteristic)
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
AppliedCustomerBillingRate:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:AppliedCustomerBillingRate:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - AppliedCustomerBillingRate
      description: NGSI-LD Entity type. It must be equal to 'AppliedCustomerBillingRate'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''AppliedCustomerBillingRate'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AppliedCustomerBillingRate:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    appliedTax:
      type: array
      items:
        allOf:
        - type: object
          description: Base entity schema for use in TMForum Open-APIs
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
            description: A categorization of the tax rate
          taxRate:
            type: number
            format: float
            description: Applied rate
      description: The applied billing tax rate represents taxes applied billing rate it refers to. It is calculated during the billing process.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/appliedTax
    bill:
      type: string
      format: uri
      description: Bill reference. In TMF this is a CustomerBillRef object; here the NGSI-LD id of the referenced CustomerBill entity (urn:ngsi-ld:CustomerBill:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/bill
    date:
      type: string
      format: date-time
      description: Creation date of the applied billing rate
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/date
    description:
      type: string
      description: Additional data to be displayed on the bill for this customer applied billing rate
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/description
    isBilled:
      type: boolean
      description: Indicates if this applied billing rate has been presented on a bill or not. If isBilled = true then bill should be provided, if false then billingAccount should be provided
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/isBilled
    name:
      type: string
      description: Name of the customer applied billing rate
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/name
    periodCoverage:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/periodCoverage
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
    taxExcludedAmount:
      type: object
      description: A base / value business entity used to represent money
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/taxExcludedAmount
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
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/taxIncludedAmount
      properties:
        unit:
          type: string
          description: Currency (ISO4217 norm uses 3 letters to define the currency)
        value:
          type: number
          format: float
          description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
    appliedBillingRateType:
      type: string
      description: 'Type of the applied billing rate : appliedBillingCharge (any kind of charge except taxation charges : recurringCharge, oneTimeCharge, usageCharge), appliedBillingCredit (any kind of credit : rebate or productAlteration) or appliedPenaltyCharge (penalty charges such as late fees, payment rejection fees,...)'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/appliedBillingRateType
    billingAccount:
      type: string
      format: uri
      description: BillingAccount reference. A BillingAccount is a detailed description of a bill structure. In TMF this is a BillingAccountRef object; here the NGSI-LD id of the referenced BillingAccount entity (urn:ngsi-ld:BillingAccount:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/billingAccount
    product:
      type: string
      format: uri
      description: A Product reference. In TMF this is a ProductRef object; here the NGSI-LD id of the referenced Product entity (urn:ngsi-ld:Product:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/product
    characteristic:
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
      description: Describes a given characteristic of an object or entity through a name/value pair.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/AppliedCustomerBillingRate/properties/characteristic
  type: object
  description: A customer bill displays applied billing rates created before or during the billing process. (TM Forum TMF678 CustomerBill 5.0.0, OpenAPI component AppliedCustomerBillingRate; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AppliedCustomerBillingRate/schema.json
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

#### AppliedCustomerBillingRate NGSI-v2 key-values Example

Here is an example of a AppliedCustomerBillingRate in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AppliedCustomerBillingRate:ACBR-123",
  "type": "AppliedCustomerBillingRate",
  "tmfId": "ACBR-123",
  "appliedBillingRateType": "monthly",
  "date": "2020-01-19T13:38:18.938Z",
  "isBilled": true,
  "name": "Rental Fee",
  "appliedTax": [
    {
      "taxCategory": "VAT",
      "taxRate": 20,
      "taxAmount": {
        "unit": "EUR",
        "value": 100
      },
      "@type": "AppliedBillingTaxRate"
    }
  ],
  "bill": "urn:ngsi-ld:CustomerBill:B123",
  "billingAccount": "urn:ngsi-ld:BillingAccount:A0815",
  "characteristic": [
    {
      "name": "message",
      "valueType": "string",
      "@type": "StringCharacteristic",
      "value": "Special discount this[ month only"
    }
  ],
  "periodCoverage": {
    "endDateTime": "2019-12-31T23:59:59.999Z",
    "startDateTime": "2019-12-01T00:00:00.000Z"
  },
  "product": "urn:ngsi-ld:Product:P-wfs-123",
  "taxExcludedAmount": {
    "unit": "EUR",
    "value": 40
  },
  "taxIncludedAmount": {
    "unit": "EUR",
    "value": 50
  },
  "tmfType": "AppliedCustomerBillingRate",
  "source": "Adapted from the example payload 'AppliedCustomerBillingRate_retrieve_example_response' of the TMF678 CustomerBill 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### AppliedCustomerBillingRate NGSI-v2 normalized Example

Here is an example of a AppliedCustomerBillingRate in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AppliedCustomerBillingRate:ACBR-123",
  "type": "AppliedCustomerBillingRate",
  "tmfId": {
    "type": "Text",
    "value": "ACBR-123"
  },
  "appliedBillingRateType": {
    "type": "Text",
    "value": "monthly"
  },
  "date": {
    "type": "DateTime",
    "value": "2020-01-19T13:38:18.938Z"
  },
  "isBilled": {
    "type": "Boolean",
    "value": true
  },
  "name": {
    "type": "Text",
    "value": "Rental Fee"
  },
  "appliedTax": {
    "type": "StructuredValue",
    "value": [
      {
        "taxCategory": "VAT",
        "taxRate": 20,
        "taxAmount": {
          "unit": "EUR",
          "value": 100
        },
        "@type": "AppliedBillingTaxRate"
      }
    ]
  },
  "bill": {
    "type": "URL",
    "value": "urn:ngsi-ld:CustomerBill:B123"
  },
  "billingAccount": {
    "type": "URL",
    "value": "urn:ngsi-ld:BillingAccount:A0815"
  },
  "characteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "message",
        "valueType": "string",
        "@type": "StringCharacteristic",
        "value": "Special discount this[ month only"
      }
    ]
  },
  "periodCoverage": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "2019-12-31T23:59:59.999Z",
      "startDateTime": "2019-12-01T00:00:00.000Z"
    }
  },
  "product": {
    "type": "URL",
    "value": "urn:ngsi-ld:Product:P-wfs-123"
  },
  "taxExcludedAmount": {
    "type": "StructuredValue",
    "value": {
      "unit": "EUR",
      "value": 40
    }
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
    "value": "AppliedCustomerBillingRate"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'AppliedCustomerBillingRate_retrieve_example_response' of the TMF678 CustomerBill 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### AppliedCustomerBillingRate NGSI-LD key-values Example

Here is an example of a AppliedCustomerBillingRate in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AppliedCustomerBillingRate:ACBR-123",
  "type": "AppliedCustomerBillingRate",
  "tmfId": "ACBR-123",
  "appliedBillingRateType": "monthly",
  "date": "2020-01-19T13:38:18.938Z",
  "isBilled": true,
  "name": "Rental Fee",
  "appliedTax": [
    {
      "taxCategory": "VAT",
      "taxRate": 20,
      "taxAmount": {
        "unit": "EUR",
        "value": 100
      },
      "@type": "AppliedBillingTaxRate"
    }
  ],
  "bill": "urn:ngsi-ld:CustomerBill:B123",
  "billingAccount": "urn:ngsi-ld:BillingAccount:A0815",
  "characteristic": [
    {
      "name": "message",
      "valueType": "string",
      "@type": "StringCharacteristic",
      "value": "Special discount this[ month only"
    }
  ],
  "periodCoverage": {
    "endDateTime": "2019-12-31T23:59:59.999Z",
    "startDateTime": "2019-12-01T00:00:00.000Z"
  },
  "product": "urn:ngsi-ld:Product:P-wfs-123",
  "taxExcludedAmount": {
    "unit": "EUR",
    "value": 40
  },
  "taxIncludedAmount": {
    "unit": "EUR",
    "value": 50
  },
  "tmfType": "AppliedCustomerBillingRate",
  "source": "Adapted from the example payload 'AppliedCustomerBillingRate_retrieve_example_response' of the TMF678 CustomerBill 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AppliedCustomerBillingRate/context.jsonld"
  ]
}
```

</details>

#### AppliedCustomerBillingRate NGSI-LD normalized Example

Here is an example of a AppliedCustomerBillingRate in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AppliedCustomerBillingRate:ACBR-123",
  "type": "AppliedCustomerBillingRate",
  "tmfId": {
    "type": "Property",
    "value": "ACBR-123"
  },
  "appliedBillingRateType": {
    "type": "Property",
    "value": "monthly"
  },
  "date": {
    "type": "Property",
    "value": "2020-01-19T13:38:18.938Z"
  },
  "isBilled": {
    "type": "Property",
    "value": true
  },
  "name": {
    "type": "Property",
    "value": "Rental Fee"
  },
  "appliedTax": {
    "type": "Property",
    "value": [
      {
        "taxCategory": "VAT",
        "taxRate": 20,
        "taxAmount": {
          "unit": "EUR",
          "value": 100
        },
        "@type": "AppliedBillingTaxRate"
      }
    ]
  },
  "bill": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CustomerBill:B123"
  },
  "billingAccount": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:BillingAccount:A0815"
  },
  "characteristic": {
    "type": "Property",
    "value": [
      {
        "name": "message",
        "valueType": "string",
        "@type": "StringCharacteristic",
        "value": "Special discount this[ month only"
      }
    ]
  },
  "periodCoverage": {
    "type": "Property",
    "value": {
      "endDateTime": "2019-12-31T23:59:59.999Z",
      "startDateTime": "2019-12-01T00:00:00.000Z"
    }
  },
  "product": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Product:P-wfs-123"
  },
  "taxExcludedAmount": {
    "type": "Property",
    "value": {
      "unit": "EUR",
      "value": 40
    }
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
    "value": "AppliedCustomerBillingRate"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'AppliedCustomerBillingRate_retrieve_example_response' of the TMF678 CustomerBill 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AppliedCustomerBillingRate/context.jsonld"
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

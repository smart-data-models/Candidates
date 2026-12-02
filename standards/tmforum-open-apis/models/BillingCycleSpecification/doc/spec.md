<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: BillingCycleSpecification
=================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A detailed description of when to initiate a billing cycle and the various sub steps of a billing cycle. (TM Forum TMF666 Account Management 5.0.0, OpenAPI component BillingCycleSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:BillingCycleSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'BillingCycleSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'BillingCycleSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:BillingCycleSpecification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: A short descriptive name. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/name](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/name)
- `billingDateShift[integer]`: An offset of a billing/settlement date. The offset is expressed as number of days with regard to the start of the billing/settlement period. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/billingDateShift](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/billingDateShift)
- `billingPeriod[string]`: A billing time period. It can be recurring, for example: week, month, quarter of year, year. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/billingPeriod](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/billingPeriod)
- `chargeDateOffset[integer]`: An offset of a date through which charges previously received by the billing system will appear on the bill. The offset is expressed as number of days with regard to the start of the BillingPeriod. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/chargeDateOffset](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/chargeDateOffset)
- `creditDateOffset[integer]`: An offset of a date through which credits previously received by the billing system will appear on the bill. The offset is expressed as number of days with regard to the start of the BillingPeriod. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/creditDateOffset](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/creditDateOffset)
- `description[string]`: An explanation regarding this billing cycle specification. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/description](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/description)
- `frequency[string]`: Frequency of the billing cycle (monthly for instance). Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/frequency](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/frequency)
- `mailingDateOffset[integer]`: An offset of a customer bill mailing date. The offset is expressed as number of days with regard to the start of the BillingPeriod. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/mailingDateOffset](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/mailingDateOffset)
- `paymentDueDateOffset[integer]`: An offset of a payment due date. The offset is expressed as number of days with regard to the start of the BillingPeriod. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/paymentDueDateOffset](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/paymentDueDateOffset)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/validFor](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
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
BillingCycleSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:BillingCycleSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - BillingCycleSpecification
      description: NGSI-LD Entity type. It must be equal to 'BillingCycleSpecification'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''BillingCycleSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:BillingCycleSpecification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      description: A short descriptive name
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/name
    billingDateShift:
      type: integer
      description: An offset of a billing/settlement date. The offset is expressed as number of days with regard to the start of the billing/settlement period.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/billingDateShift
    billingPeriod:
      type: string
      description: 'A billing time period. It can be recurring, for example: week, month, quarter of year, year .'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/billingPeriod
    chargeDateOffset:
      type: integer
      description: An offset of a date through which charges previously received by the billing system will appear on the bill. The offset is expressed as number of days with regard to the start of the BillingPeriod.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/chargeDateOffset
    creditDateOffset:
      type: integer
      description: An offset of a date through which credits previously received by the billing system will appear on the bill. The offset is expressed as number of days with regard to the start of the BillingPeriod.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/creditDateOffset
    description:
      type: string
      description: An explanation regarding this billing cycle specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/description
    frequency:
      type: string
      description: Frequency of the billing cycle (monthly for instance)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/frequency
    mailingDateOffset:
      type: integer
      description: An offset of a customer bill mailing date. The offset is expressed as number of days with regard to the start of the BillingPeriod.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/mailingDateOffset
    paymentDueDateOffset:
      type: integer
      description: An offset of a payment due date. The offset is expressed as number of days with regard to the start of the BillingPeriod.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/paymentDueDateOffset
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingCycleSpecification/properties/validFor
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
  type: object
  description: A detailed description of when to initiate a billing cycle and the various sub steps of a billing cycle. (TM Forum TMF666 Account Management 5.0.0, OpenAPI component BillingCycleSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BillingCycleSpecification/schema.json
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

#### BillingCycleSpecification NGSI-v2 key-values Example

Here is an example of a BillingCycleSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillingCycleSpecification:4556",
  "type": "BillingCycleSpecification",
  "tmfType": "BillCycleSpecification",
  "billingDateShift": 20,
  "billingPeriod": "monthly",
  "chargeDateOffset": 10,
  "creditDateOffset": 15,
  "description": "This billing cycle specification describes the cycle for 20th of the month.",
  "frequency": "monthly",
  "tmfId": "4556",
  "mailingDateOffset": 25,
  "name": "Monthly billing",
  "paymentDueDateOffset": 30,
  "validFor": {
    "startDateTime": "2018-06-10T00:00:00.000Z",
    "endDateTime": "2025-01-10T00:00:00.000Z"
  },
  "source": "Adapted from the example payload 'BillingCycleSpecification_retrieve_example_response' of the TMF666 Account Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### BillingCycleSpecification NGSI-v2 normalized Example

Here is an example of a BillingCycleSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillingCycleSpecification:4556",
  "type": "BillingCycleSpecification",
  "tmfType": {
    "type": "Text",
    "value": "BillCycleSpecification"
  },
  "billingDateShift": {
    "type": "Number",
    "value": 20
  },
  "billingPeriod": {
    "type": "Text",
    "value": "monthly"
  },
  "chargeDateOffset": {
    "type": "Number",
    "value": 10
  },
  "creditDateOffset": {
    "type": "Number",
    "value": 15
  },
  "description": {
    "type": "Text",
    "value": "This billing cycle specification describes the cycle for 20th of the month."
  },
  "frequency": {
    "type": "Text",
    "value": "monthly"
  },
  "tmfId": {
    "type": "Text",
    "value": "4556"
  },
  "mailingDateOffset": {
    "type": "Number",
    "value": 25
  },
  "name": {
    "type": "Text",
    "value": "Monthly billing"
  },
  "paymentDueDateOffset": {
    "type": "Number",
    "value": 30
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2018-06-10T00:00:00.000Z",
      "endDateTime": "2025-01-10T00:00:00.000Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'BillingCycleSpecification_retrieve_example_response' of the TMF666 Account Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### BillingCycleSpecification NGSI-LD key-values Example

Here is an example of a BillingCycleSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillingCycleSpecification:4556",
  "type": "BillingCycleSpecification",
  "tmfType": "BillCycleSpecification",
  "billingDateShift": 20,
  "billingPeriod": "monthly",
  "chargeDateOffset": 10,
  "creditDateOffset": 15,
  "description": "This billing cycle specification describes the cycle for 20th of the month.",
  "frequency": "monthly",
  "tmfId": "4556",
  "mailingDateOffset": 25,
  "name": "Monthly billing",
  "paymentDueDateOffset": 30,
  "validFor": {
    "startDateTime": "2018-06-10T00:00:00.000Z",
    "endDateTime": "2025-01-10T00:00:00.000Z"
  },
  "source": "Adapted from the example payload 'BillingCycleSpecification_retrieve_example_response' of the TMF666 Account Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BillingCycleSpecification/context.jsonld"
  ]
}
```

</details>

#### BillingCycleSpecification NGSI-LD normalized Example

Here is an example of a BillingCycleSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillingCycleSpecification:4556",
  "type": "BillingCycleSpecification",
  "tmfType": {
    "type": "Property",
    "value": "BillCycleSpecification"
  },
  "billingDateShift": {
    "type": "Property",
    "value": 20
  },
  "billingPeriod": {
    "type": "Property",
    "value": "monthly"
  },
  "chargeDateOffset": {
    "type": "Property",
    "value": 10
  },
  "creditDateOffset": {
    "type": "Property",
    "value": 15
  },
  "description": {
    "type": "Property",
    "value": "This billing cycle specification describes the cycle for 20th of the month."
  },
  "frequency": {
    "type": "Property",
    "value": "monthly"
  },
  "tmfId": {
    "type": "Property",
    "value": "4556"
  },
  "mailingDateOffset": {
    "type": "Property",
    "value": 25
  },
  "name": {
    "type": "Property",
    "value": "Monthly billing"
  },
  "paymentDueDateOffset": {
    "type": "Property",
    "value": 30
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2018-06-10T00:00:00.000Z",
      "endDateTime": "2025-01-10T00:00:00.000Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'BillingCycleSpecification_retrieve_example_response' of the TMF666 Account Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BillingCycleSpecification/context.jsonld"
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

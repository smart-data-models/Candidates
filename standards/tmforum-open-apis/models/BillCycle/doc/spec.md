<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: BillCycle
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A detailed description of a billing cycle and the various sub steps of a billing cycle. (TM Forum TMF678 CustomerBill 5.0.0, OpenAPI component BillCycle; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:BillCycle:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'BillCycle'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'BillCycle' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:BillCycle:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `billingDate[date-time]`: The billing/settlement date. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/billingDate](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/billingDate)
- `billingPeriod[string]`: A billing time period. It is e.g. the concrete expressed month. Example: 'March'. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/billingPeriod](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/billingPeriod)
- `chargeDate[date-time]`: Date through when a payment method (e.g. credit card,...) will be activated. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/chargeDate](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/chargeDate)
- `creditDate[date-time]`: Date through which credits previously received by the billing system are displeyed on the bill. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/creditDate](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/creditDate)
- `description[string]`: An explanation regarding this billing cycle. If necessary. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/description](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/description)
- `mailingDate[date-time]`: Customer bill mailing date. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/mailingDate](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/mailingDate)
- `name[string]`: A short descriptive name of the actual billing cycle. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/name](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/name)
- `paymentDueDate[date-time]`: Date, when the payment is due. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/paymentDueDate](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/paymentDueDate)
- `BillCycleSpecification[*]`: Refers an BillCycleSpecification. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/BillCycleSpecification](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/BillCycleSpecification)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/validFor](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/validFor)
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
BillCycle:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:BillCycle:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - BillCycle
      description: NGSI-LD Entity type. It must be equal to 'BillCycle'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''BillCycle'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:BillCycle:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    billingDate:
      type: string
      format: date-time
      description: The billing/settlement date.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/billingDate
    billingPeriod:
      type: string
      description: 'A billing time period. It is e.g. the concrete expressed month. Example: ''March''.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/billingPeriod
    chargeDate:
      type: string
      format: date-time
      description: Date through when a payment method (e.g. credit card,...) will be activated.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/chargeDate
    creditDate:
      type: string
      format: date-time
      description: Date through which credits previously received by the billing system are displeyed on the bill.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/creditDate
    description:
      type: string
      description: An explanation regarding this billing cycle. If necessary.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/description
    mailingDate:
      type: string
      format: date-time
      description: Customer bill mailing date.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/mailingDate
    name:
      type: string
      description: A short descriptive name of the actual billing cycle
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/name
    paymentDueDate:
      type: string
      format: date-time
      description: Date, when the payment is due.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/paymentDueDate
    BillCycleSpecification:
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
      - description:
          type: string
          description: An explanatory text regarding the BillCycleSpecification
      description: Refers an BillCycleSpecification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/BillCycleSpecification
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF678_CustomerBill/blob/v5.0.0/TMF678-CustomerBill-v5.0.0.oas.yaml#/components/schemas/BillCycle/properties/validFor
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
  description: A detailed description of a billing cycle and the various sub steps of a billing cycle. (TM Forum TMF678 CustomerBill 5.0.0, OpenAPI component BillCycle; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BillCycle/schema.json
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

#### BillCycle NGSI-v2 key-values Example

Here is an example of a BillCycle in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillCycle:BC-1234",
  "type": "BillCycle",
  "tmfId": "BC-1234",
  "name": "december regular bill run",
  "description": "regular bill run",
  "billingDate": "2020-01-22T12:00:56.982Z",
  "billingPeriod": "2019-12",
  "chargeDate": "2020-01-27T00:00:00.000Z",
  "creditDate": "2020-01-31T23:59:59.999Z",
  "mailingDate": "2020-01-23T00:00:00.000Z",
  "paymentDueDate": "2020-02-03T23:59:59.999Z",
  "validFor": {
    "endDateTime": "2020-01-00T00:00:00.000Z",
    "startDateTime": "2020-12-31T23:59:59.999Z"
  },
  "tmfType": "BillCycle",
  "source": "Adapted from the example payload 'BillCycle_retrieve_example_response' of the TMF678 CustomerBill 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### BillCycle NGSI-v2 normalized Example

Here is an example of a BillCycle in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillCycle:BC-1234",
  "type": "BillCycle",
  "tmfId": {
    "type": "Text",
    "value": "BC-1234"
  },
  "name": {
    "type": "Text",
    "value": "december regular bill run"
  },
  "description": {
    "type": "Text",
    "value": "regular bill run"
  },
  "billingDate": {
    "type": "DateTime",
    "value": "2020-01-22T12:00:56.982Z"
  },
  "billingPeriod": {
    "type": "Text",
    "value": "2019-12"
  },
  "chargeDate": {
    "type": "DateTime",
    "value": "2020-01-27T00:00:00.000Z"
  },
  "creditDate": {
    "type": "DateTime",
    "value": "2020-01-31T23:59:59.999Z"
  },
  "mailingDate": {
    "type": "DateTime",
    "value": "2020-01-23T00:00:00.000Z"
  },
  "paymentDueDate": {
    "type": "DateTime",
    "value": "2020-02-03T23:59:59.999Z"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "2020-01-00T00:00:00.000Z",
      "startDateTime": "2020-12-31T23:59:59.999Z"
    }
  },
  "tmfType": {
    "type": "Text",
    "value": "BillCycle"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'BillCycle_retrieve_example_response' of the TMF678 CustomerBill 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### BillCycle NGSI-LD key-values Example

Here is an example of a BillCycle in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillCycle:BC-1234",
  "type": "BillCycle",
  "tmfId": "BC-1234",
  "name": "december regular bill run",
  "description": "regular bill run",
  "billingDate": "2020-01-22T12:00:56.982Z",
  "billingPeriod": "2019-12",
  "chargeDate": "2020-01-27T00:00:00.000Z",
  "creditDate": "2020-01-31T23:59:59.999Z",
  "mailingDate": "2020-01-23T00:00:00.000Z",
  "paymentDueDate": "2020-02-03T23:59:59.999Z",
  "validFor": {
    "endDateTime": "2020-01-00T00:00:00.000Z",
    "startDateTime": "2020-12-31T23:59:59.999Z"
  },
  "tmfType": "BillCycle",
  "source": "Adapted from the example payload 'BillCycle_retrieve_example_response' of the TMF678 CustomerBill 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BillCycle/context.jsonld"
  ]
}
```

</details>

#### BillCycle NGSI-LD normalized Example

Here is an example of a BillCycle in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillCycle:BC-1234",
  "type": "BillCycle",
  "tmfId": {
    "type": "Property",
    "value": "BC-1234"
  },
  "name": {
    "type": "Property",
    "value": "december regular bill run"
  },
  "description": {
    "type": "Property",
    "value": "regular bill run"
  },
  "billingDate": {
    "type": "Property",
    "value": "2020-01-22T12:00:56.982Z"
  },
  "billingPeriod": {
    "type": "Property",
    "value": "2019-12"
  },
  "chargeDate": {
    "type": "Property",
    "value": "2020-01-27T00:00:00.000Z"
  },
  "creditDate": {
    "type": "Property",
    "value": "2020-01-31T23:59:59.999Z"
  },
  "mailingDate": {
    "type": "Property",
    "value": "2020-01-23T00:00:00.000Z"
  },
  "paymentDueDate": {
    "type": "Property",
    "value": "2020-02-03T23:59:59.999Z"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "2020-01-00T00:00:00.000Z",
      "startDateTime": "2020-12-31T23:59:59.999Z"
    }
  },
  "tmfType": {
    "type": "Property",
    "value": "BillCycle"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'BillCycle_retrieve_example_response' of the TMF678 CustomerBill 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BillCycle/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PaymentMethod
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Defines a specific method of payment (e.g. direct debit with all details associated) (TM Forum TMF670 Payment Method 4.0.0, Swagger definition PaymentMethod; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PaymentMethod:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PaymentMethod'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PaymentMethod:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/Entity/properties/id](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/Entity/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/Entity/properties/href](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/Entity/properties/href)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/Entity/properties/@baseType](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/Entity/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/Entity/properties/@schemaLocation](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/Entity/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PaymentMethod' or a sub-class / extension name. Type of payment method (e.g.: bank card, cash, voucher…). The details field type depends on the value assigned to this one. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/@type](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/@type)
- `name[string]`: Friendly name assigned to the payment method. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/name](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/name)
- `description[string]`: Text description of the contents of the payment method. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/description](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/description)
- `isPreferred[boolean]`: If the method is the preferred one by the owner. Typically used when querying for the payment methods of a specific customer or account. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/isPreferred](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/isPreferred)
- `authorizationCode[string]`: Review: Authorization code provided by a financial institution. Typically this would be populated for recurring payments using the method, as payments have an authorization code of their own. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/authorizationCode](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/authorizationCode)
- `status[string]`: Status of the payment method. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/status](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/status)
- `statusDate[date-time]`: The last time the payment method status changed. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/statusDate](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/statusDate)
- `statusReason[string]`: The reason for the last status change. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/statusReason](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/statusReason)
- `validFor[object]`: Date interval in which the payment method is valid. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/validFor](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
- `relatedParty[object]`: Reference to the customer or party that owns that payment method or can use it. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/relatedParty](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/relatedParty)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `name[string]`: Name of the related entity.
  - `role[string]`: Role played by the related party
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `relatedPlace[object]`: Reference to a place for billing or delivery address, if different to that of the related party. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/relatedPlace](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/relatedPlace)
  - `id[string]`: Unique identifier of the place
  - `href[string]`: Unique reference of the place
  - `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
  - `role[string]`: Role of the place, such as: [home delivery], [shop retrieval])
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `account[array]`: Reference to the accounts that are linked to the payment method. May be a party account or a financial account. Model: [https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/account](https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/account)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `name`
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
PaymentMethod:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PaymentMethod:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PaymentMethod
      description: NGSI-LD Entity type. It must be equal to 'PaymentMethod'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PaymentMethod:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/Entity/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/Entity/properties/href
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/Entity/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/Entity/properties/@schemaLocation
    tmfType:
      type: string
      enum:
      - cash
      - digitalWallet
      - tokenizedCard
      - bankAccountTransfer
      - bankAccountDebit
      - bankCard
      - voucher
      - check
      - bucketPaymentMethod
      - accountPaymentMethod
      - loyaltyPaymentMethod
      - directDebit
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PaymentMethod'' or a sub-class / extension name. Type of payment method (e.g.: bank card, cash, voucher…). The details field type depends on the value assigned to this one.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/@type
    name:
      type: string
      description: Friendly name assigned to the payment method
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/name
    description:
      type: string
      description: Text description of the contents of the payment method
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/description
    isPreferred:
      type: boolean
      description: If the method is the preferred one by the owner. Typically used when querying for the payment methods of a specific customer or account
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/isPreferred
    authorizationCode:
      type: string
      description: 'Review: Authorization code provided by a financial institution. Typically this would be populated for recurring payments using the method, as payments have an authorization code of their own.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/authorizationCode
    status:
      type: string
      description: Status of the payment method
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/status
    statusDate:
      type: string
      format: date-time
      description: The last time the payment method status changed.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/statusDate
    statusReason:
      type: string
      description: The reason for the last status change.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/statusReason
    validFor:
      type: object
      description: Date interval in which the payment method is valid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/validFor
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
    relatedParty:
      type: object
      description: Reference to the customer or party that owns that payment method or can use it.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/relatedParty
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
    relatedPlace:
      type: object
      description: Reference to a place for billing or delivery address, if different to that of the related party.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/relatedPlace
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
          description: 'Role of the place, such as: [home delivery], [shop retrieval])'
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
    account:
      type: array
      items:
        type: object
        description: Account reference. A account may be a party account or a financial account.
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
            description: When sub-classing, this defines the sub-class Extensible name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
        required:
        - id
      description: Reference to the accounts that are linked to the payment method. May be a party account or a financial account.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF670_PaymentMethods/blob/v4.0.0/TMF670-PaymentMethod-v4.0.0.swagger.json#/definitions/PaymentMethod/properties/account
  type: object
  description: Defines a specific method of payment (e.g. direct debit with all details associated) (TM Forum TMF670 Payment Method 4.0.0, Swagger definition PaymentMethod; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  - name
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PaymentMethod/schema.json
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

#### PaymentMethod NGSI-v2 key-values Example

Here is an example of a PaymentMethod in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PaymentMethod:da8da156-0000-4000-8000-9e6bef3249a7",
  "type": "PaymentMethod",
  "tmfId": "da8da156-0000-4000-8000-9e6bef3249a7",
  "tmfType": "cash",
  "name": "Example PaymentMethod",
  "description": "Illustrative PaymentMethod (synthetic example generated from the TMF670 schema).",
  "isPreferred": true,
  "authorizationCode": "example authorizationCode",
  "status": "example status",
  "statusDate": "2026-01-15T10:00:00Z",
  "statusReason": "example statusReason",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF670 Payment Method 4.0.0 Swagger schema (the specification has no example payload for PaymentMethod); values are placeholders, not real data."
}
```

</details>

#### PaymentMethod NGSI-v2 normalized Example

Here is an example of a PaymentMethod in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PaymentMethod:da8da156-0000-4000-8000-9e6bef3249a7",
  "type": "PaymentMethod",
  "tmfId": {
    "type": "Text",
    "value": "da8da156-0000-4000-8000-9e6bef3249a7"
  },
  "tmfType": {
    "type": "Text",
    "value": "cash"
  },
  "name": {
    "type": "Text",
    "value": "Example PaymentMethod"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative PaymentMethod (synthetic example generated from the TMF670 schema)."
  },
  "isPreferred": {
    "type": "Boolean",
    "value": true
  },
  "authorizationCode": {
    "type": "Text",
    "value": "example authorizationCode"
  },
  "status": {
    "type": "Text",
    "value": "example status"
  },
  "statusDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "statusReason": {
    "type": "Text",
    "value": "example statusReason"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF670 Payment Method 4.0.0 Swagger schema (the specification has no example payload for PaymentMethod); values are placeholders, not real data."
  }
}
```

</details>

#### PaymentMethod NGSI-LD key-values Example

Here is an example of a PaymentMethod in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PaymentMethod:da8da156-0000-4000-8000-9e6bef3249a7",
  "type": "PaymentMethod",
  "tmfId": "da8da156-0000-4000-8000-9e6bef3249a7",
  "tmfType": "cash",
  "name": "Example PaymentMethod",
  "description": "Illustrative PaymentMethod (synthetic example generated from the TMF670 schema).",
  "isPreferred": true,
  "authorizationCode": "example authorizationCode",
  "status": "example status",
  "statusDate": "2026-01-15T10:00:00Z",
  "statusReason": "example statusReason",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF670 Payment Method 4.0.0 Swagger schema (the specification has no example payload for PaymentMethod); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PaymentMethod/context.jsonld"
  ]
}
```

</details>

#### PaymentMethod NGSI-LD normalized Example

Here is an example of a PaymentMethod in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PaymentMethod:da8da156-0000-4000-8000-9e6bef3249a7",
  "type": "PaymentMethod",
  "tmfId": {
    "type": "Property",
    "value": "da8da156-0000-4000-8000-9e6bef3249a7"
  },
  "tmfType": {
    "type": "Property",
    "value": "cash"
  },
  "name": {
    "type": "Property",
    "value": "Example PaymentMethod"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative PaymentMethod (synthetic example generated from the TMF670 schema)."
  },
  "isPreferred": {
    "type": "Property",
    "value": true
  },
  "authorizationCode": {
    "type": "Property",
    "value": "example authorizationCode"
  },
  "status": {
    "type": "Property",
    "value": "example status"
  },
  "statusDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "statusReason": {
    "type": "Property",
    "value": "example statusReason"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF670 Payment Method 4.0.0 Swagger schema (the specification has no example payload for PaymentMethod); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PaymentMethod/context.jsonld"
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

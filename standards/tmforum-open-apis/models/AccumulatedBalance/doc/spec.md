<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AccumulatedBalance
==========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Represents and tracks the aggregated amount remained or owed in certain account which is owned by certain customer for a set of buckets. (TM Forum TMF654 Prepay Balance Management 4.0.0, Swagger definition AccumulatedBalance; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:AccumulatedBalance:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AccumulatedBalance'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AccumulatedBalance:&lt;tmfId&gt;. Unique Identifier within the server for the recharge operation request. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/id](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/id)
- `href[string]`: A resource URI pointing to the resource in the OB that stores the detailed information. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/href](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/href)
- `description[string]`: Text describing the contents of the aggregated balance. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/description](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/description)
- `name[string]`: Friendly name to identify the aggregated balance. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/name](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/name)
- `bucket[array]`: A reference to the buckets involved in the aggregation. In TMF this is an array of BucketRef objects; here the NGSI-LD ids of the referenced Bucket entities (urn:ngsi-ld:Bucket:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/bucket](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/bucket)
- `logicalResource[object]`: A reference to the logical resource that can be used to identify the bucket balance for example where product ids are not unique. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/logicalResource](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/logicalResource)
  - `id[string]`: unique identifier
  - `href[string]`: Hyperlink reference
  - `name[string]`: Name of the related entity.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `partyAccount[uri]`: A reference to the account that owns the buckets aggregated. In TMF this is a PartyAccountRef object; here the NGSI-LD id of the referenced PartyAccount entity (urn:ngsi-ld:PartyAccount:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/partyAccount](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/partyAccount)
- `product[array]`: A reference to the product whose consumption is managed by the bucket . This is an array to allow scenarios where a buckets are shared between different products. In TMF this is an array of ProductRef objects; here the NGSI-LD ids of the referenced Product entities (urn:ngsi-ld:Product:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/product](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/product)
- `relatedParty[array]`: Used to provide information about any other entity with relation to the balance, for instance to define customer hierarchy for the balance (e.g.: customerId, userId, ). Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/relatedParty](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/relatedParty)
- `totalBalance[object]`: Aggregated for a set of prepay balance buckets associated to the product. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/totalBalance](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/totalBalance)
  - `amount[float]`: Numeric value in a given unit
  - `units[string]`: Unit
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/@baseType](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/@schemaLocation](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'AccumulatedBalance' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/@type](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `bucket`
- `id`
- `name`
- `totalBalance`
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
AccumulatedBalance:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:AccumulatedBalance:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - AccumulatedBalance
      description: NGSI-LD Entity type. It must be equal to 'AccumulatedBalance'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AccumulatedBalance:<tmfId>. Unique Identifier within the server for the recharge operation request
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/id
    href:
      type: string
      description: A resource URI pointing to the resource in the OB that stores the detailed information.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/href
    description:
      type: string
      description: Text describing the contents of the aggregated balance
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/description
    name:
      type: string
      description: Friendly name to identify the aggregated balance
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/name
    bucket:
      type: array
      items:
        type: string
        format: uri
      description: A reference to the buckets involved in the aggregation. In TMF this is an array of BucketRef objects; here the NGSI-LD ids of the referenced Bucket entities (urn:ngsi-ld:Bucket:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/bucket
    logicalResource:
      type: object
      description: A reference to the logical resource that can be used to identify the bucket balance for example where product ids are not unique.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/logicalResource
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
    partyAccount:
      type: string
      format: uri
      description: A reference to the account that owns the buckets aggregated. In TMF this is a PartyAccountRef object; here the NGSI-LD id of the referenced PartyAccount entity (urn:ngsi-ld:PartyAccount:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/partyAccount
    product:
      type: array
      items:
        type: string
        format: uri
      description: A reference to the product whose consumption is managed by the bucket . This is an array to allow scenarios where a buckets are shared between different products. In TMF this is an array of ProductRef objects; here the NGSI-LD ids of the referenced Product entities (urn:ngsi-ld:Product:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/product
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
      description: 'Used to provide information about any other entity with relation to the balance, for instance to define customer hierarchy for the balance (e.g.: customerId, userId, )'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/relatedParty
    totalBalance:
      type: object
      description: Aggregated for a set of prepay balance buckets associated to the product
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/totalBalance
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
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''AccumulatedBalance'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/AccumulatedBalance/properties/@type
  type: object
  description: Represents and tracks the aggregated amount remained or owed in certain account which is owned by certain customer for a set of buckets. (TM Forum TMF654 Prepay Balance Management 4.0.0, Swagger definition AccumulatedBalance; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - bucket
  - name
  - totalBalance
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AccumulatedBalance/schema.json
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

#### AccumulatedBalance NGSI-v2 key-values Example

Here is an example of a AccumulatedBalance in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccumulatedBalance:cf84c77d-0000-4000-8000-004dc0ea97b2",
  "type": "AccumulatedBalance",
  "tmfId": "cf84c77d-0000-4000-8000-004dc0ea97b2",
  "tmfType": "AccumulatedBalance",
  "description": "Illustrative AccumulatedBalance (synthetic example generated from the TMF654 schema).",
  "name": "Example AccumulatedBalance",
  "bucket": [
    "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3"
  ],
  "partyAccount": "urn:ngsi-ld:PartyAccount:4458",
  "product": [
    "urn:ngsi-ld:Product:g265-tf85"
  ],
  "totalBalance": {
    "amount": 1.0,
    "@type": "Quantity"
  },
  "source": "Synthetic example generated from the TMF654 Prepay Balance Management 4.0.0 Swagger schema (the specification has no example payload for AccumulatedBalance); values are placeholders, not real data."
}
```

</details>

#### AccumulatedBalance NGSI-v2 normalized Example

Here is an example of a AccumulatedBalance in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccumulatedBalance:cf84c77d-0000-4000-8000-004dc0ea97b2",
  "type": "AccumulatedBalance",
  "tmfId": {
    "type": "Text",
    "value": "cf84c77d-0000-4000-8000-004dc0ea97b2"
  },
  "tmfType": {
    "type": "Text",
    "value": "AccumulatedBalance"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative AccumulatedBalance (synthetic example generated from the TMF654 schema)."
  },
  "name": {
    "type": "Text",
    "value": "Example AccumulatedBalance"
  },
  "bucket": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3"
    ]
  },
  "partyAccount": {
    "type": "URL",
    "value": "urn:ngsi-ld:PartyAccount:4458"
  },
  "product": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Product:g265-tf85"
    ]
  },
  "totalBalance": {
    "type": "StructuredValue",
    "value": {
      "amount": 1.0,
      "@type": "Quantity"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF654 Prepay Balance Management 4.0.0 Swagger schema (the specification has no example payload for AccumulatedBalance); values are placeholders, not real data."
  }
}
```

</details>

#### AccumulatedBalance NGSI-LD key-values Example

Here is an example of a AccumulatedBalance in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccumulatedBalance:cf84c77d-0000-4000-8000-004dc0ea97b2",
  "type": "AccumulatedBalance",
  "tmfId": "cf84c77d-0000-4000-8000-004dc0ea97b2",
  "tmfType": "AccumulatedBalance",
  "description": "Illustrative AccumulatedBalance (synthetic example generated from the TMF654 schema).",
  "name": "Example AccumulatedBalance",
  "bucket": [
    "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3"
  ],
  "partyAccount": "urn:ngsi-ld:PartyAccount:4458",
  "product": [
    "urn:ngsi-ld:Product:g265-tf85"
  ],
  "totalBalance": {
    "amount": 1.0,
    "@type": "Quantity"
  },
  "source": "Synthetic example generated from the TMF654 Prepay Balance Management 4.0.0 Swagger schema (the specification has no example payload for AccumulatedBalance); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AccumulatedBalance/context.jsonld"
  ]
}
```

</details>

#### AccumulatedBalance NGSI-LD normalized Example

Here is an example of a AccumulatedBalance in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccumulatedBalance:cf84c77d-0000-4000-8000-004dc0ea97b2",
  "type": "AccumulatedBalance",
  "tmfId": {
    "type": "Property",
    "value": "cf84c77d-0000-4000-8000-004dc0ea97b2"
  },
  "tmfType": {
    "type": "Property",
    "value": "AccumulatedBalance"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative AccumulatedBalance (synthetic example generated from the TMF654 schema)."
  },
  "name": {
    "type": "Property",
    "value": "Example AccumulatedBalance"
  },
  "bucket": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3"
    ]
  },
  "partyAccount": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PartyAccount:4458"
  },
  "product": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Product:g265-tf85"
    ]
  },
  "totalBalance": {
    "type": "Property",
    "value": {
      "amount": 1.0,
      "@type": "Quantity"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF654 Prepay Balance Management 4.0.0 Swagger schema (the specification has no example payload for AccumulatedBalance); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AccumulatedBalance/context.jsonld"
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

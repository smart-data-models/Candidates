<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: UsageConsumptionReport
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An usage consumption report enables to know at a given point the balances and the consumption counters related to various buckets (SMS, Voice, Data for example). It could be calculated for a device identified by a public key (msisdn number for a mobile device for example or PSTN or VOIP number for a fix device), for a subscribed offer or option or for an user. (TM Forum TMF677 Usage Consumption 5.1.0, OpenAPI component UsageConsumptionReport; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:UsageConsumptionReport:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'UsageConsumptionReport'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'UsageConsumptionReport' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:UsageConsumptionReport:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: Usage consumption name. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/name](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/name)
- `description[string]`: Free short text describing the usage consumption content. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/description](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/description)
- `creationDate[date-time]`: Date and time of the request creation. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/creationDate](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/creationDate)
- `lastUpdate[date-time]`: Date when the status was last changed. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/lastUpdate](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/lastUpdate)
- `validPeriod[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/validPeriod](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/validPeriod)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `bucket[array]`: Bucket(s) included in the offer or option subscribed. In TMF this is an array of BucketRefOrValue objects; here the NGSI-LD ids of the referenced Bucket entities (urn:ngsi-ld:Bucket:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/bucket](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/bucket)
- `relatedParty[array]`: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/relatedParty](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/relatedParty)
- `partyAccount[array]`: A reference to the account that owns the bucket. In TMF this is an array of PartyAccountRef objects; here the NGSI-LD ids of the referenced PartyAccount entities (urn:ngsi-ld:PartyAccount:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/partyAccount](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/partyAccount)
- `product[array]`: . Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/product.](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/product.)
- `logicalResource[array]`: reference to the LogicalResource eg MSISDN. Model: [https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/logicalResource](https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/logicalResource)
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
UsageConsumptionReport:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:UsageConsumptionReport:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - UsageConsumptionReport
      description: NGSI-LD Entity type. It must be equal to 'UsageConsumptionReport'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''UsageConsumptionReport'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:UsageConsumptionReport:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      description: Usage consumption name
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/name
    description:
      type: string
      description: Free short text describing the usage consumption content
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/description
    creationDate:
      type: string
      format: date-time
      description: Date and time of the request creation
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/creationDate
    lastUpdate:
      type: string
      format: date-time
      description: Date when the status was last changed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/lastUpdate
    validPeriod:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/validPeriod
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
    bucket:
      type: array
      items:
        type: string
        format: uri
      description: Bucket(s) included in the offer or option subscribed. In TMF this is an array of BucketRefOrValue objects; here the NGSI-LD ids of the referenced Bucket entities (urn:ngsi-ld:Bucket:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/bucket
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
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - '@type':
                  type: string
                  enum:
                  - PartyRef
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - '@type':
                  type: string
                  enum:
                  - PartyRoleRef
                partyId:
                  type: string
                  description: The identifier of the engaged party that is linked to the PartyRole object.
                partyName:
                  type: string
                  description: The name of the engaged party that is linked to the PartyRole object.
      description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/relatedParty
    partyAccount:
      type: array
      items:
        type: string
        format: uri
      description: A reference to the account that owns the bucket. In TMF this is an array of PartyAccountRef objects; here the NGSI-LD ids of the referenced PartyAccount entities (urn:ngsi-ld:PartyAccount:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/partyAccount
    product:
      type: array
      items:
        allOf:
        - type: object
          description: A Product reference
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
        - consumptionSummary:
            type: array
            items:
              type: object
              description: The consumption counters (called ConsumptionSummary in the SID model) detail, for example, the different kinds of usage consumption.
              allOf:
              - allOf:
                - {}
                - {}
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/product.
    logicalResource:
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
        - value:
            type: string
            description: Value used to identifiy this resource as a MSISDN or a VoIP number.
      description: reference to the LogicalResource eg MSISDN.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF677_UsageConsumption/blob/v5.1.0/TMF677-Usage_Consumption-v5.1.0.oas.yaml#/components/schemas/UsageConsumptionReport/properties/logicalResource
  type: object
  description: An usage consumption report enables to know at a given point the balances and the consumption counters related to various buckets (SMS, Voice, Data for example). It could be calculated for a device identified by a public key (msisdn number for a mobile device for example or PSTN or VOIP number for a fix device), for a subscribed offer or option or for an user. (TM Forum TMF677 Usage Consumption 5.1.0, OpenAPI component UsageConsumptionReport; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/UsageConsumptionReport/schema.json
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

#### UsageConsumptionReport NGSI-v2 key-values Example

Here is an example of a UsageConsumptionReport in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:UsageConsumptionReport:ucr0001",
  "type": "UsageConsumptionReport",
  "tmfId": "ucr0001",
  "name": "Usage consumption report ucr0001",
  "description": "Usage consumption Report for Jane Doe smartphone",
  "product": [
    {
      "id": "product1",
      "href": "https://serverRoot/tmf-api/productInventory/v5/product/product1",
      "name": "Jane Doe smartphone",
      "consumptionSummary": [
        {
          "counterType": "outOfBucket",
          "level": "global",
          "value": {
            "amount": 20,
            "units": "USD"
          },
          "valueName": "20 USD",
          "consumptionPeriod": {
            "startDateTime": "2018-03-01T00:00:00Z",
            "endDateTime": "2018-03-15T00:00:00Z"
          },
          "user": {
            "role": "user",
            "@type": "RelatedPartyRefOrPartyRoleRef",
            "partyOrPartyRole": {
              "id": "usr1",
              "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/usr1",
              "@type": "PartyRef",
              "@referredType": "Individual"
            }
          },
          "@type": "ConsumptionSummary"
        }
      ],
      "@type": "ProductRef"
    }
  ],
  "bucket": [
    "urn:ngsi-ld:Bucket:bkt001",
    "urn:ngsi-ld:Bucket:bkt002",
    "urn:ngsi-ld:Bucket:bkt003",
    "urn:ngsi-ld:Bucket:bkt004",
    "urn:ngsi-ld:Bucket:bkt005"
  ],
  "tmfType": "UsageConsumptionReport",
  "source": "Adapted from the example payload 'retrieve_UsageConsumptionReport_example_response' of the TMF677 Usage Consumption 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### UsageConsumptionReport NGSI-v2 normalized Example

Here is an example of a UsageConsumptionReport in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:UsageConsumptionReport:ucr0001",
  "type": "UsageConsumptionReport",
  "tmfId": {
    "type": "Text",
    "value": "ucr0001"
  },
  "name": {
    "type": "Text",
    "value": "Usage consumption report ucr0001"
  },
  "description": {
    "type": "Text",
    "value": "Usage consumption Report for Jane Doe smartphone"
  },
  "product": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "product1",
        "href": "https://serverRoot/tmf-api/productInventory/v5/product/product1",
        "name": "Jane Doe smartphone",
        "consumptionSummary": [
          {
            "counterType": "outOfBucket",
            "level": "global",
            "value": {
              "amount": 20,
              "units": "USD"
            },
            "valueName": "20 USD",
            "consumptionPeriod": {
              "startDateTime": "2018-03-01T00:00:00Z",
              "endDateTime": "2018-03-15T00:00:00Z"
            },
            "user": {
              "role": "user",
              "@type": "RelatedPartyRefOrPartyRoleRef",
              "partyOrPartyRole": {
                "id": "usr1",
                "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/usr1",
                "@type": "PartyRef",
                "@referredType": "Individual"
              }
            },
            "@type": "ConsumptionSummary"
          }
        ],
        "@type": "ProductRef"
      }
    ]
  },
  "bucket": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Bucket:bkt001",
      "urn:ngsi-ld:Bucket:bkt002",
      "urn:ngsi-ld:Bucket:bkt003",
      "urn:ngsi-ld:Bucket:bkt004",
      "urn:ngsi-ld:Bucket:bkt005"
    ]
  },
  "tmfType": {
    "type": "Text",
    "value": "UsageConsumptionReport"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'retrieve_UsageConsumptionReport_example_response' of the TMF677 Usage Consumption 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### UsageConsumptionReport NGSI-LD key-values Example

Here is an example of a UsageConsumptionReport in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:UsageConsumptionReport:ucr0001",
  "type": "UsageConsumptionReport",
  "tmfId": "ucr0001",
  "name": "Usage consumption report ucr0001",
  "description": "Usage consumption Report for Jane Doe smartphone",
  "product": [
    {
      "id": "product1",
      "href": "https://serverRoot/tmf-api/productInventory/v5/product/product1",
      "name": "Jane Doe smartphone",
      "consumptionSummary": [
        {
          "counterType": "outOfBucket",
          "level": "global",
          "value": {
            "amount": 20,
            "units": "USD"
          },
          "valueName": "20 USD",
          "consumptionPeriod": {
            "startDateTime": "2018-03-01T00:00:00Z",
            "endDateTime": "2018-03-15T00:00:00Z"
          },
          "user": {
            "role": "user",
            "@type": "RelatedPartyRefOrPartyRoleRef",
            "partyOrPartyRole": {
              "id": "usr1",
              "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/usr1",
              "@type": "PartyRef",
              "@referredType": "Individual"
            }
          },
          "@type": "ConsumptionSummary"
        }
      ],
      "@type": "ProductRef"
    }
  ],
  "bucket": [
    "urn:ngsi-ld:Bucket:bkt001",
    "urn:ngsi-ld:Bucket:bkt002",
    "urn:ngsi-ld:Bucket:bkt003",
    "urn:ngsi-ld:Bucket:bkt004",
    "urn:ngsi-ld:Bucket:bkt005"
  ],
  "tmfType": "UsageConsumptionReport",
  "source": "Adapted from the example payload 'retrieve_UsageConsumptionReport_example_response' of the TMF677 Usage Consumption 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/UsageConsumptionReport/context.jsonld"
  ]
}
```

</details>

#### UsageConsumptionReport NGSI-LD normalized Example

Here is an example of a UsageConsumptionReport in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:UsageConsumptionReport:ucr0001",
  "type": "UsageConsumptionReport",
  "tmfId": {
    "type": "Property",
    "value": "ucr0001"
  },
  "name": {
    "type": "Property",
    "value": "Usage consumption report ucr0001"
  },
  "description": {
    "type": "Property",
    "value": "Usage consumption Report for Jane Doe smartphone"
  },
  "product": {
    "type": "Property",
    "value": [
      {
        "id": "product1",
        "href": "https://serverRoot/tmf-api/productInventory/v5/product/product1",
        "name": "Jane Doe smartphone",
        "consumptionSummary": [
          {
            "counterType": "outOfBucket",
            "level": "global",
            "value": {
              "amount": 20,
              "units": "USD"
            },
            "valueName": "20 USD",
            "consumptionPeriod": {
              "startDateTime": "2018-03-01T00:00:00Z",
              "endDateTime": "2018-03-15T00:00:00Z"
            },
            "user": {
              "role": "user",
              "@type": "RelatedPartyRefOrPartyRoleRef",
              "partyOrPartyRole": {
                "id": "usr1",
                "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/usr1",
                "@type": "PartyRef",
                "@referredType": "Individual"
              }
            },
            "@type": "ConsumptionSummary"
          }
        ],
        "@type": "ProductRef"
      }
    ]
  },
  "bucket": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Bucket:bkt001",
      "urn:ngsi-ld:Bucket:bkt002",
      "urn:ngsi-ld:Bucket:bkt003",
      "urn:ngsi-ld:Bucket:bkt004",
      "urn:ngsi-ld:Bucket:bkt005"
    ]
  },
  "tmfType": {
    "type": "Property",
    "value": "UsageConsumptionReport"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'retrieve_UsageConsumptionReport_example_response' of the TMF677 Usage Consumption 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/UsageConsumptionReport/context.jsonld"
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

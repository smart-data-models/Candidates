<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PartyRevSharingReport
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The PartyRevSharingReport resource define the revenue is shared by stakeholders (TM Forum TMF737 Revenue Sharing Report Management 5.0.0, OpenAPI component PartyRevSharingReport; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PartyRevSharingReport:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PartyRevSharingReport'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PartyRevSharingReport' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyRevSharingReport:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `partyRevSharingModel[uri]`: A PartyRevSharingModelRef reference. In TMF this is a PartyRevSharingModelRef object; here the NGSI-LD id of the referenced PartyRevSharingModel entity (urn:ngsi-ld:PartyRevSharingModel:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/partyRevSharingModel](https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/partyRevSharingModel)
- `cdrTransaction[uri]`: A CdrTransactionRef reference. In TMF this is a CdrTransactionRef object; here the NGSI-LD id of the referenced CdrTransaction entity (urn:ngsi-ld:CdrTransaction:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/cdrTransaction](https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/cdrTransaction)
- `partyRevSharingReportItem[array]`: The PartyRevSharingReportItem list revenue share details related to the specified partner. Model: [https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/partyRevSharingReportItem](https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/partyRevSharingReportItem)
- `money[object]`: A base / value business entity used to represent money. Model: [https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/money](https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/money)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
- `createDate[date-time]`: Date and time when the detail was created. Model: [https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/createDate](https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/createDate)
- `lastUpdate[date-time]`: Date and time when the detail was last updated. Model: [https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/lastUpdate](https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/lastUpdate)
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
PartyRevSharingReport:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PartyRevSharingReport:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PartyRevSharingReport
      description: NGSI-LD Entity type. It must be equal to 'PartyRevSharingReport'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PartyRevSharingReport'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyRevSharingReport:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    partyRevSharingModel:
      type: string
      format: uri
      description: A PartyRevSharingModelRef reference. In TMF this is a PartyRevSharingModelRef object; here the NGSI-LD id of the referenced PartyRevSharingModel entity (urn:ngsi-ld:PartyRevSharingModel:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/partyRevSharingModel
    cdrTransaction:
      type: string
      format: uri
      description: A CdrTransactionRef reference. In TMF this is a CdrTransactionRef object; here the NGSI-LD id of the referenced CdrTransaction entity (urn:ngsi-ld:CdrTransaction:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/cdrTransaction
    partyRevSharingReportItem:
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
        - partyRevSharingModelItem:
            type: object
            description: Reference of a party revenue sharing model item.
            properties:
              revenueSharingModelName:
                type: string
                description: Name of the related revenue sharing model.
              revenueSharingModelHref:
                type: string
                description: Reference of the related entity.
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
              revenueSharingModelId:
                type: string
                description: Unique identifier of a related entity.
              itemId:
                type: string
                description: Id of an item of a revenue sharing model
            minItems: 1
          relatedParty:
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
              description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
              properties:
                role:
                  description: Role played by the related party or party role in the context of the specific entity it is linked to. Such as 'initiator', 'customer', 'salesAgent', 'user'
                  type: string
                partyOrPartyRole:
                  type: object
                  description: ''
                  anyOf:
                  - $ref: '#/$defs/PartyRef'
                  - $ref: '#/$defs/PartyRoleRef'
            minItems: 1
          partyAccount:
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
              description: Base entity schema for use in TMForum Open-APIs
              x-ngsi:
                type: Property
              allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/Addressable'
            - type: object
              description: PartyAccount reference. A party account is an arrangement that a party has with an enterprise that provides products to the party.
              properties:
                description:
                  type: string
                  description: Detailed description of the party account
                status:
                  type: string
                  description: The condition of the account, such as due, paid, in arrears.
          cdrTransactionItem:
            type: object
            description: Reference of Cdr transaction item.
            properties:
              transactionHref:
                type: string
                description: Reference of the related entity.
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
              transactionId:
                type: string
                description: Unique identifier of a related entity.
              transactionItemId:
                type: string
                description: Id of an item of a Cdr transaction
            minItems: 1
          billPeriod:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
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
          sharingReportItemIDetail:
            type: array
            items:
              allOf:
              - type: object
                description: Base entity schema for use in TMForum Open-APIs
                x-ngsi:
                  type: Property
                allOf:
                - {}
                - {}
              - partyRevSharingModelInvolPrice:
                  allOf:
                  - {}
                  - {}
                  - {}
                  minItems: 1
                product:
                  type: array
                  items: {}
                  description: The partner product of revenue sharing
                productOffering:
                  allOf:
                  - {}
                  - {}
                productOfferingPrice:
                  allOf:
                  - {}
                  - {}
                partyRevSharingAlgorithm:
                  type: array
                  items: {}
                  description: The PartyRevSharingModelInvolPrice associated algorithm(s)
                money:
                  type: object
                  description: A base / value business entity used to represent money
                  properties: {}
                status:
                  type: string
                  description: The status of party revenue Share report item detail
                createDate:
                  type: string
                  format: date-time
                  description: Date and time when the detail was created
                lastUpdate:
                  type: string
                  format: date-time
                  description: Date and time when the detail was last updated
            minItems: 1
            description: The PartyRevSharingReportItemDetail list revenue share details related to the specified partner
          money:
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
          bill:
            type: object
            description: Bill reference.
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
          status:
            type: string
            description: The status of party revenue Share report item detail
          createDate:
            type: string
            format: date-time
            description: Date and time when the detail was created
          lastUpdate:
            type: string
            format: date-time
            description: Date and time when the detail was last updated
      minItems: 1
      description: The PartyRevSharingReportItem list revenue share details related to the specified partner
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/partyRevSharingReportItem
    money:
      type: object
      description: A base / value business entity used to represent money
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/money
      properties:
        unit:
          type: string
          description: Currency (ISO4217 norm uses 3 letters to define the currency)
        value:
          type: number
          format: float
          description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
    createDate:
      type: string
      format: date-time
      description: Date and time when the detail was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/createDate
    lastUpdate:
      type: string
      format: date-time
      description: Date and time when the detail was last updated
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF737_RevenueSharingReportManagement/blob/v5.0.0/TMF737-Revenue_Sharing_Report_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingReport/properties/lastUpdate
  type: object
  description: The PartyRevSharingReport resource define the revenue is shared by stakeholders (TM Forum TMF737 Revenue Sharing Report Management 5.0.0, OpenAPI component PartyRevSharingReport; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRevSharingReport/schema.json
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

#### PartyRevSharingReport NGSI-v2 key-values Example

Here is an example of a PartyRevSharingReport in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRevSharingReport:3010",
  "type": "PartyRevSharingReport",
  "tmfType": "PartyRevSharingReport",
  "tmfId": "3010",
  "partyRevSharingModel": "urn:ngsi-ld:PartyRevSharingModel:4810",
  "partyRevSharingReportItem": [
    {
      "@type": "PartyRevSharingReportItem",
      "id": "3021",
      "partyRevSharingModelItem": {
        "@type": "PartyRevSharingModelItemRef",
        "itemId": "4811",
        "revenueSharingModelId": "4810",
        "revenueSharingModelName": "Revenue Sharing Model of MyFirstPartner",
        "@referredType": "PartyRevSharingModelItem"
      },
      "relatedParty": {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "distributor",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2777",
          "id": "2777",
          "name": "MyFirstPartner",
          "@referredType": "Organization"
        }
      },
      "partyAccount": {
        "@type": "PartyAccountRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2788",
        "id": "2788",
        "name": "MyFirstPartner Account",
        "@referredType": "PartyAccount",
        "description": "MyFirstPartner Account for revenue share",
        "status": "active"
      },
      "billPeriod": {
        "startDateTime": "2023-02-01T23:59:59.52Z",
        "endDateTime": "2023-02-28T23:59:59.52Z"
      },
      "sharingReportItemIDetail": [
        {
          "@type": "PartyRevSharingReportItemDetail",
          "id": "3031",
          "partyRevSharingModelInvolPrice": {
            "@type": "PartyRevSharingModelInvolPriceRef",
            "revenueSharingModelId": "4810",
            "revenueSharingModelItemId": "4811",
            "involPriceId": "4832",
            "id": "4832",
            "@referredType": "PartyRevSharingModelInvolPrice"
          },
          "product": [
            {
              "@type": "ProductRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
              "id": "7810",
              "name": "Mobile handset 2023 product of MyFirstPartner",
              "@referredType": "Product"
            }
          ],
          "productOffering": {
            "@type": "ProductOfferingRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
            "id": "6810",
            "name": "Mobile handset 2023",
            "@referredType": "ProductOffering"
          },
          "productOfferingPrice": {
            "@type": "ProductOfferingPriceRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
            "id": "6820",
            "name": "Mobile handset 2023 distribution price",
            "@referredType": "ProductOfferingPrice"
          },
          "partyRevSharingAlgorithm": [
            {
              "@type": "PartyRevSharingAlgorithmRef",
              "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4840",
              "id": "4840",
              "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price  of MyFirstPartner",
              "@referredType": "PartyRevSharingAlgorithm"
            }
          ],
          "money": {
            "unit": "USD",
            "value": 50000
          },
          "status": "Paid",
          "createDate": "2023-03-01T01:16:34.854Z",
          "lastUpdate": "2023-03-10T01:16:34.854Z"
        },
        {
          "@type": "PartyRevSharingReportItemDetail",
          "id": "3032",
          "partyRevSharingModelInvolPrice": {
            "@type": "PartyRevSharingModelInvolPriceRef",
            "revenueSharingModelId": "4810",
            "revenueSharingModelItemId": "4811",
            "involPriceId": "4831",
            "id": "4831",
            "@referredType": "PartyRevSharingModelInvolPrice"
          },
          "product": [
            {
              "@type": "ProductRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7811",
              "id": "7811",
              "name": "Smart speakers 2023 product of MyFirstPartner",
              "@referredType": "Product"
            }
          ],
          "productOffering": {
            "@type": "ProductOfferingRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6812",
            "id": "6812",
            "name": "smart speakers 2023",
            "@referredType": "ProductOffering"
          },
          "productOfferingPrice": {
            "@type": "ProductOfferingPriceRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6822",
            "id": "6822",
            "name": "smart speakers 2023 distribution price",
            "@referredType": "ProductOfferingPrice"
          },
          "partyRevSharingAlgorithm": [
            {
              "@type": "PartyRevSharingAlgorithmRef",
              "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4842",
              "id": "4842",
              "name": "distribute charge revenue share calculate policy for smart speakers 2023 distribution price",
              "@referredType": "PartyRevSharingAlgorithm"
            }
          ],
          "money": {
            "unit": "USD",
            "value": 30000
          },
          "status": "Paid",
          "createDate": "2023-03-01T01:16:34.854Z",
          "lastUpdate": "2023-03-10T01:16:34.854Z"
        }
      ],
      "money": {
        "unit": "USD",
        "value": 80000
      },
      "bill": {
        "@type": "CustomerBillRef",
        "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2001",
        "id": "2001",
        "name": "Customer 202302 bill of MyFirstPartner",
        "@referredType": "CustomerBill"
      },
      "payment": {
        "@type": "PaymentRef",
        "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/Payment/5001",
        "id": "5001",
        "name": "Customer 202302 bill payment of MyFirstPartner",
        "@referredType": "Payment"
      },
      "status": "Paid",
      "createDate": "2023-03-01T01:16:34.854Z",
      "lastUpdate": "2023-03-10T01:16:34.854Z"
    },
    {
      "@type": "PartyRevSharingReportItem",
      "id": "3023",
      "partyRevSharingModelItem": {
        "@type": "PartyRevSharingModelItemRef",
        "itemId": "4812",
        "revenueSharingModelId": "4810",
        "revenueSharingModelName": "Revenue Sharing Model of MyFirstPartner",
        "@referredType": "PartyRevSharingModelItem"
      },
      "relatedParty": {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "revenueSharingModelOwner",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
          "id": "2779",
          "name": "Mobi Service Providor",
          "@referredType": "Organization"
        }
      },
      "partyAccount": {
        "@type": "PartyAccountRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2789",
        "id": "2789",
        "name": "Mobi Service Providor Account",
        "@referredType": "PartyAccount",
        "description": "Mobi Service Providor Account for revenue share",
        "status": "active"
      },
      "billPeriod": {
        "startDateTime": "2023-02-01T23:59:59.52Z",
        "endDateTime": "2023-02-31T23:59:59.52Z"
      },
      "sharingReportItemIDetail": [
        {
          "@type": "PartyRevSharingReportItemDetail",
          "id": "3033",
          "partyRevSharingModelInvolPrice": {
            "@type": "PartyRevSharingModelInvolPriceRef",
            "revenueSharingModelId": "4810",
            "revenueSharingModelItemId": "4811",
            "involPriceId": "4830",
            "id": "4830",
            "@referredType": "PartyRevSharingModelInvolPrice"
          },
          "product": [
            {
              "@type": "ProductRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
              "id": "7810",
              "name": "Mobile handset 2023 product of MyFirstPartner",
              "@referredType": "Product"
            }
          ],
          "productOffering": {
            "@type": "ProductOfferingRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
            "id": "6810",
            "name": "Mobile handset 2023",
            "@referredType": "ProductOffering"
          },
          "productOfferingPrice": {
            "@type": "ProductOfferingPriceRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
            "id": "6820",
            "name": "Mobile handset 2023 distribution price",
            "@referredType": "ProductOfferingPrice"
          },
          "partyRevSharingAlgorithm": [
            {
              "@type": "PartyRevSharingAlgorithmRef",
              "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4841",
              "id": "4841",
              "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price of Mobi Service Providor",
              "@referredType": "PartyRevSharingAlgorithm"
            }
          ],
          "money": {
            "unit": "USD",
            "value": 60000
          },
          "status": "Created",
          "createDate": "2023-02-01T01:16:34.854Z",
          "lastUpdate": "2023-02-01T01:16:34.854Z"
        }
      ],
      "money": {
        "unit": "USD",
        "value": 60000
      },
      "bill": {
        "@type": "CustomerBillRef",
        "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2002",
        "id": "2002",
        "name": "Customer 202302 bill of Mobi Service Providor",
        "@referredType": "CustomerBill"
      },
      "status": "Created",
      "createDate": "2023-03-01T01:16:34.854Z",
      "lastUpdate": "2023-03-01T01:16:34.854Z"
    }
  ],
  "money": {
    "unit": "USD",
    "value": 240000
  },
  "createDate": "2023-03-01T01:16:34.854Z",
  "lastUpdate": "2023-08-10T01:16:34.854Z",
  "source": "Adapted from the example payload 'PartyRevSharingReport_partial_update_application_json_example_response' of the TMF737 Revenue Sharing Report Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### PartyRevSharingReport NGSI-v2 normalized Example

Here is an example of a PartyRevSharingReport in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRevSharingReport:3010",
  "type": "PartyRevSharingReport",
  "tmfType": {
    "type": "Text",
    "value": "PartyRevSharingReport"
  },
  "tmfId": {
    "type": "Text",
    "value": "3010"
  },
  "partyRevSharingModel": {
    "type": "URL",
    "value": "urn:ngsi-ld:PartyRevSharingModel:4810"
  },
  "partyRevSharingReportItem": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "PartyRevSharingReportItem",
        "id": "3021",
        "partyRevSharingModelItem": {
          "@type": "PartyRevSharingModelItemRef",
          "itemId": "4811",
          "revenueSharingModelId": "4810",
          "revenueSharingModelName": "Revenue Sharing Model of MyFirstPartner",
          "@referredType": "PartyRevSharingModelItem"
        },
        "relatedParty": {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "distributor",
          "partyOrPartyRole": {
            "@type": "PartyRef",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2777",
            "id": "2777",
            "name": "MyFirstPartner",
            "@referredType": "Organization"
          }
        },
        "partyAccount": {
          "@type": "PartyAccountRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2788",
          "id": "2788",
          "name": "MyFirstPartner Account",
          "@referredType": "PartyAccount",
          "description": "MyFirstPartner Account for revenue share",
          "status": "active"
        },
        "billPeriod": {
          "startDateTime": "2023-02-01T23:59:59.52Z",
          "endDateTime": "2023-02-28T23:59:59.52Z"
        },
        "sharingReportItemIDetail": [
          {
            "@type": "PartyRevSharingReportItemDetail",
            "id": "3031",
            "partyRevSharingModelInvolPrice": {
              "@type": "PartyRevSharingModelInvolPriceRef",
              "revenueSharingModelId": "4810",
              "revenueSharingModelItemId": "4811",
              "involPriceId": "4832",
              "id": "4832",
              "@referredType": "PartyRevSharingModelInvolPrice"
            },
            "product": [
              {
                "@type": "ProductRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
                "id": "7810",
                "name": "Mobile handset 2023 product of MyFirstPartner",
                "@referredType": "Product"
              }
            ],
            "productOffering": {
              "@type": "ProductOfferingRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
              "id": "6810",
              "name": "Mobile handset 2023",
              "@referredType": "ProductOffering"
            },
            "productOfferingPrice": {
              "@type": "ProductOfferingPriceRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
              "id": "6820",
              "name": "Mobile handset 2023 distribution price",
              "@referredType": "ProductOfferingPrice"
            },
            "partyRevSharingAlgorithm": [
              {
                "@type": "PartyRevSharingAlgorithmRef",
                "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4840",
                "id": "4840",
                "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price  of MyFirstPartner",
                "@referredType": "PartyRevSharingAlgorithm"
              }
            ],
            "money": {
              "unit": "USD",
              "value": 50000
            },
            "status": "Paid",
            "createDate": "2023-03-01T01:16:34.854Z",
            "lastUpdate": "2023-03-10T01:16:34.854Z"
          },
          {
            "@type": "PartyRevSharingReportItemDetail",
            "id": "3032",
            "partyRevSharingModelInvolPrice": {
              "@type": "PartyRevSharingModelInvolPriceRef",
              "revenueSharingModelId": "4810",
              "revenueSharingModelItemId": "4811",
              "involPriceId": "4831",
              "id": "4831",
              "@referredType": "PartyRevSharingModelInvolPrice"
            },
            "product": [
              {
                "@type": "ProductRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7811",
                "id": "7811",
                "name": "Smart speakers 2023 product of MyFirstPartner",
                "@referredType": "Product"
              }
            ],
            "productOffering": {
              "@type": "ProductOfferingRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6812",
              "id": "6812",
              "name": "smart speakers 2023",
              "@referredType": "ProductOffering"
            },
            "productOfferingPrice": {
              "@type": "ProductOfferingPriceRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6822",
              "id": "6822",
              "name": "smart speakers 2023 distribution price",
              "@referredType": "ProductOfferingPrice"
            },
            "partyRevSharingAlgorithm": [
              {
                "@type": "PartyRevSharingAlgorithmRef",
                "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4842",
                "id": "4842",
                "name": "distribute charge revenue share calculate policy for smart speakers 2023 distribution price",
                "@referredType": "PartyRevSharingAlgorithm"
              }
            ],
            "money": {
              "unit": "USD",
              "value": 30000
            },
            "status": "Paid",
            "createDate": "2023-03-01T01:16:34.854Z",
            "lastUpdate": "2023-03-10T01:16:34.854Z"
          }
        ],
        "money": {
          "unit": "USD",
          "value": 80000
        },
        "bill": {
          "@type": "CustomerBillRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2001",
          "id": "2001",
          "name": "Customer 202302 bill of MyFirstPartner",
          "@referredType": "CustomerBill"
        },
        "payment": {
          "@type": "PaymentRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/Payment/5001",
          "id": "5001",
          "name": "Customer 202302 bill payment of MyFirstPartner",
          "@referredType": "Payment"
        },
        "status": "Paid",
        "createDate": "2023-03-01T01:16:34.854Z",
        "lastUpdate": "2023-03-10T01:16:34.854Z"
      },
      {
        "@type": "PartyRevSharingReportItem",
        "id": "3023",
        "partyRevSharingModelItem": {
          "@type": "PartyRevSharingModelItemRef",
          "itemId": "4812",
          "revenueSharingModelId": "4810",
          "revenueSharingModelName": "Revenue Sharing Model of MyFirstPartner",
          "@referredType": "PartyRevSharingModelItem"
        },
        "relatedParty": {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "revenueSharingModelOwner",
          "partyOrPartyRole": {
            "@type": "PartyRef",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
            "id": "2779",
            "name": "Mobi Service Providor",
            "@referredType": "Organization"
          }
        },
        "partyAccount": {
          "@type": "PartyAccountRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2789",
          "id": "2789",
          "name": "Mobi Service Providor Account",
          "@referredType": "PartyAccount",
          "description": "Mobi Service Providor Account for revenue share",
          "status": "active"
        },
        "billPeriod": {
          "startDateTime": "2023-02-01T23:59:59.52Z",
          "endDateTime": "2023-02-31T23:59:59.52Z"
        },
        "sharingReportItemIDetail": [
          {
            "@type": "PartyRevSharingReportItemDetail",
            "id": "3033",
            "partyRevSharingModelInvolPrice": {
              "@type": "PartyRevSharingModelInvolPriceRef",
              "revenueSharingModelId": "4810",
              "revenueSharingModelItemId": "4811",
              "involPriceId": "4830",
              "id": "4830",
              "@referredType": "PartyRevSharingModelInvolPrice"
            },
            "product": [
              {
                "@type": "ProductRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
                "id": "7810",
                "name": "Mobile handset 2023 product of MyFirstPartner",
                "@referredType": "Product"
              }
            ],
            "productOffering": {
              "@type": "ProductOfferingRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
              "id": "6810",
              "name": "Mobile handset 2023",
              "@referredType": "ProductOffering"
            },
            "productOfferingPrice": {
              "@type": "ProductOfferingPriceRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
              "id": "6820",
              "name": "Mobile handset 2023 distribution price",
              "@referredType": "ProductOfferingPrice"
            },
            "partyRevSharingAlgorithm": [
              {
                "@type": "PartyRevSharingAlgorithmRef",
                "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4841",
                "id": "4841",
                "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price of Mobi Service Providor",
                "@referredType": "PartyRevSharingAlgorithm"
              }
            ],
            "money": {
              "unit": "USD",
              "value": 60000
            },
            "status": "Created",
            "createDate": "2023-02-01T01:16:34.854Z",
            "lastUpdate": "2023-02-01T01:16:34.854Z"
          }
        ],
        "money": {
          "unit": "USD",
          "value": 60000
        },
        "bill": {
          "@type": "CustomerBillRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2002",
          "id": "2002",
          "name": "Customer 202302 bill of Mobi Service Providor",
          "@referredType": "CustomerBill"
        },
        "status": "Created",
        "createDate": "2023-03-01T01:16:34.854Z",
        "lastUpdate": "2023-03-01T01:16:34.854Z"
      }
    ]
  },
  "money": {
    "type": "StructuredValue",
    "value": {
      "unit": "USD",
      "value": 240000
    }
  },
  "createDate": {
    "type": "DateTime",
    "value": "2023-03-01T01:16:34.854Z"
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2023-08-10T01:16:34.854Z"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'PartyRevSharingReport_partial_update_application_json_example_response' of the TMF737 Revenue Sharing Report Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### PartyRevSharingReport NGSI-LD key-values Example

Here is an example of a PartyRevSharingReport in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRevSharingReport:3010",
  "type": "PartyRevSharingReport",
  "tmfType": "PartyRevSharingReport",
  "tmfId": "3010",
  "partyRevSharingModel": "urn:ngsi-ld:PartyRevSharingModel:4810",
  "partyRevSharingReportItem": [
    {
      "@type": "PartyRevSharingReportItem",
      "id": "3021",
      "partyRevSharingModelItem": {
        "@type": "PartyRevSharingModelItemRef",
        "itemId": "4811",
        "revenueSharingModelId": "4810",
        "revenueSharingModelName": "Revenue Sharing Model of MyFirstPartner",
        "@referredType": "PartyRevSharingModelItem"
      },
      "relatedParty": {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "distributor",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2777",
          "id": "2777",
          "name": "MyFirstPartner",
          "@referredType": "Organization"
        }
      },
      "partyAccount": {
        "@type": "PartyAccountRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2788",
        "id": "2788",
        "name": "MyFirstPartner Account",
        "@referredType": "PartyAccount",
        "description": "MyFirstPartner Account for revenue share",
        "status": "active"
      },
      "billPeriod": {
        "startDateTime": "2023-02-01T23:59:59.52Z",
        "endDateTime": "2023-02-28T23:59:59.52Z"
      },
      "sharingReportItemIDetail": [
        {
          "@type": "PartyRevSharingReportItemDetail",
          "id": "3031",
          "partyRevSharingModelInvolPrice": {
            "@type": "PartyRevSharingModelInvolPriceRef",
            "revenueSharingModelId": "4810",
            "revenueSharingModelItemId": "4811",
            "involPriceId": "4832",
            "id": "4832",
            "@referredType": "PartyRevSharingModelInvolPrice"
          },
          "product": [
            {
              "@type": "ProductRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
              "id": "7810",
              "name": "Mobile handset 2023 product of MyFirstPartner",
              "@referredType": "Product"
            }
          ],
          "productOffering": {
            "@type": "ProductOfferingRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
            "id": "6810",
            "name": "Mobile handset 2023",
            "@referredType": "ProductOffering"
          },
          "productOfferingPrice": {
            "@type": "ProductOfferingPriceRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
            "id": "6820",
            "name": "Mobile handset 2023 distribution price",
            "@referredType": "ProductOfferingPrice"
          },
          "partyRevSharingAlgorithm": [
            {
              "@type": "PartyRevSharingAlgorithmRef",
              "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4840",
              "id": "4840",
              "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price  of MyFirstPartner",
              "@referredType": "PartyRevSharingAlgorithm"
            }
          ],
          "money": {
            "unit": "USD",
            "value": 50000
          },
          "status": "Paid",
          "createDate": "2023-03-01T01:16:34.854Z",
          "lastUpdate": "2023-03-10T01:16:34.854Z"
        },
        {
          "@type": "PartyRevSharingReportItemDetail",
          "id": "3032",
          "partyRevSharingModelInvolPrice": {
            "@type": "PartyRevSharingModelInvolPriceRef",
            "revenueSharingModelId": "4810",
            "revenueSharingModelItemId": "4811",
            "involPriceId": "4831",
            "id": "4831",
            "@referredType": "PartyRevSharingModelInvolPrice"
          },
          "product": [
            {
              "@type": "ProductRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7811",
              "id": "7811",
              "name": "Smart speakers 2023 product of MyFirstPartner",
              "@referredType": "Product"
            }
          ],
          "productOffering": {
            "@type": "ProductOfferingRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6812",
            "id": "6812",
            "name": "smart speakers 2023",
            "@referredType": "ProductOffering"
          },
          "productOfferingPrice": {
            "@type": "ProductOfferingPriceRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6822",
            "id": "6822",
            "name": "smart speakers 2023 distribution price",
            "@referredType": "ProductOfferingPrice"
          },
          "partyRevSharingAlgorithm": [
            {
              "@type": "PartyRevSharingAlgorithmRef",
              "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4842",
              "id": "4842",
              "name": "distribute charge revenue share calculate policy for smart speakers 2023 distribution price",
              "@referredType": "PartyRevSharingAlgorithm"
            }
          ],
          "money": {
            "unit": "USD",
            "value": 30000
          },
          "status": "Paid",
          "createDate": "2023-03-01T01:16:34.854Z",
          "lastUpdate": "2023-03-10T01:16:34.854Z"
        }
      ],
      "money": {
        "unit": "USD",
        "value": 80000
      },
      "bill": {
        "@type": "CustomerBillRef",
        "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2001",
        "id": "2001",
        "name": "Customer 202302 bill of MyFirstPartner",
        "@referredType": "CustomerBill"
      },
      "payment": {
        "@type": "PaymentRef",
        "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/Payment/5001",
        "id": "5001",
        "name": "Customer 202302 bill payment of MyFirstPartner",
        "@referredType": "Payment"
      },
      "status": "Paid",
      "createDate": "2023-03-01T01:16:34.854Z",
      "lastUpdate": "2023-03-10T01:16:34.854Z"
    },
    {
      "@type": "PartyRevSharingReportItem",
      "id": "3023",
      "partyRevSharingModelItem": {
        "@type": "PartyRevSharingModelItemRef",
        "itemId": "4812",
        "revenueSharingModelId": "4810",
        "revenueSharingModelName": "Revenue Sharing Model of MyFirstPartner",
        "@referredType": "PartyRevSharingModelItem"
      },
      "relatedParty": {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "revenueSharingModelOwner",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
          "id": "2779",
          "name": "Mobi Service Providor",
          "@referredType": "Organization"
        }
      },
      "partyAccount": {
        "@type": "PartyAccountRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2789",
        "id": "2789",
        "name": "Mobi Service Providor Account",
        "@referredType": "PartyAccount",
        "description": "Mobi Service Providor Account for revenue share",
        "status": "active"
      },
      "billPeriod": {
        "startDateTime": "2023-02-01T23:59:59.52Z",
        "endDateTime": "2023-02-31T23:59:59.52Z"
      },
      "sharingReportItemIDetail": [
        {
          "@type": "PartyRevSharingReportItemDetail",
          "id": "3033",
          "partyRevSharingModelInvolPrice": {
            "@type": "PartyRevSharingModelInvolPriceRef",
            "revenueSharingModelId": "4810",
            "revenueSharingModelItemId": "4811",
            "involPriceId": "4830",
            "id": "4830",
            "@referredType": "PartyRevSharingModelInvolPrice"
          },
          "product": [
            {
              "@type": "ProductRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
              "id": "7810",
              "name": "Mobile handset 2023 product of MyFirstPartner",
              "@referredType": "Product"
            }
          ],
          "productOffering": {
            "@type": "ProductOfferingRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
            "id": "6810",
            "name": "Mobile handset 2023",
            "@referredType": "ProductOffering"
          },
          "productOfferingPrice": {
            "@type": "ProductOfferingPriceRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
            "id": "6820",
            "name": "Mobile handset 2023 distribution price",
            "@referredType": "ProductOfferingPrice"
          },
          "partyRevSharingAlgorithm": [
            {
              "@type": "PartyRevSharingAlgorithmRef",
              "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4841",
              "id": "4841",
              "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price of Mobi Service Providor",
              "@referredType": "PartyRevSharingAlgorithm"
            }
          ],
          "money": {
            "unit": "USD",
            "value": 60000
          },
          "status": "Created",
          "createDate": "2023-02-01T01:16:34.854Z",
          "lastUpdate": "2023-02-01T01:16:34.854Z"
        }
      ],
      "money": {
        "unit": "USD",
        "value": 60000
      },
      "bill": {
        "@type": "CustomerBillRef",
        "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2002",
        "id": "2002",
        "name": "Customer 202302 bill of Mobi Service Providor",
        "@referredType": "CustomerBill"
      },
      "status": "Created",
      "createDate": "2023-03-01T01:16:34.854Z",
      "lastUpdate": "2023-03-01T01:16:34.854Z"
    }
  ],
  "money": {
    "unit": "USD",
    "value": 240000
  },
  "createDate": "2023-03-01T01:16:34.854Z",
  "lastUpdate": "2023-08-10T01:16:34.854Z",
  "source": "Adapted from the example payload 'PartyRevSharingReport_partial_update_application_json_example_response' of the TMF737 Revenue Sharing Report Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRevSharingReport/context.jsonld"
  ]
}
```

</details>

#### PartyRevSharingReport NGSI-LD normalized Example

Here is an example of a PartyRevSharingReport in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRevSharingReport:3010",
  "type": "PartyRevSharingReport",
  "tmfType": {
    "type": "Property",
    "value": "PartyRevSharingReport"
  },
  "tmfId": {
    "type": "Property",
    "value": "3010"
  },
  "partyRevSharingModel": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PartyRevSharingModel:4810"
  },
  "partyRevSharingReportItem": {
    "type": "Property",
    "value": [
      {
        "@type": "PartyRevSharingReportItem",
        "id": "3021",
        "partyRevSharingModelItem": {
          "@type": "PartyRevSharingModelItemRef",
          "itemId": "4811",
          "revenueSharingModelId": "4810",
          "revenueSharingModelName": "Revenue Sharing Model of MyFirstPartner",
          "@referredType": "PartyRevSharingModelItem"
        },
        "relatedParty": {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "distributor",
          "partyOrPartyRole": {
            "@type": "PartyRef",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2777",
            "id": "2777",
            "name": "MyFirstPartner",
            "@referredType": "Organization"
          }
        },
        "partyAccount": {
          "@type": "PartyAccountRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2788",
          "id": "2788",
          "name": "MyFirstPartner Account",
          "@referredType": "PartyAccount",
          "description": "MyFirstPartner Account for revenue share",
          "status": "active"
        },
        "billPeriod": {
          "startDateTime": "2023-02-01T23:59:59.52Z",
          "endDateTime": "2023-02-28T23:59:59.52Z"
        },
        "sharingReportItemIDetail": [
          {
            "@type": "PartyRevSharingReportItemDetail",
            "id": "3031",
            "partyRevSharingModelInvolPrice": {
              "@type": "PartyRevSharingModelInvolPriceRef",
              "revenueSharingModelId": "4810",
              "revenueSharingModelItemId": "4811",
              "involPriceId": "4832",
              "id": "4832",
              "@referredType": "PartyRevSharingModelInvolPrice"
            },
            "product": [
              {
                "@type": "ProductRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
                "id": "7810",
                "name": "Mobile handset 2023 product of MyFirstPartner",
                "@referredType": "Product"
              }
            ],
            "productOffering": {
              "@type": "ProductOfferingRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
              "id": "6810",
              "name": "Mobile handset 2023",
              "@referredType": "ProductOffering"
            },
            "productOfferingPrice": {
              "@type": "ProductOfferingPriceRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
              "id": "6820",
              "name": "Mobile handset 2023 distribution price",
              "@referredType": "ProductOfferingPrice"
            },
            "partyRevSharingAlgorithm": [
              {
                "@type": "PartyRevSharingAlgorithmRef",
                "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4840",
                "id": "4840",
                "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price  of MyFirstPartner",
                "@referredType": "PartyRevSharingAlgorithm"
              }
            ],
            "money": {
              "unit": "USD",
              "value": 50000
            },
            "status": "Paid",
            "createDate": "2023-03-01T01:16:34.854Z",
            "lastUpdate": "2023-03-10T01:16:34.854Z"
          },
          {
            "@type": "PartyRevSharingReportItemDetail",
            "id": "3032",
            "partyRevSharingModelInvolPrice": {
              "@type": "PartyRevSharingModelInvolPriceRef",
              "revenueSharingModelId": "4810",
              "revenueSharingModelItemId": "4811",
              "involPriceId": "4831",
              "id": "4831",
              "@referredType": "PartyRevSharingModelInvolPrice"
            },
            "product": [
              {
                "@type": "ProductRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7811",
                "id": "7811",
                "name": "Smart speakers 2023 product of MyFirstPartner",
                "@referredType": "Product"
              }
            ],
            "productOffering": {
              "@type": "ProductOfferingRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6812",
              "id": "6812",
              "name": "smart speakers 2023",
              "@referredType": "ProductOffering"
            },
            "productOfferingPrice": {
              "@type": "ProductOfferingPriceRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6822",
              "id": "6822",
              "name": "smart speakers 2023 distribution price",
              "@referredType": "ProductOfferingPrice"
            },
            "partyRevSharingAlgorithm": [
              {
                "@type": "PartyRevSharingAlgorithmRef",
                "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4842",
                "id": "4842",
                "name": "distribute charge revenue share calculate policy for smart speakers 2023 distribution price",
                "@referredType": "PartyRevSharingAlgorithm"
              }
            ],
            "money": {
              "unit": "USD",
              "value": 30000
            },
            "status": "Paid",
            "createDate": "2023-03-01T01:16:34.854Z",
            "lastUpdate": "2023-03-10T01:16:34.854Z"
          }
        ],
        "money": {
          "unit": "USD",
          "value": 80000
        },
        "bill": {
          "@type": "CustomerBillRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2001",
          "id": "2001",
          "name": "Customer 202302 bill of MyFirstPartner",
          "@referredType": "CustomerBill"
        },
        "payment": {
          "@type": "PaymentRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/Payment/5001",
          "id": "5001",
          "name": "Customer 202302 bill payment of MyFirstPartner",
          "@referredType": "Payment"
        },
        "status": "Paid",
        "createDate": "2023-03-01T01:16:34.854Z",
        "lastUpdate": "2023-03-10T01:16:34.854Z"
      },
      {
        "@type": "PartyRevSharingReportItem",
        "id": "3023",
        "partyRevSharingModelItem": {
          "@type": "PartyRevSharingModelItemRef",
          "itemId": "4812",
          "revenueSharingModelId": "4810",
          "revenueSharingModelName": "Revenue Sharing Model of MyFirstPartner",
          "@referredType": "PartyRevSharingModelItem"
        },
        "relatedParty": {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "revenueSharingModelOwner",
          "partyOrPartyRole": {
            "@type": "PartyRef",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
            "id": "2779",
            "name": "Mobi Service Providor",
            "@referredType": "Organization"
          }
        },
        "partyAccount": {
          "@type": "PartyAccountRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2789",
          "id": "2789",
          "name": "Mobi Service Providor Account",
          "@referredType": "PartyAccount",
          "description": "Mobi Service Providor Account for revenue share",
          "status": "active"
        },
        "billPeriod": {
          "startDateTime": "2023-02-01T23:59:59.52Z",
          "endDateTime": "2023-02-31T23:59:59.52Z"
        },
        "sharingReportItemIDetail": [
          {
            "@type": "PartyRevSharingReportItemDetail",
            "id": "3033",
            "partyRevSharingModelInvolPrice": {
              "@type": "PartyRevSharingModelInvolPriceRef",
              "revenueSharingModelId": "4810",
              "revenueSharingModelItemId": "4811",
              "involPriceId": "4830",
              "id": "4830",
              "@referredType": "PartyRevSharingModelInvolPrice"
            },
            "product": [
              {
                "@type": "ProductRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
                "id": "7810",
                "name": "Mobile handset 2023 product of MyFirstPartner",
                "@referredType": "Product"
              }
            ],
            "productOffering": {
              "@type": "ProductOfferingRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
              "id": "6810",
              "name": "Mobile handset 2023",
              "@referredType": "ProductOffering"
            },
            "productOfferingPrice": {
              "@type": "ProductOfferingPriceRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
              "id": "6820",
              "name": "Mobile handset 2023 distribution price",
              "@referredType": "ProductOfferingPrice"
            },
            "partyRevSharingAlgorithm": [
              {
                "@type": "PartyRevSharingAlgorithmRef",
                "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4841",
                "id": "4841",
                "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price of Mobi Service Providor",
                "@referredType": "PartyRevSharingAlgorithm"
              }
            ],
            "money": {
              "unit": "USD",
              "value": 60000
            },
            "status": "Created",
            "createDate": "2023-02-01T01:16:34.854Z",
            "lastUpdate": "2023-02-01T01:16:34.854Z"
          }
        ],
        "money": {
          "unit": "USD",
          "value": 60000
        },
        "bill": {
          "@type": "CustomerBillRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2002",
          "id": "2002",
          "name": "Customer 202302 bill of Mobi Service Providor",
          "@referredType": "CustomerBill"
        },
        "status": "Created",
        "createDate": "2023-03-01T01:16:34.854Z",
        "lastUpdate": "2023-03-01T01:16:34.854Z"
      }
    ]
  },
  "money": {
    "type": "Property",
    "value": {
      "unit": "USD",
      "value": 240000
    }
  },
  "createDate": {
    "type": "Property",
    "value": "2023-03-01T01:16:34.854Z"
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2023-08-10T01:16:34.854Z"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'PartyRevSharingReport_partial_update_application_json_example_response' of the TMF737 Revenue Sharing Report Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRevSharingReport/context.jsonld"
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

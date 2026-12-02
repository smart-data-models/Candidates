<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CdrTransaction
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A party revenue sharing transaction is a type of transaction which can be used to launch a revenue share between a partner and a service provider or between multiple partners (TM Forum TMF735 CDR Transaction Management 5.0.0, OpenAPI component CdrTransaction; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:CdrTransaction:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CdrTransaction'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'CdrTransaction' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:CdrTransaction:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `relatedParty[array]`: The associated party or partyRole. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/relatedParty](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/relatedParty)
- `state[string]`: Possible values for the state of the Cdr transaction. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/state](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/state)
- `requestedInitialState[string]`: Possible values for the requested initial state of the transaction from client- by default created is considered. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/requestedInitialState](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/requestedInitialState)
- `cancellationDate[date-time]`: Date when the transaction is cancelled. This is used when transaction is cancelled. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/cancellationDate](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/cancellationDate)
- `cancellationReason[string]`: Reason why the transaction is cancelled. This is used when transaction is cancelled. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/cancellationReason](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/cancellationReason)
- `channel[array]`: Related channel to another entity. May be online web, mobile app, social ,etc. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/channel](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/channel)
- `description[string]`: Description of the transaction. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/description](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/description)
- `note[array]`: Extra information about a given entity. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/note](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/note)
- `transactionItem[array]`: An identified part of the transaction. A transaction is decomposed into one or more transaction items. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/transactionItem](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/transactionItem)
- `creationDate[date-time]`: Date and time when the ProductOrder was created. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/creationDate](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/creationDate)
- `completionDate[date-time]`: Date when the ProductOrder was completed. Model: [https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/completionDate](https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/completionDate)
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
CdrTransaction:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:CdrTransaction:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - CdrTransaction
      description: NGSI-LD Entity type. It must be equal to 'CdrTransaction'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''CdrTransaction'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:CdrTransaction:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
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
      minItems: 1
      description: The associated party or partyRole
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/relatedParty
    state:
      enum:
      - charged
      - billed
      - paid
      - completed
      type: string
      description: Possible values for the state of the Cdr transaction
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/state
    requestedInitialState:
      default: created
      enum:
      - charged
      type: string
      description: Possible values for the requested initial state of the transaction from client- by default created is considered
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/requestedInitialState
    cancellationDate:
      type: string
      format: date-time
      description: Date when the transaction is cancelled. This is used when transaction is cancelled.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/cancellationDate
    cancellationReason:
      type: string
      description: Reason why the transaction is cancelled. This is used when transaction is cancelled.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/cancellationReason
    channel:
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
            type: string
          channel:
            type: object
            description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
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
      description: Related channel to another entity. May be online web, mobile app, social ,etc.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/channel
    description:
      type: string
      description: Description of the transaction
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/description
    note:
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
            description: Identifier of the note within its containing entity
            examples:
            - afa9-3d90aaa8da0f
          author:
            type: string
            description: Author of the note
            examples:
            - Mr. N. Bene
          date:
            type: string
            format: date-time
            description: Date of the note
            examples:
            - '2020-11-20T08:00:00Z'
          text:
            type: string
            description: Text of the note
            examples:
            - This is important
      description: Extra information about a given entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/note
    transactionItem:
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
        - action:
            enum:
            - add
            - modify
            - delete
            - noChange
            type: string
            description: action to be performed on the entity managed by the item
          cdr:
            type: array
            items:
              type: object
              description: An occurrence of employing a product for its intended purpose with all rating details
              properties:
                cdrDate:
                  type: string
                  format: date-time
                  description: Date of cdr
                  examples:
                  - '2020-09-21T09:13:16-07:00'
                description:
                  type: string
                  description: Description of cdr
                  examples:
                  - Voicemail Retrieval
                status:
                  enum:
                  - settlement
                  - charging
                  - charged
                  type: string
                  description: Possible values for the status of the Cdr
                cdrType:
                  type: string
                  description: Type of cdr
                cdrCharacteristic:
                  type: array
                  items:
                    type: object
                    description: Provides the value of a given characteristic
                    allOf:
                    - {}
                cdrDirectionType:
                  enum:
                  - charge
                  - refund
                  type: string
                  description: Possible values for the Direction of the Cdr
                  minItems: 1
                relatedParty:
                  allOf:
                  - $ref: '#/$defs/Extensible'
                  - type: object
                    description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
                    properties:
                      role:
                        description: Role played by the related party or party role in the context of the specific entity it is linked to. Such as 'initiator', 'customer', 'salesAgent', 'user'
                        type: string
                      partyOrPartyRole:
                        $ref: '#/$defs/PartyRefOrPartyRoleRef'
                  minItems: 1
                ratedCdr:
                  type: array
                  items:
                    type: object
                    description: An occurrence of employing a cdr for its intended purpose with all rating details
                    properties:
                      isBilled:
                        type: boolean
                        description: Boolean indicating if usage have been billed or not
                      offerTariffType:
                        type: string
                        description: Type of tariff applied
                      ratingAmountType:
                        type: string
                        description: Type of amount
                      ratingDate:
                        type: string
                        format: date-time
                        description: Date of usage rating
                      isTaxExempt:
                        type: boolean
                        description: Indicates if the rated amount is exempt of tax
                      productRef:
                        $ref: '#/$defs/ProductRef'
                      taxExcludedRatingAmount:
                        $ref: '#/$defs/Money'
                      taxIncludedRatingAmount:
                        $ref: '#/$defs/Money'
                      taxRate:
                        type: number
                        format: float
                        description: Tax rate
                isBilled:
                  type: boolean
                  description: Boolean indicating if usage have been billed or not
                offerTariffType:
                  type: string
                  description: Type of tariff applied
                ratingAmountType:
                  type: string
                  description: Type of amount
                amount:
                  type: object
                  description: A base / value business entity used to represent money
                  properties:
                    unit: {}
                    value: {}
                ratingDate:
                  type: string
                  format: date-time
                  description: Date of usage rating
                isTaxExempt:
                  type: boolean
                  description: Indicates if the rated amount is exempt of tax
                productRef:
                  type: object
                  description: A Product reference
                  allOf:
                  - $ref: '#/$defs/Extensible'
                  - $ref: '#/$defs/EntityRef'
                taxExcludedRatingAmount:
                  type: object
                  description: A base / value business entity used to represent money
                  properties:
                    unit: {}
                    value: {}
                taxIncludedRatingAmount:
                  type: object
                  description: A base / value business entity used to represent money
                  properties:
                    unit: {}
                    value: {}
                taxRate:
                  type: number
                  format: float
                  description: Tax rate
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
          bill:
            type: array
            items:
              type: object
              description: Bill reference.
              allOf:
              - allOf:
                - {}
                - {}
                - {}
            description: The bills related to this report item
          payment:
            type: array
            items:
              type: object
              description: If an immediate payment has been done at the product order submission, the payment information are captured and stored (as a reference) in the order.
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
                - {}
                - {}
                - {}
            description: The payments related to this report item
          state:
            enum:
            - charged
            - billed
            - paid
            - completed
            type: string
            description: Possible values for the state of the party revenue sharing transaction
          id:
            type: string
            description: Identifier of the transaction item (generally it is a sequence number 01, 02, 03, ...)
      minItems: 1
      description: An identified part of the transaction. A transaction is decomposed into one or more transaction items.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/transactionItem
    creationDate:
      type: string
      format: date-time
      description: Date and time when the ProductOrder was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/creationDate
    completionDate:
      type: string
      format: date-time
      description: Date when the ProductOrder was completed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF735_CDRTransactionManagement/blob/v5.0.0/TMF735-CDR_Transaction_Management-v5.0.0.oas.yaml#/components/schemas/CdrTransaction/properties/completionDate
  type: object
  description: A party revenue sharing transaction is a type of transaction which can be used to launch a revenue share between a partner and a service provider or between multiple partners (TM Forum TMF735 CDR Transaction Management 5.0.0, OpenAPI component CdrTransaction; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CdrTransaction/schema.json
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

#### CdrTransaction NGSI-v2 key-values Example

Here is an example of a CdrTransaction in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CdrTransaction:1810",
  "type": "CdrTransaction",
  "tmfType": "CdrTransaction",
  "tmfId": "1810",
  "relatedParty": [
    {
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
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "revenueSharingModelOwner",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
        "id": "2779",
        "name": "Mobi Service Providor",
        "@referredType": "Organization"
      }
    }
  ],
  "state": "charged",
  "requestedInitialState": "charged",
  "channel": [
    {
      "@type": "RelatedChannel",
      "role": "revenueSharingDepartment",
      "channel": {
        "@type": "ChannelRef",
        "href": "https://mycsp.com:8080/tmf-api/channelManagement/v5/channel/1777",
        "id": "1777",
        "name": "revenue sharing department",
        "@referredType": "Channel"
      }
    }
  ],
  "description": "the transaction of MyFirstPartner revenue share",
  "transactionItem": [
    {
      "@type": "CdrTransactionItem",
      "state": "billed",
      "id": "18101",
      "action": "add",
      "cdr": [
        {
          "cdrDate": "2020-09-21T09:13:16-07:00",
          "description": "Mobile handset 2023 distribution price",
          "status": "charged",
          "id": "181011",
          "cdrType": "revenue share",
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
          "isBilled": true,
          "productRef": {
            "@type": "ProductRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
            "id": "7810",
            "name": "Mobile handset 2023 product of MyFirstPartner",
            "@referredType": "Product"
          },
          "taxExcludedRatingAmount": {
            "unit": "USD",
            "value": 0
          },
          "taxIncludedRatingAmount": {
            "unit": "USD",
            "value": 0
          },
          "taxRate": 0,
          "amount": {
            "unit": "USD",
            "value": 50000
          }
        }
      ],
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
      "bill": [
        {
          "@type": "CustomerBillRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2001",
          "id": "2001",
          "name": "Customer 202302 bill of MyFirstPartner",
          "@referredType": "CustomerBill"
        }
      ],
      "payment": [
        {
          "@type": "PaymentRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/Payment/5001",
          "id": "5001",
          "name": "Customer 202302 bill payment of MyFirstPartner",
          "@referredType": "Payment"
        }
      ]
    },
    {
      "@type": "CdrTransactionItem",
      "state": "billed",
      "id": "18102",
      "action": "add",
      "cdr": [
        {
          "cdrDate": "2020-09-21T09:13:16-07:00",
          "description": "smart speakers 2023 distribution price",
          "status": "charged",
          "id": "181021",
          "cdrType": "revenue share",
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
          "isBilled": true,
          "productRef": {
            "@type": "ProductRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7811",
            "id": "7811",
            "name": "Smart speakers 2023 product of MyFirstPartner",
            "@referredType": "Product"
          },
          "taxExcludedRatingAmount": {
            "unit": "USD",
            "value": 0
          },
          "taxIncludedRatingAmount": {
            "unit": "USD",
            "value": 0
          },
          "taxRate": 0,
          "amount": {
            "unit": "USD",
            "value": 30000
          }
        }
      ],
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
      "bill": [
        {
          "@type": "CustomerBillRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2001",
          "id": "2001",
          "name": "Customer 202302 bill of MyFirstPartner",
          "@referredType": "CustomerBill"
        }
      ],
      "payment": [
        {
          "@type": "PaymentRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/Payment/5001",
          "id": "5001",
          "name": "Customer 202302 bill payment of MyFirstPartner",
          "@referredType": "Payment"
        }
      ]
    },
    {
      "@type": "CdrTransactionItem",
      "state": "billed",
      "id": "18103",
      "action": "add",
      "cdr": [
        {
          "cdrDate": "2020-09-21T09:13:16-07:00",
          "description": "Mobile handset 2023 distribution price",
          "status": "charged",
          "id": "181031",
          "cdrType": "revenue share",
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
          "isBilled": true,
          "productRef": {
            "@type": "ProductRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
            "id": "7810",
            "name": "Mobile handset 2023 product of MyFirstPartner",
            "@referredType": "Product"
          },
          "taxExcludedRatingAmount": {
            "unit": "USD",
            "value": 0
          },
          "taxIncludedRatingAmount": {
            "unit": "USD",
            "value": 0
          },
          "taxRate": 0,
          "amount": {
            "unit": "USD",
            "value": 60000
          }
        }
      ],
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
      "bill": [
        {
          "@type": "CustomerBillRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2002",
          "id": "2002",
          "name": "Customer 202302 bill of MyFirstPartner",
          "@referredType": "CustomerBill"
        }
      ]
    }
  ],
  "creationDate": "2023-03-10T07:37:23.112Z",
  "completionDate": "2023-03-10T07:37:23.112Z",
  "source": "Adapted from the example payload 'cdr_transaction_retrieve_example_response' of the TMF735 CDR Transaction Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### CdrTransaction NGSI-v2 normalized Example

Here is an example of a CdrTransaction in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CdrTransaction:1810",
  "type": "CdrTransaction",
  "tmfType": {
    "type": "Text",
    "value": "CdrTransaction"
  },
  "tmfId": {
    "type": "Text",
    "value": "1810"
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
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
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "revenueSharingModelOwner",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
          "id": "2779",
          "name": "Mobi Service Providor",
          "@referredType": "Organization"
        }
      }
    ]
  },
  "state": {
    "type": "Text",
    "value": "charged"
  },
  "requestedInitialState": {
    "type": "Text",
    "value": "charged"
  },
  "channel": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "RelatedChannel",
        "role": "revenueSharingDepartment",
        "channel": {
          "@type": "ChannelRef",
          "href": "https://mycsp.com:8080/tmf-api/channelManagement/v5/channel/1777",
          "id": "1777",
          "name": "revenue sharing department",
          "@referredType": "Channel"
        }
      }
    ]
  },
  "description": {
    "type": "Text",
    "value": "the transaction of MyFirstPartner revenue share"
  },
  "transactionItem": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "CdrTransactionItem",
        "state": "billed",
        "id": "18101",
        "action": "add",
        "cdr": [
          {
            "cdrDate": "2020-09-21T09:13:16-07:00",
            "description": "Mobile handset 2023 distribution price",
            "status": "charged",
            "id": "181011",
            "cdrType": "revenue share",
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
            "isBilled": true,
            "productRef": {
              "@type": "ProductRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
              "id": "7810",
              "name": "Mobile handset 2023 product of MyFirstPartner",
              "@referredType": "Product"
            },
            "taxExcludedRatingAmount": {
              "unit": "USD",
              "value": 0
            },
            "taxIncludedRatingAmount": {
              "unit": "USD",
              "value": 0
            },
            "taxRate": 0,
            "amount": {
              "unit": "USD",
              "value": 50000
            }
          }
        ],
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
        "bill": [
          {
            "@type": "CustomerBillRef",
            "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2001",
            "id": "2001",
            "name": "Customer 202302 bill of MyFirstPartner",
            "@referredType": "CustomerBill"
          }
        ],
        "payment": [
          {
            "@type": "PaymentRef",
            "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/Payment/5001",
            "id": "5001",
            "name": "Customer 202302 bill payment of MyFirstPartner",
            "@referredType": "Payment"
          }
        ]
      },
      {
        "@type": "CdrTransactionItem",
        "state": "billed",
        "id": "18102",
        "action": "add",
        "cdr": [
          {
            "cdrDate": "2020-09-21T09:13:16-07:00",
            "description": "smart speakers 2023 distribution price",
            "status": "charged",
            "id": "181021",
            "cdrType": "revenue share",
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
            "isBilled": true,
            "productRef": {
              "@type": "ProductRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7811",
              "id": "7811",
              "name": "Smart speakers 2023 product of MyFirstPartner",
              "@referredType": "Product"
            },
            "taxExcludedRatingAmount": {
              "unit": "USD",
              "value": 0
            },
            "taxIncludedRatingAmount": {
              "unit": "USD",
              "value": 0
            },
            "taxRate": 0,
            "amount": {
              "unit": "USD",
              "value": 30000
            }
          }
        ],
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
        "bill": [
          {
            "@type": "CustomerBillRef",
            "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2001",
            "id": "2001",
            "name": "Customer 202302 bill of MyFirstPartner",
            "@referredType": "CustomerBill"
          }
        ],
        "payment": [
          {
            "@type": "PaymentRef",
            "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/Payment/5001",
            "id": "5001",
            "name": "Customer 202302 bill payment of MyFirstPartner",
            "@referredType": "Payment"
          }
        ]
      },
      {
        "@type": "CdrTransactionItem",
        "state": "billed",
        "id": "18103",
        "action": "add",
        "cdr": [
          {
            "cdrDate": "2020-09-21T09:13:16-07:00",
            "description": "Mobile handset 2023 distribution price",
            "status": "charged",
            "id": "181031",
            "cdrType": "revenue share",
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
            "isBilled": true,
            "productRef": {
              "@type": "ProductRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
              "id": "7810",
              "name": "Mobile handset 2023 product of MyFirstPartner",
              "@referredType": "Product"
            },
            "taxExcludedRatingAmount": {
              "unit": "USD",
              "value": 0
            },
            "taxIncludedRatingAmount": {
              "unit": "USD",
              "value": 0
            },
            "taxRate": 0,
            "amount": {
              "unit": "USD",
              "value": 60000
            }
          }
        ],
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
        "bill": [
          {
            "@type": "CustomerBillRef",
            "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2002",
            "id": "2002",
            "name": "Customer 202302 bill of MyFirstPartner",
            "@referredType": "CustomerBill"
          }
        ]
      }
    ]
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2023-03-10T07:37:23.112Z"
  },
  "completionDate": {
    "type": "DateTime",
    "value": "2023-03-10T07:37:23.112Z"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'cdr_transaction_retrieve_example_response' of the TMF735 CDR Transaction Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### CdrTransaction NGSI-LD key-values Example

Here is an example of a CdrTransaction in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CdrTransaction:1810",
  "type": "CdrTransaction",
  "tmfType": "CdrTransaction",
  "tmfId": "1810",
  "relatedParty": [
    {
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
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "revenueSharingModelOwner",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
        "id": "2779",
        "name": "Mobi Service Providor",
        "@referredType": "Organization"
      }
    }
  ],
  "state": "charged",
  "requestedInitialState": "charged",
  "channel": [
    {
      "@type": "RelatedChannel",
      "role": "revenueSharingDepartment",
      "channel": {
        "@type": "ChannelRef",
        "href": "https://mycsp.com:8080/tmf-api/channelManagement/v5/channel/1777",
        "id": "1777",
        "name": "revenue sharing department",
        "@referredType": "Channel"
      }
    }
  ],
  "description": "the transaction of MyFirstPartner revenue share",
  "transactionItem": [
    {
      "@type": "CdrTransactionItem",
      "state": "billed",
      "id": "18101",
      "action": "add",
      "cdr": [
        {
          "cdrDate": "2020-09-21T09:13:16-07:00",
          "description": "Mobile handset 2023 distribution price",
          "status": "charged",
          "id": "181011",
          "cdrType": "revenue share",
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
          "isBilled": true,
          "productRef": {
            "@type": "ProductRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
            "id": "7810",
            "name": "Mobile handset 2023 product of MyFirstPartner",
            "@referredType": "Product"
          },
          "taxExcludedRatingAmount": {
            "unit": "USD",
            "value": 0
          },
          "taxIncludedRatingAmount": {
            "unit": "USD",
            "value": 0
          },
          "taxRate": 0,
          "amount": {
            "unit": "USD",
            "value": 50000
          }
        }
      ],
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
      "bill": [
        {
          "@type": "CustomerBillRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2001",
          "id": "2001",
          "name": "Customer 202302 bill of MyFirstPartner",
          "@referredType": "CustomerBill"
        }
      ],
      "payment": [
        {
          "@type": "PaymentRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/Payment/5001",
          "id": "5001",
          "name": "Customer 202302 bill payment of MyFirstPartner",
          "@referredType": "Payment"
        }
      ]
    },
    {
      "@type": "CdrTransactionItem",
      "state": "billed",
      "id": "18102",
      "action": "add",
      "cdr": [
        {
          "cdrDate": "2020-09-21T09:13:16-07:00",
          "description": "smart speakers 2023 distribution price",
          "status": "charged",
          "id": "181021",
          "cdrType": "revenue share",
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
          "isBilled": true,
          "productRef": {
            "@type": "ProductRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7811",
            "id": "7811",
            "name": "Smart speakers 2023 product of MyFirstPartner",
            "@referredType": "Product"
          },
          "taxExcludedRatingAmount": {
            "unit": "USD",
            "value": 0
          },
          "taxIncludedRatingAmount": {
            "unit": "USD",
            "value": 0
          },
          "taxRate": 0,
          "amount": {
            "unit": "USD",
            "value": 30000
          }
        }
      ],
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
      "bill": [
        {
          "@type": "CustomerBillRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2001",
          "id": "2001",
          "name": "Customer 202302 bill of MyFirstPartner",
          "@referredType": "CustomerBill"
        }
      ],
      "payment": [
        {
          "@type": "PaymentRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/Payment/5001",
          "id": "5001",
          "name": "Customer 202302 bill payment of MyFirstPartner",
          "@referredType": "Payment"
        }
      ]
    },
    {
      "@type": "CdrTransactionItem",
      "state": "billed",
      "id": "18103",
      "action": "add",
      "cdr": [
        {
          "cdrDate": "2020-09-21T09:13:16-07:00",
          "description": "Mobile handset 2023 distribution price",
          "status": "charged",
          "id": "181031",
          "cdrType": "revenue share",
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
          "isBilled": true,
          "productRef": {
            "@type": "ProductRef",
            "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
            "id": "7810",
            "name": "Mobile handset 2023 product of MyFirstPartner",
            "@referredType": "Product"
          },
          "taxExcludedRatingAmount": {
            "unit": "USD",
            "value": 0
          },
          "taxIncludedRatingAmount": {
            "unit": "USD",
            "value": 0
          },
          "taxRate": 0,
          "amount": {
            "unit": "USD",
            "value": 60000
          }
        }
      ],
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
      "bill": [
        {
          "@type": "CustomerBillRef",
          "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2002",
          "id": "2002",
          "name": "Customer 202302 bill of MyFirstPartner",
          "@referredType": "CustomerBill"
        }
      ]
    }
  ],
  "creationDate": "2023-03-10T07:37:23.112Z",
  "completionDate": "2023-03-10T07:37:23.112Z",
  "source": "Adapted from the example payload 'cdr_transaction_retrieve_example_response' of the TMF735 CDR Transaction Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CdrTransaction/context.jsonld"
  ]
}
```

</details>

#### CdrTransaction NGSI-LD normalized Example

Here is an example of a CdrTransaction in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CdrTransaction:1810",
  "type": "CdrTransaction",
  "tmfType": {
    "type": "Property",
    "value": "CdrTransaction"
  },
  "tmfId": {
    "type": "Property",
    "value": "1810"
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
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
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "revenueSharingModelOwner",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
          "id": "2779",
          "name": "Mobi Service Providor",
          "@referredType": "Organization"
        }
      }
    ]
  },
  "state": {
    "type": "Property",
    "value": "charged"
  },
  "requestedInitialState": {
    "type": "Property",
    "value": "charged"
  },
  "channel": {
    "type": "Property",
    "value": [
      {
        "@type": "RelatedChannel",
        "role": "revenueSharingDepartment",
        "channel": {
          "@type": "ChannelRef",
          "href": "https://mycsp.com:8080/tmf-api/channelManagement/v5/channel/1777",
          "id": "1777",
          "name": "revenue sharing department",
          "@referredType": "Channel"
        }
      }
    ]
  },
  "description": {
    "type": "Property",
    "value": "the transaction of MyFirstPartner revenue share"
  },
  "transactionItem": {
    "type": "Property",
    "value": [
      {
        "@type": "CdrTransactionItem",
        "state": "billed",
        "id": "18101",
        "action": "add",
        "cdr": [
          {
            "cdrDate": "2020-09-21T09:13:16-07:00",
            "description": "Mobile handset 2023 distribution price",
            "status": "charged",
            "id": "181011",
            "cdrType": "revenue share",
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
            "isBilled": true,
            "productRef": {
              "@type": "ProductRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
              "id": "7810",
              "name": "Mobile handset 2023 product of MyFirstPartner",
              "@referredType": "Product"
            },
            "taxExcludedRatingAmount": {
              "unit": "USD",
              "value": 0
            },
            "taxIncludedRatingAmount": {
              "unit": "USD",
              "value": 0
            },
            "taxRate": 0,
            "amount": {
              "unit": "USD",
              "value": 50000
            }
          }
        ],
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
        "bill": [
          {
            "@type": "CustomerBillRef",
            "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2001",
            "id": "2001",
            "name": "Customer 202302 bill of MyFirstPartner",
            "@referredType": "CustomerBill"
          }
        ],
        "payment": [
          {
            "@type": "PaymentRef",
            "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/Payment/5001",
            "id": "5001",
            "name": "Customer 202302 bill payment of MyFirstPartner",
            "@referredType": "Payment"
          }
        ]
      },
      {
        "@type": "CdrTransactionItem",
        "state": "billed",
        "id": "18102",
        "action": "add",
        "cdr": [
          {
            "cdrDate": "2020-09-21T09:13:16-07:00",
            "description": "smart speakers 2023 distribution price",
            "status": "charged",
            "id": "181021",
            "cdrType": "revenue share",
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
            "isBilled": true,
            "productRef": {
              "@type": "ProductRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7811",
              "id": "7811",
              "name": "Smart speakers 2023 product of MyFirstPartner",
              "@referredType": "Product"
            },
            "taxExcludedRatingAmount": {
              "unit": "USD",
              "value": 0
            },
            "taxIncludedRatingAmount": {
              "unit": "USD",
              "value": 0
            },
            "taxRate": 0,
            "amount": {
              "unit": "USD",
              "value": 30000
            }
          }
        ],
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
        "bill": [
          {
            "@type": "CustomerBillRef",
            "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2001",
            "id": "2001",
            "name": "Customer 202302 bill of MyFirstPartner",
            "@referredType": "CustomerBill"
          }
        ],
        "payment": [
          {
            "@type": "PaymentRef",
            "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/Payment/5001",
            "id": "5001",
            "name": "Customer 202302 bill payment of MyFirstPartner",
            "@referredType": "Payment"
          }
        ]
      },
      {
        "@type": "CdrTransactionItem",
        "state": "billed",
        "id": "18103",
        "action": "add",
        "cdr": [
          {
            "cdrDate": "2020-09-21T09:13:16-07:00",
            "description": "Mobile handset 2023 distribution price",
            "status": "charged",
            "id": "181031",
            "cdrType": "revenue share",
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
            "isBilled": true,
            "productRef": {
              "@type": "ProductRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/Product/7810",
              "id": "7810",
              "name": "Mobile handset 2023 product of MyFirstPartner",
              "@referredType": "Product"
            },
            "taxExcludedRatingAmount": {
              "unit": "USD",
              "value": 0
            },
            "taxIncludedRatingAmount": {
              "unit": "USD",
              "value": 0
            },
            "taxRate": 0,
            "amount": {
              "unit": "USD",
              "value": 60000
            }
          }
        ],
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
        "bill": [
          {
            "@type": "CustomerBillRef",
            "href": "https://mycsp.com:8080/tmf-api/CustomerManagement/v5/CustomerBill/2002",
            "id": "2002",
            "name": "Customer 202302 bill of MyFirstPartner",
            "@referredType": "CustomerBill"
          }
        ]
      }
    ]
  },
  "creationDate": {
    "type": "Property",
    "value": "2023-03-10T07:37:23.112Z"
  },
  "completionDate": {
    "type": "Property",
    "value": "2023-03-10T07:37:23.112Z"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'cdr_transaction_retrieve_example_response' of the TMF735 CDR Transaction Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CdrTransaction/context.jsonld"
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

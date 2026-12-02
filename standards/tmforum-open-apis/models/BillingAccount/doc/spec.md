<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: BillingAccount
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A party account used for billing purposes. It includes a description of the bill structure (frequency, presentation media, format and so on). It is a specialization of entity PartyAccount. (TM Forum TMF666 Account Management 5.0.0, OpenAPI component BillingAccount; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:BillingAccount:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'BillingAccount'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'BillingAccount' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:BillingAccount:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `creditLimit[object]`: A base / value business entity used to represent money. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/creditLimit](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/creditLimit)
  - `unit[string]`: Currency (ISO4217 norm uses 3 letters to define the currency)
  - `value[float]`: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
- `description[string]`: Detailed description of the account. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/description](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/description)
- `lastUpdate[date-time]`: The date and time that the account was last updated. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/lastUpdate](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/lastUpdate)
- `name[string]`: Name of the account. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/name](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/name)
- `state[string]`: Contains the lifecycle state such as: Active, Closed, Suspended and so on. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/state](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/state)
- `accountType[string]`: A categorization of an account, such as individual, joint, and so forth, whose instances share some of the same characteristics. Note: for flexibility we use a String here but an implementation may use an enumeration with a limited list of valid values. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/accountType](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/accountType)
- `relatedParty[array]`: List of parties that have some relationship with the account, for example the customer to whom the account belongs. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/relatedParty](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/relatedParty)
- `taxExemption[array]`: List of tax exemptions that can be applied when calculating charges levied to the account. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/taxExemption](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/taxExemption)
- `contact[array]`: List of people who could be contacted regarding the account, for example the accountant who authorizes payments. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/contact](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/contact)
- `accountBalance[array]`: List of balances for the account, for example regular postpaid balance, deposit balance, write-off balance. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/accountBalance](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/accountBalance)
- `accountRelationship[array]`: List of balances related to the account. For example a list of billing accounts that contribute to a financial account. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/accountRelationship](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/accountRelationship)
- `paymentStatus[string]`: The condition of the account, such as due, paid, in arrears. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/paymentStatus](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/paymentStatus)
- `billStructure[*]`: The structure of the bill for party accounts (billing or settlement). Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/billStructure](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/billStructure)
- `paymentPlan[array]`: A list of payment plans that are active or expired for the account, for example if the customer had difficulty in paying. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/paymentPlan](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/paymentPlan)
- `financialAccount[uri]`: AccountReceivable reference. An account of money owed by a party to another entity in exchange for goods or services that have been delivered or used. An account receivable aggregates the amounts of one or more party accounts (billing or settlement) owned by a given party. In TMF this is a FinancialAccountRef object; here the NGSI-LD id of the referenced FinancialAccount entity (urn:ngsi-ld:FinancialAccount:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/financialAccount](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/financialAccount)
- `defaultPaymentMethod[uri]`: PaymentMethod reference. A payment method defines a specific mean of payment (e.g direct debit). In TMF this is a PaymentMethodRef object; here the NGSI-LD id of the referenced PaymentMethod entity (urn:ngsi-ld:PaymentMethod:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/defaultPaymentMethod](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/defaultPaymentMethod)
- `ratingType[string]`: Indicates whether the account follows a specific payment option such as prepaid or postpaid. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingAccount/properties/ratingType](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingAccount/properties/ratingType)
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
BillingAccount:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:BillingAccount:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - BillingAccount
      description: NGSI-LD Entity type. It must be equal to 'BillingAccount'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''BillingAccount'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:BillingAccount:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    creditLimit:
      type: object
      description: A base / value business entity used to represent money
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/creditLimit
      properties:
        unit:
          type: string
          description: Currency (ISO4217 norm uses 3 letters to define the currency)
        value:
          type: number
          format: float
          description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
    description:
      type: string
      description: Detailed description of the account
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/description
    lastUpdate:
      type: string
      format: date-time
      description: The date and time that the account was last updated
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/lastUpdate
    name:
      type: string
      description: Name of the account
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/name
    state:
      type: string
      description: 'Contains the lifecycle state such as: Active, Closed, Suspended and so on.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/state
    accountType:
      type: string
      description: 'A categorization of an account, such as individual, joint, and so forth, whose instances share some of the same characteristics. Note: for flexibility we use a String here but an implementation may use an enumeration with a limited list of valid values.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/accountType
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
      description: List of parties that have some relationship with the account, for example the customer to whom the account belongs
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/relatedParty
    taxExemption:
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
            description: Identifier of the tax exemption within list of the exemptions
          taxDefinition:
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
                  description: Unique identifier of the tax.
                name:
                  type: string
                  description: Tax name.
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties: {}
                jurisdictionName:
                  type: string
                  description: Name of the jurisdiction that levies the tax
                  examples:
                  - USA
                jurisdictionLevel:
                  type: string
                  description: Level of the jurisdiction that levies the tax
                  examples:
                  - Country
                taxType:
                  type: string
                  description: Type of the tax.
                  examples:
                  - VAT
            description: A list of taxes that are covered by the exemption, e.g. City Tax, State Tax. The definition would include the exemption (e.g. for a rate exemption 0% would be a full exemption, 5% could be a partial exemption if the actual rate was 10%).
          validFor:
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
          certificateNumber:
            type: string
            description: Identifier of a document that shows proof of exemption from taxes for the taxing jurisdiction
          issuingJurisdiction:
            type: string
            description: Name of the jurisdiction that issued the exemption
            examples:
            - USA
          reason:
            type: string
            description: Reason for the tax exemption
          attachment:
            type: object
            description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself
            anyOf:
            - allOf:
              - $ref: '#/$defs/Entity'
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
                  $ref: '#/$defs/Quantity'
                validFor:
                  $ref: '#/$defs/TimePeriod'
                attachmentType:
                  type: string
                  description: a business characterization of the purpose of the attachment, for example logo, instructionManual, contractCopy
                mimeType:
                  type: string
                  description: a technical characterization of the attachment content format using IETF Mime Types
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - description:
                  type: string
                  description: A narrative text describing the content of the attachment
                url:
                  description: Link to the attachment media/content
                  type: string
      description: List of tax exemptions that can be applied when calculating charges levied to the account.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/taxExemption
    contact:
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
            description: Identifier of the contact within list of the contacts (for entities with list)
          contactName:
            type: string
            description: A displayable name for that contact
          contactType:
            type: string
            description: Type of contact (primary, secondary...)
          partyRoleType:
            type: string
            description: Identifies what kind of party role type is linked to the contact (a account manager...)
          validFor:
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
          contactMedium:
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
                  description: Identifier for this contact medium.
                preferred:
                  type: boolean
                  description: If true, indicates that is the preferred contact medium
                contactType:
                  type: string
                  description: Type of the contact medium to qualifiy it like pro email / personal email. This is not used to define the contact medium used.
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties: {}
            description: List of contact mediums for the contact, such as mobile phone number, email addreess, etc.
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
      description: List of people who could be contacted regarding the account, for example the accountant who authorizes payments
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/contact
    accountBalance:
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
            description: Identifier of the balance within list of the balances (for entities with list)
          amount:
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
          balanceType:
            type: string
            description: 'Type of the balance : deposit balance, disputed balance, loyalty balance, receivable balance...'
          validFor:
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
      description: List of balances for the account, for example regular postpaid balance, deposit balance, write-off balance.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/accountBalance
    accountRelationship:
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
        - relationshipType:
            type: string
            description: Type of relationship
          validFor:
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
          account:
            type: object
            description: Account reference. A account may be a party account or a financial account.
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
      description: List of balances related to the account. For example a list of billing accounts that contribute to a financial account
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Account/properties/accountRelationship
    paymentStatus:
      type: string
      description: The condition of the account, such as due, paid, in arrears.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/paymentStatus
    billStructure:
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
      - presentationMedia:
          type: array
          items:
            type: object
            description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the BillPresentationMedia entity and not the BillPresentationMediaRefOrValue class itself
            anyOf:
            - allOf:
              - $ref: '#/$defs/Entity'
              - name:
                  type: string
                  description: A short descriptive name
                description:
                  type: string
                  description: An explanatory text describing this bill presentation media
            - type: object
              description: PresentationMedia reference. A mean of communicating a bill, supported by the associated bill format. For example, post mail, email, web page.
              allOf:
              - $ref: '#/$defs/EntityRef'
        format:
          type: object
          description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the BillFormat entity and not the BillFormatRefOrValue class itself
          anyOf:
          - allOf:
            - $ref: '#/$defs/Entity'
            - name:
                type: string
                description: A short descriptive name
              description:
                type: string
                description: An explanatory text for this bill format
          - type: object
            description: BillFormat reference. A bill format is a description of the way in which a bill is presented.
            allOf:
            - $ref: '#/$defs/EntityRef'
        cycleSpecification:
          type: object
          description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the BillingCycleSpecification entity and not the BillingCycleSpecificationRefOrValue class itself
          anyOf:
          - allOf:
            - $ref: '#/$defs/Entity'
            - name:
                type: string
                description: A short descriptive name
              billingDateShift:
                type: integer
                description: An offset of a billing/settlement date. The offset is expressed as number of days with regard to the start of the billing/settlement period.
              billingPeriod:
                type: string
                description: 'A billing time period. It can be recurring, for example: week, month, quarter of year, year .'
              chargeDateOffset:
                type: integer
                description: An offset of a date through which charges previously received by the billing system will appear on the bill. The offset is expressed as number of days with regard to the start of the BillingPeriod.
              creditDateOffset:
                type: integer
                description: An offset of a date through which credits previously received by the billing system will appear on the bill. The offset is expressed as number of days with regard to the start of the BillingPeriod.
              description:
                type: string
                description: An explanation regarding this billing cycle specification
              frequency:
                type: string
                description: Frequency of the billing cycle (monthly for instance)
              mailingDateOffset:
                type: integer
                description: An offset of a customer bill mailing date. The offset is expressed as number of days with regard to the start of the BillingPeriod.
              paymentDueDateOffset:
                type: integer
                description: An offset of a payment due date. The offset is expressed as number of days with regard to the start of the BillingPeriod.
              validFor:
                $ref: '#/$defs/TimePeriod'
          - type: object
            description: BillingCycleSpecification reference. A description of when to initiate a billing cycle and the various sub steps of a billing cycle.
            allOf:
            - $ref: '#/$defs/EntityRef'
      description: The structure of the bill for party accounts (billing or settlement).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/billStructure
    paymentPlan:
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
            description: Identifier of the plan within list of the plans (for entities with list)
          numberOfPayments:
            type: integer
            description: Number of payments used to spread the global payment
          paymentFrequency:
            type: string
            description: Frequency of the payments, such as monthly and bimonthly
          priority:
            type: integer
            description: Priority of the payment plan
          status:
            type: string
            description: Status of the payment plan (effective, ineffective)
          totalAmount:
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
          planType:
            type: string
            description: Type of payment plan
          validFor:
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
          paymentMethod:
            type: object
            description: PaymentMethod reference. A payment method defines a specific mean of payment (e.g direct debit).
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
      description: A list of payment plans that are active or expired for the account, for example if the customer had difficulty in paying
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/paymentPlan
    financialAccount:
      type: string
      format: uri
      description: AccountReceivable reference. An account of money owed by a party to another entity in exchange for goods or services that have been delivered or used. An account receivable aggregates the amounts of one or more party accounts (billing or settlement) owned by a given party. In TMF this is a FinancialAccountRef object; here the NGSI-LD id of the referenced FinancialAccount entity (urn:ngsi-ld:FinancialAccount:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/financialAccount
    defaultPaymentMethod:
      type: string
      format: uri
      description: PaymentMethod reference. A payment method defines a specific mean of payment (e.g direct debit). In TMF this is a PaymentMethodRef object; here the NGSI-LD id of the referenced PaymentMethod entity (urn:ngsi-ld:PaymentMethod:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/PartyAccount/properties/defaultPaymentMethod
    ratingType:
      type: string
      description: Indicates whether the account follows a specific payment option such as prepaid or postpaid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillingAccount/properties/ratingType
  type: object
  description: A party account used for billing purposes. It includes a description of the bill structure (frequency, presentation media, format and so on). It is a specialization of entity PartyAccount. (TM Forum TMF666 Account Management 5.0.0, OpenAPI component BillingAccount; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BillingAccount/schema.json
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

#### BillingAccount NGSI-v2 key-values Example

Here is an example of a BillingAccount in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillingAccount:5430",
  "type": "BillingAccount",
  "tmfType": "BillingAccount",
  "paymentStatus": "In Arrears",
  "creditLimit": {
    "unit": "USD",
    "value": 10000
  },
  "description": "This  billing account ...",
  "tmfId": "5430",
  "name": "Home Account",
  "state": "Inactive",
  "accountType": "Business",
  "billStructure": {
    "@type": "BillStructure",
    "presentationMedia": [
      {
        "@type": "BillPresentationMedia",
        "href": "https://host:port/tmf-api/accountManagement/v5/billPresentationMedia/9968",
        "id": "9968",
        "name": "Post Mail"
      }
    ],
    "format": {
      "@type": "BillFormat",
      "href": "https://host:port/tmf-api/accountManagement/v5/billFormat/3555",
      "id": "3555",
      "name": "Detailed invoice"
    },
    "cycleSpecification": {
      "@type": "BillingCycleSpecification",
      "dateShift": 54,
      "frequency": "monthly",
      "href": "https://host:port/tmf-api/accountManagement/v5/billingCycleSpecification/3828",
      "id": "3828",
      "name": "Annual billing"
    }
  },
  "paymentPlan": [
    {
      "@type": "PaymentPlan",
      "numberOfPayments": 4,
      "paymentFrequency": "monthly",
      "priority": 1,
      "status": "Effective",
      "totalAmount": {
        "unit": "USD",
        "value": 100
      },
      "planType": "regular",
      "validFor": {
        "startDateTime": "2018-06-11T00:00:00.000Z",
        "endDateTime": "2019-01-10T00:00:00.000Z"
      },
      "paymentMethod": {
        "@type": "PaymentMethodRef",
        "href": "https://host:port/tmf-api/paymentMethods/v5/paymentMethod/2452",
        "id": "2452",
        "name": "professional payment"
      }
    }
  ],
  "financialAccount": "urn:ngsi-ld:FinancialAccount:2063",
  "defaultPaymentMethod": "urn:ngsi-ld:PaymentMethod:3537",
  "relatedParty": [
    {
      "role": "service provider",
      "@type": "RelatedPartyRefOrRelatedPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRefOrPartyRoleRef",
        "@referredType": "Organization",
        "href": "https://host:port/tmf-api/partyManagement/v5/organization/9947",
        "id": "9947",
        "name": "Example Holding Ltd"
      }
    }
  ],
  "taxExemption": [
    {
      "@type": "TaxExemption",
      "id": "1",
      "certificateNumber": "45678909876",
      "issuingJurisdiction": "Prefecture",
      "reason": "Social",
      "taxDefinition": [
        {
          "@type": "TaxDefinition",
          "id": "96",
          "name": "Value Added Tax",
          "taxType": "federalVat"
        }
      ],
      "attachment": {
        "@type": "Attachment",
        "id": "1232455768567",
        "href": "https://host:port/tmf-api/document/v5/attachment/1232455768567",
        "attachmentType": "taxExemptionCertificate",
        "name": "TaxExemptionCertificate-12345.pdf",
        "description": "Electronic version of the tax exemption certificate",
        "mimeType": "application/pdf",
        "url": "http://host:port/DocumentManager/666/TaxExemptionCertificate-12345.pdf"
      },
      "validFor": {
        "startDateTime": "2018-06-13T00:00:00.000Z",
        "endDateTime": "2019-01-10T00:00:00.000Z"
      }
    }
  ],
  "contact": [
    {
      "@type": "Contact",
      "contactName": "Jane Doe",
      "contactType": "secondary",
      "partyRoleType": "Vendor",
      "validFor": {
        "startDateTime": "2018-06-17T00:00:00.000Z",
        "endDateTime": "2019-01-10T00:00:00.000Z"
      },
      "contactMedium": [
        {
          "@type": "GeographicAddressContactMedium",
          "preferred": true,
          "mediumType": "PostalAddress",
          "validFor": {
            "startDateTime": "2018-06-14T00:00:00.000Z",
            "endDateTime": "2019-01-10T00:00:00.000Z"
          },
          "city": "Exampletown",
          "country": "France",
          "postCode": "00000",
          "street1": "1 Example Street"
        }
      ],
      "relatedParty": {
        "role": "owner",
        "@type": "RelatedPartyRefOrRelatedPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRefOrPartyRoleRef",
          "@referredType": "Organization",
          "href": "https://host:port/tmf-api/partyManagement/v5/organization/9947",
          "id": "9947",
          "name": "Example Holding Ltd"
        }
      }
    }
  ],
  "accountBalance": [
    {
      "@type": "AccountBalance",
      "amount": {
        "unit": "USD",
        "value": 58.33
      },
      "balanceType": "ReceivableBalance",
      "validFor": {
        "startDateTime": "2018-06-10T00:00:00.000Z",
        "endDateTime": "2019-01-10T00:00:00.000Z"
      }
    }
  ],
  "accountRelationship": [
    {
      "@type": "AccountRelationship",
      "relationshipType": "contains",
      "validFor": {
        "startDateTime": "2018-06-13T00:00:00.000Z",
        "endDateTime": "2019-01-10T00:00:00.000Z"
      },
      "account": {
        "@referredType": "BillingAccount",
        "@type": "AccountRef",
        "href": "https://host:port/tmf-api/accountManagement/v5/partyAccount/9327",
        "id": "9327",
        "name": "Paradise Account"
      }
    }
  ],
  "source": "Adapted from the example payload 'BillingAccount_retrieve_example_response' of the TMF666 Account Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### BillingAccount NGSI-v2 normalized Example

Here is an example of a BillingAccount in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillingAccount:5430",
  "type": "BillingAccount",
  "tmfType": {
    "type": "Text",
    "value": "BillingAccount"
  },
  "paymentStatus": {
    "type": "Text",
    "value": "In Arrears"
  },
  "creditLimit": {
    "type": "StructuredValue",
    "value": {
      "unit": "USD",
      "value": 10000
    }
  },
  "description": {
    "type": "Text",
    "value": "This  billing account ..."
  },
  "tmfId": {
    "type": "Text",
    "value": "5430"
  },
  "name": {
    "type": "Text",
    "value": "Home Account"
  },
  "state": {
    "type": "Text",
    "value": "Inactive"
  },
  "accountType": {
    "type": "Text",
    "value": "Business"
  },
  "billStructure": {
    "type": "StructuredValue",
    "value": {
      "@type": "BillStructure",
      "presentationMedia": [
        {
          "@type": "BillPresentationMedia",
          "href": "https://host:port/tmf-api/accountManagement/v5/billPresentationMedia/9968",
          "id": "9968",
          "name": "Post Mail"
        }
      ],
      "format": {
        "@type": "BillFormat",
        "href": "https://host:port/tmf-api/accountManagement/v5/billFormat/3555",
        "id": "3555",
        "name": "Detailed invoice"
      },
      "cycleSpecification": {
        "@type": "BillingCycleSpecification",
        "dateShift": 54,
        "frequency": "monthly",
        "href": "https://host:port/tmf-api/accountManagement/v5/billingCycleSpecification/3828",
        "id": "3828",
        "name": "Annual billing"
      }
    }
  },
  "paymentPlan": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "PaymentPlan",
        "numberOfPayments": 4,
        "paymentFrequency": "monthly",
        "priority": 1,
        "status": "Effective",
        "totalAmount": {
          "unit": "USD",
          "value": 100
        },
        "planType": "regular",
        "validFor": {
          "startDateTime": "2018-06-11T00:00:00.000Z",
          "endDateTime": "2019-01-10T00:00:00.000Z"
        },
        "paymentMethod": {
          "@type": "PaymentMethodRef",
          "href": "https://host:port/tmf-api/paymentMethods/v5/paymentMethod/2452",
          "id": "2452",
          "name": "professional payment"
        }
      }
    ]
  },
  "financialAccount": {
    "type": "URL",
    "value": "urn:ngsi-ld:FinancialAccount:2063"
  },
  "defaultPaymentMethod": {
    "type": "URL",
    "value": "urn:ngsi-ld:PaymentMethod:3537"
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "service provider",
        "@type": "RelatedPartyRefOrRelatedPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRefOrPartyRoleRef",
          "@referredType": "Organization",
          "href": "https://host:port/tmf-api/partyManagement/v5/organization/9947",
          "id": "9947",
          "name": "Example Holding Ltd"
        }
      }
    ]
  },
  "taxExemption": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "TaxExemption",
        "id": "1",
        "certificateNumber": "45678909876",
        "issuingJurisdiction": "Prefecture",
        "reason": "Social",
        "taxDefinition": [
          {
            "@type": "TaxDefinition",
            "id": "96",
            "name": "Value Added Tax",
            "taxType": "federalVat"
          }
        ],
        "attachment": {
          "@type": "Attachment",
          "id": "1232455768567",
          "href": "https://host:port/tmf-api/document/v5/attachment/1232455768567",
          "attachmentType": "taxExemptionCertificate",
          "name": "TaxExemptionCertificate-12345.pdf",
          "description": "Electronic version of the tax exemption certificate",
          "mimeType": "application/pdf",
          "url": "http://host:port/DocumentManager/666/TaxExemptionCertificate-12345.pdf"
        },
        "validFor": {
          "startDateTime": "2018-06-13T00:00:00.000Z",
          "endDateTime": "2019-01-10T00:00:00.000Z"
        }
      }
    ]
  },
  "contact": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Contact",
        "contactName": "Jane Doe",
        "contactType": "secondary",
        "partyRoleType": "Vendor",
        "validFor": {
          "startDateTime": "2018-06-17T00:00:00.000Z",
          "endDateTime": "2019-01-10T00:00:00.000Z"
        },
        "contactMedium": [
          {
            "@type": "GeographicAddressContactMedium",
            "preferred": true,
            "mediumType": "PostalAddress",
            "validFor": {
              "startDateTime": "2018-06-14T00:00:00.000Z",
              "endDateTime": "2019-01-10T00:00:00.000Z"
            },
            "city": "Exampletown",
            "country": "France",
            "postCode": "00000",
            "street1": "1 Example Street"
          }
        ],
        "relatedParty": {
          "role": "owner",
          "@type": "RelatedPartyRefOrRelatedPartyRoleRef",
          "partyOrPartyRole": {
            "@type": "PartyRefOrPartyRoleRef",
            "@referredType": "Organization",
            "href": "https://host:port/tmf-api/partyManagement/v5/organization/9947",
            "id": "9947",
            "name": "Example Holding Ltd"
          }
        }
      }
    ]
  },
  "accountBalance": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "AccountBalance",
        "amount": {
          "unit": "USD",
          "value": 58.33
        },
        "balanceType": "ReceivableBalance",
        "validFor": {
          "startDateTime": "2018-06-10T00:00:00.000Z",
          "endDateTime": "2019-01-10T00:00:00.000Z"
        }
      }
    ]
  },
  "accountRelationship": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "AccountRelationship",
        "relationshipType": "contains",
        "validFor": {
          "startDateTime": "2018-06-13T00:00:00.000Z",
          "endDateTime": "2019-01-10T00:00:00.000Z"
        },
        "account": {
          "@referredType": "BillingAccount",
          "@type": "AccountRef",
          "href": "https://host:port/tmf-api/accountManagement/v5/partyAccount/9327",
          "id": "9327",
          "name": "Paradise Account"
        }
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'BillingAccount_retrieve_example_response' of the TMF666 Account Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### BillingAccount NGSI-LD key-values Example

Here is an example of a BillingAccount in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillingAccount:5430",
  "type": "BillingAccount",
  "tmfType": "BillingAccount",
  "paymentStatus": "In Arrears",
  "creditLimit": {
    "unit": "USD",
    "value": 10000
  },
  "description": "This  billing account ...",
  "tmfId": "5430",
  "name": "Home Account",
  "state": "Inactive",
  "accountType": "Business",
  "billStructure": {
    "@type": "BillStructure",
    "presentationMedia": [
      {
        "@type": "BillPresentationMedia",
        "href": "https://host:port/tmf-api/accountManagement/v5/billPresentationMedia/9968",
        "id": "9968",
        "name": "Post Mail"
      }
    ],
    "format": {
      "@type": "BillFormat",
      "href": "https://host:port/tmf-api/accountManagement/v5/billFormat/3555",
      "id": "3555",
      "name": "Detailed invoice"
    },
    "cycleSpecification": {
      "@type": "BillingCycleSpecification",
      "dateShift": 54,
      "frequency": "monthly",
      "href": "https://host:port/tmf-api/accountManagement/v5/billingCycleSpecification/3828",
      "id": "3828",
      "name": "Annual billing"
    }
  },
  "paymentPlan": [
    {
      "@type": "PaymentPlan",
      "numberOfPayments": 4,
      "paymentFrequency": "monthly",
      "priority": 1,
      "status": "Effective",
      "totalAmount": {
        "unit": "USD",
        "value": 100
      },
      "planType": "regular",
      "validFor": {
        "startDateTime": "2018-06-11T00:00:00.000Z",
        "endDateTime": "2019-01-10T00:00:00.000Z"
      },
      "paymentMethod": {
        "@type": "PaymentMethodRef",
        "href": "https://host:port/tmf-api/paymentMethods/v5/paymentMethod/2452",
        "id": "2452",
        "name": "professional payment"
      }
    }
  ],
  "financialAccount": "urn:ngsi-ld:FinancialAccount:2063",
  "defaultPaymentMethod": "urn:ngsi-ld:PaymentMethod:3537",
  "relatedParty": [
    {
      "role": "service provider",
      "@type": "RelatedPartyRefOrRelatedPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRefOrPartyRoleRef",
        "@referredType": "Organization",
        "href": "https://host:port/tmf-api/partyManagement/v5/organization/9947",
        "id": "9947",
        "name": "Example Holding Ltd"
      }
    }
  ],
  "taxExemption": [
    {
      "@type": "TaxExemption",
      "id": "1",
      "certificateNumber": "45678909876",
      "issuingJurisdiction": "Prefecture",
      "reason": "Social",
      "taxDefinition": [
        {
          "@type": "TaxDefinition",
          "id": "96",
          "name": "Value Added Tax",
          "taxType": "federalVat"
        }
      ],
      "attachment": {
        "@type": "Attachment",
        "id": "1232455768567",
        "href": "https://host:port/tmf-api/document/v5/attachment/1232455768567",
        "attachmentType": "taxExemptionCertificate",
        "name": "TaxExemptionCertificate-12345.pdf",
        "description": "Electronic version of the tax exemption certificate",
        "mimeType": "application/pdf",
        "url": "http://host:port/DocumentManager/666/TaxExemptionCertificate-12345.pdf"
      },
      "validFor": {
        "startDateTime": "2018-06-13T00:00:00.000Z",
        "endDateTime": "2019-01-10T00:00:00.000Z"
      }
    }
  ],
  "contact": [
    {
      "@type": "Contact",
      "contactName": "Jane Doe",
      "contactType": "secondary",
      "partyRoleType": "Vendor",
      "validFor": {
        "startDateTime": "2018-06-17T00:00:00.000Z",
        "endDateTime": "2019-01-10T00:00:00.000Z"
      },
      "contactMedium": [
        {
          "@type": "GeographicAddressContactMedium",
          "preferred": true,
          "mediumType": "PostalAddress",
          "validFor": {
            "startDateTime": "2018-06-14T00:00:00.000Z",
            "endDateTime": "2019-01-10T00:00:00.000Z"
          },
          "city": "Exampletown",
          "country": "France",
          "postCode": "00000",
          "street1": "1 Example Street"
        }
      ],
      "relatedParty": {
        "role": "owner",
        "@type": "RelatedPartyRefOrRelatedPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRefOrPartyRoleRef",
          "@referredType": "Organization",
          "href": "https://host:port/tmf-api/partyManagement/v5/organization/9947",
          "id": "9947",
          "name": "Example Holding Ltd"
        }
      }
    }
  ],
  "accountBalance": [
    {
      "@type": "AccountBalance",
      "amount": {
        "unit": "USD",
        "value": 58.33
      },
      "balanceType": "ReceivableBalance",
      "validFor": {
        "startDateTime": "2018-06-10T00:00:00.000Z",
        "endDateTime": "2019-01-10T00:00:00.000Z"
      }
    }
  ],
  "accountRelationship": [
    {
      "@type": "AccountRelationship",
      "relationshipType": "contains",
      "validFor": {
        "startDateTime": "2018-06-13T00:00:00.000Z",
        "endDateTime": "2019-01-10T00:00:00.000Z"
      },
      "account": {
        "@referredType": "BillingAccount",
        "@type": "AccountRef",
        "href": "https://host:port/tmf-api/accountManagement/v5/partyAccount/9327",
        "id": "9327",
        "name": "Paradise Account"
      }
    }
  ],
  "source": "Adapted from the example payload 'BillingAccount_retrieve_example_response' of the TMF666 Account Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BillingAccount/context.jsonld"
  ]
}
```

</details>

#### BillingAccount NGSI-LD normalized Example

Here is an example of a BillingAccount in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillingAccount:5430",
  "type": "BillingAccount",
  "tmfType": {
    "type": "Property",
    "value": "BillingAccount"
  },
  "paymentStatus": {
    "type": "Property",
    "value": "In Arrears"
  },
  "creditLimit": {
    "type": "Property",
    "value": {
      "unit": "USD",
      "value": 10000
    }
  },
  "description": {
    "type": "Property",
    "value": "This  billing account ..."
  },
  "tmfId": {
    "type": "Property",
    "value": "5430"
  },
  "name": {
    "type": "Property",
    "value": "Home Account"
  },
  "state": {
    "type": "Property",
    "value": "Inactive"
  },
  "accountType": {
    "type": "Property",
    "value": "Business"
  },
  "billStructure": {
    "type": "Property",
    "value": {
      "@type": "BillStructure",
      "presentationMedia": [
        {
          "@type": "BillPresentationMedia",
          "href": "https://host:port/tmf-api/accountManagement/v5/billPresentationMedia/9968",
          "id": "9968",
          "name": "Post Mail"
        }
      ],
      "format": {
        "@type": "BillFormat",
        "href": "https://host:port/tmf-api/accountManagement/v5/billFormat/3555",
        "id": "3555",
        "name": "Detailed invoice"
      },
      "cycleSpecification": {
        "@type": "BillingCycleSpecification",
        "dateShift": 54,
        "frequency": "monthly",
        "href": "https://host:port/tmf-api/accountManagement/v5/billingCycleSpecification/3828",
        "id": "3828",
        "name": "Annual billing"
      }
    }
  },
  "paymentPlan": {
    "type": "Property",
    "value": [
      {
        "@type": "PaymentPlan",
        "numberOfPayments": 4,
        "paymentFrequency": "monthly",
        "priority": 1,
        "status": "Effective",
        "totalAmount": {
          "unit": "USD",
          "value": 100
        },
        "planType": "regular",
        "validFor": {
          "startDateTime": "2018-06-11T00:00:00.000Z",
          "endDateTime": "2019-01-10T00:00:00.000Z"
        },
        "paymentMethod": {
          "@type": "PaymentMethodRef",
          "href": "https://host:port/tmf-api/paymentMethods/v5/paymentMethod/2452",
          "id": "2452",
          "name": "professional payment"
        }
      }
    ]
  },
  "financialAccount": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:FinancialAccount:2063"
  },
  "defaultPaymentMethod": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PaymentMethod:3537"
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "service provider",
        "@type": "RelatedPartyRefOrRelatedPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRefOrPartyRoleRef",
          "@referredType": "Organization",
          "href": "https://host:port/tmf-api/partyManagement/v5/organization/9947",
          "id": "9947",
          "name": "Example Holding Ltd"
        }
      }
    ]
  },
  "taxExemption": {
    "type": "Property",
    "value": [
      {
        "@type": "TaxExemption",
        "id": "1",
        "certificateNumber": "45678909876",
        "issuingJurisdiction": "Prefecture",
        "reason": "Social",
        "taxDefinition": [
          {
            "@type": "TaxDefinition",
            "id": "96",
            "name": "Value Added Tax",
            "taxType": "federalVat"
          }
        ],
        "attachment": {
          "@type": "Attachment",
          "id": "1232455768567",
          "href": "https://host:port/tmf-api/document/v5/attachment/1232455768567",
          "attachmentType": "taxExemptionCertificate",
          "name": "TaxExemptionCertificate-12345.pdf",
          "description": "Electronic version of the tax exemption certificate",
          "mimeType": "application/pdf",
          "url": "http://host:port/DocumentManager/666/TaxExemptionCertificate-12345.pdf"
        },
        "validFor": {
          "startDateTime": "2018-06-13T00:00:00.000Z",
          "endDateTime": "2019-01-10T00:00:00.000Z"
        }
      }
    ]
  },
  "contact": {
    "type": "Property",
    "value": [
      {
        "@type": "Contact",
        "contactName": "Jane Doe",
        "contactType": "secondary",
        "partyRoleType": "Vendor",
        "validFor": {
          "startDateTime": "2018-06-17T00:00:00.000Z",
          "endDateTime": "2019-01-10T00:00:00.000Z"
        },
        "contactMedium": [
          {
            "@type": "GeographicAddressContactMedium",
            "preferred": true,
            "mediumType": "PostalAddress",
            "validFor": {
              "startDateTime": "2018-06-14T00:00:00.000Z",
              "endDateTime": "2019-01-10T00:00:00.000Z"
            },
            "city": "Exampletown",
            "country": "France",
            "postCode": "00000",
            "street1": "1 Example Street"
          }
        ],
        "relatedParty": {
          "role": "owner",
          "@type": "RelatedPartyRefOrRelatedPartyRoleRef",
          "partyOrPartyRole": {
            "@type": "PartyRefOrPartyRoleRef",
            "@referredType": "Organization",
            "href": "https://host:port/tmf-api/partyManagement/v5/organization/9947",
            "id": "9947",
            "name": "Example Holding Ltd"
          }
        }
      }
    ]
  },
  "accountBalance": {
    "type": "Property",
    "value": [
      {
        "@type": "AccountBalance",
        "amount": {
          "unit": "USD",
          "value": 58.33
        },
        "balanceType": "ReceivableBalance",
        "validFor": {
          "startDateTime": "2018-06-10T00:00:00.000Z",
          "endDateTime": "2019-01-10T00:00:00.000Z"
        }
      }
    ]
  },
  "accountRelationship": {
    "type": "Property",
    "value": [
      {
        "@type": "AccountRelationship",
        "relationshipType": "contains",
        "validFor": {
          "startDateTime": "2018-06-13T00:00:00.000Z",
          "endDateTime": "2019-01-10T00:00:00.000Z"
        },
        "account": {
          "@referredType": "BillingAccount",
          "@type": "AccountRef",
          "href": "https://host:port/tmf-api/accountManagement/v5/partyAccount/9327",
          "id": "9327",
          "name": "Paradise Account"
        }
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'BillingAccount_retrieve_example_response' of the TMF666 Account Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BillingAccount/context.jsonld"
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

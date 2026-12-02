<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PartyRole
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The part played by a party in a given context. (TM Forum TMF669 Party Role Management 5.0.0, OpenAPI component PartyRole; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PartyRole:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PartyRole'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PartyRole' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyRole:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: A word, term, or phrase by which the PartyRole is known and distinguished from other PartyRoles. It's the name of the PartyRole unique entity. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/name](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/name)
- `description[string]`: A description of the PartyRole. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/description](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/description)
- `role[string]`: Role played by the engagedParty in this context. As role is defined by partyRoleSpecification, this role attribute can be used to precise the role defined by partyRoleSpecification, or it can be used to define the role in case there is no partyRoleSpecification. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/role](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/role)
- `engagedParty[object]`: A Party reference. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/engagedParty](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/engagedParty)
- `partyRoleSpecification[uri]`: Party role specification reference. A party role specification gives additional details on the part played by a party in a given context. In TMF this is a PartyRoleSpecificationRef object; here the NGSI-LD id of the referenced PartyRoleSpecification entity (urn:ngsi-ld:PartyRoleSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/partyRoleSpecification](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/partyRoleSpecification)
- `characteristic[array]`: Describes the characteristic of a party role. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/characteristic](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/characteristic)
- `account[array]`: Account reference. A account may be a party account or a financial account. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/account](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/account)
- `agreement[array]`: Agreement reference. An agreement represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/agreement](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/agreement)
- `contactMedium[array]`: Indicates the contact medium that could be used to contact the party. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/contactMedium](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/contactMedium)
- `paymentMethod[array]`: PaymentMethod reference. A payment method defines a specific mean of payment (e.g direct debit). In TMF this is an array of PaymentMethodRef objects; here the NGSI-LD ids of the referenced PaymentMethod entities (urn:ngsi-ld:PaymentMethod:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/paymentMethod](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/paymentMethod)
- `creditProfile[array]`: Credit profile for the party (containing credit scoring, ...). By default only the current credit profile is retrieved. It can be used as a list to give the party credit profiles history, the first one in the list will be the current one. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/creditProfile](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/creditProfile)
- `relatedParty[array]`: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/relatedParty](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/relatedParty)
- `status[string]`: Used to track the lifecycle status of the party role. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/status](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/status)
- `statusReason[string]`: A string providing an explanation on the value of the status lifecycle. For instance if the status is Rejected, statusReason will provide the reason for rejection. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/statusReason](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/statusReason)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/validFor](https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/validFor)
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
PartyRole:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PartyRole:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PartyRole
      description: NGSI-LD Entity type. It must be equal to 'PartyRole'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PartyRole'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyRole:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      description: A word, term, or phrase by which the PartyRole is known and distinguished from other PartyRoles. It's the name of the PartyRole unique entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/name
    description:
      type: string
      description: A description of the PartyRole.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/description
    role:
      type: string
      description: Role played by the engagedParty in this context. As role is defined by partyRoleSpecification, this role attribute can be used to precise the role defined by partyRoleSpecification, or it can be used to define the role in case there is no partyRoleSpecification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/role
    engagedParty:
      type: object
      description: A Party reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/engagedParty
      allOf:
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
    partyRoleSpecification:
      type: string
      format: uri
      description: Party role specification reference. A party role specification gives additional details on the part played by a party in a given context. In TMF this is a PartyRoleSpecificationRef object; here the NGSI-LD id of the referenced PartyRoleSpecification entity (urn:ngsi-ld:PartyRoleSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/partyRoleSpecification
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
      description: Describes the characteristic of a party role.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/characteristic
    account:
      type: array
      items:
        type: object
        description: Account reference. A account may be a party account or a financial account.
        allOf:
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
      description: Account reference. A account may be a party account or a financial account.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/account
    agreement:
      type: array
      items:
        type: string
        format: uri
      description: Agreement reference. An agreement represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/agreement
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
      description: Indicates the contact medium that could be used to contact the party.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/contactMedium
    paymentMethod:
      type: array
      items:
        type: string
        format: uri
      description: PaymentMethod reference. A payment method defines a specific mean of payment (e.g direct debit). In TMF this is an array of PaymentMethodRef objects; here the NGSI-LD ids of the referenced PaymentMethod entities (urn:ngsi-ld:PaymentMethod:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/paymentMethod
    creditProfile:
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
        - creditProfileDate:
            type: string
            format: date-time
            description: The date the profile was established
          creditRiskRating:
            type: integer
            description: This is an integer whose value is used to rate the risk
          creditScore:
            type: integer
            description: A measure of a person or organizations creditworthiness calculated on the basis of a combination of factors such as their income and credit history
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
      description: Credit profile for the party (containing credit scoring, ...). By default only the current credit profile is retrieved. It can be used as a list to give the party credit profiles history, the first one in the list will be the current one.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/creditProfile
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
            - allOf:
              - $ref: '#/$defs/Party'
              - gender:
                  type: string
                  description: Gender
                placeOfBirth:
                  type: string
                  description: Reference to the place where the individual was born
                countryOfBirth:
                  type: string
                  description: Country where the individual was born
                nationality:
                  type: string
                  description: Nationality
                maritalStatus:
                  type: string
                  description: Marital status (married, divorced, widow ...)
                birthDate:
                  type: string
                  format: date-time
                  description: Birth date
                deathDate:
                  type: string
                  format: date-time
                  description: Date of death
                title:
                  type: string
                  description: Useful for titles (aristocratic, social,...) Pr, Dr, Sir, ...
                aristocraticTitle:
                  type: string
                  description: e.g. Baron, Graf, Earl
                generation:
                  type: string
                  description: e.g.. Sr, Jr, III (the third)
                preferredGivenName:
                  type: string
                  description: 'Contains the chosen name by which the individual prefers to be addressed. Note: This name may be a name other than a given name, such as a nickname'
                familyNamePrefix:
                  type: string
                  description: Family name prefix
                legalName:
                  type: string
                  description: Legal name or birth name (name one has for official purposes)
                middleName:
                  type: string
                  description: Middles name or initial
                name:
                  type: string
                  description: Full name flatten (first, middle, and last names) - this is the name that is expected to be presented in reference data types such as PartyRef, RelatedParty, etc. that refer to Individual
                formattedName:
                  type: string
                  description: A fully formatted name in one string with all of its pieces in their proper place and all of the necessary punctuation. Useful for specific contexts (Chinese, Japanese, Korean)
                location:
                  type: string
                  description: Temporary current location of the individual (may be used if the individual has approved its sharing)
                status:
                  $ref: '#/$defs/IndividualStateType'
                otherName:
                  type: array
                  items: {}
                  description: List of other names by which this individual is known
                individualIdentification:
                  type: array
                  items: {}
                  description: List of official identifications issued to the individual, such as passport, driving licence, social security number
                disability:
                  type: array
                  items: {}
                  description: List of disabilities suffered by the individual
                languageAbility:
                  type: array
                  items: {}
                  description: List of national languages known by the individual
                skill:
                  type: array
                  items: {}
                  description: List of skills exhibited by the individual
                familyName:
                  type: string
                  description: Contains the non-chosen or inherited name. Also known as last name in the Western context
                givenName:
                  type: string
                  description: First name of the individual
            - allOf:
              - $ref: '#/$defs/Party'
              - isLegalEntity:
                  type: boolean
                  description: If value is true, the organization is a legal entity known by a national referential.
                isHeadOffice:
                  type: boolean
                  description: If value is true, the organization is the head office
                organizationType:
                  type: string
                  description: Type of Organization (company, department...)
                existsDuring:
                  $ref: '#/$defs/TimePeriod'
                name:
                  type: string
                  description: Organization name (department name for example)
                nameType:
                  type: string
                  description: 'Type of the name : Co, Inc, Ltd, etc.'
                status:
                  $ref: '#/$defs/OrganizationStateType'
                otherName:
                  type: array
                  items: {}
                  description: List of additional names by which the organization is known
                organizationIdentification:
                  type: array
                  items: {}
                  description: List of official identifiers given to the organization, for example company number in the registry of companies
                organizationChildRelationship:
                  type: array
                  items: {}
                  description: List of organizations that are contained within this organization. For example if this organization is the Legal Department, the child organizations might include Claims, Courts, Contracts
                organizationParentRelationship:
                  $ref: '#/$defs/OrganizationParentRelationship'
                tradingName:
                  type: string
                  description: Name that the organization (unit) trades under
            - allOf:
              - $ref: '#/$defs/Entity'
              - name:
                  type: string
                  description: A word, term, or phrase by which the PartyRole is known and distinguished from other PartyRoles. It's the name of the PartyRole unique entity.
                description:
                  type: string
                  description: A description of the PartyRole.
                role:
                  type: string
                  description: Role played by the engagedParty in this context. As role is defined by partyRoleSpecification, this role attribute can be used to precise the role defined by partyRoleSpecification, or it can be used to define the role in case there is no partyRoleSpecification.
                engagedParty:
                  $ref: '#/$defs/PartyRef'
                partyRoleSpecification:
                  $ref: '#/$defs/PartyRoleSpecificationRef'
                characteristic:
                  type: array
                  items: {}
                  description: Describes the characteristic of a party role.
                account:
                  type: array
                  items: {}
                agreement:
                  type: array
                  items: {}
                contactMedium:
                  type: array
                  items: {}
                paymentMethod:
                  type: array
                  items: {}
                creditProfile:
                  type: array
                  items: {}
                relatedParty:
                  type: array
                  items: {}
                status:
                  type: string
                  description: Used to track the lifecycle status of the party role.
                statusReason:
                  type: string
                  description: A string providing an explanation on the value of the status lifecycle. For instance if the status is Rejected, statusReason will provide the reason for rejection.
                validFor:
                  $ref: '#/$defs/TimePeriod'
            - type: object
              description: When business partner is the Supplier
              allOf:
              - $ref: '#/$defs/PartyRole'
            - type: object
              description: When business partner is the BusinessPartner
              allOf:
              - $ref: '#/$defs/PartyRole'
            - type: object
              allOf:
              - $ref: '#/$defs/PartyRole'
            - type: object
              allOf:
              - $ref: '#/$defs/PartyRole'
      description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/relatedParty
    status:
      type: string
      description: Used to track the lifecycle status of the party role.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/status
    statusReason:
      type: string
      description: A string providing an explanation on the value of the status lifecycle. For instance if the status is Rejected, statusReason will provide the reason for rejection.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/statusReason
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF669_PartyRole/blob/v5.0.0/TMF669-Party_Role_Management-v5.0.0.oas.yaml#/components/schemas/PartyRole/properties/validFor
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
  description: The part played by a party in a given context. (TM Forum TMF669 Party Role Management 5.0.0, OpenAPI component PartyRole; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRole/schema.json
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

#### PartyRole NGSI-v2 key-values Example

Here is an example of a PartyRole in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRole:7321-7c0d",
  "type": "PartyRole",
  "tmfType": "PartyRole",
  "tmfId": "7321-7c0d",
  "name": "Mobile catalog administrator",
  "role": "CatalogAdmin",
  "engagedParty": {
    "@type": "PartyRef",
    "href": "https:/host:port/tmf-api/partyManagement/v2/individual/3b1c-74f1",
    "id": "3b1c-74f1",
    "@referredType": "Individual"
  },
  "partyRoleSpecification": "urn:ngsi-ld:PartyRoleSpecification:5713",
  "characteristic": [
    {
      "@type": "StringCharacteristic",
      "name": "CatalogDomain",
      "valueType": "string",
      "value": "mobile catalog"
    }
  ],
  "contactMedium": [
    {
      "@type": "PhoneContactMedium",
      "id": "1",
      "phoneNumber": "+44 7700 900102"
    }
  ],
  "relatedParty": [
    {
      "@type": "RelatedPartyOrPartyRole",
      "role": "manager",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https:/host:port/tmf-api/partyManagement/v4/individual/1a0b-961f",
        "id": "1a0b-961f",
        "@referredType": "Individual"
      }
    }
  ],
  "status": "validationInProgress",
  "validFor": {
    "startDateTime": "2022-06-24T00:00:00.000Z",
    "endDateTime": "2024-06-24T00:00:00.000Z"
  },
  "source": "Adapted from the example payload 'PartyRole_retrieve_example_response' of the TMF669 Party Role Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### PartyRole NGSI-v2 normalized Example

Here is an example of a PartyRole in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRole:7321-7c0d",
  "type": "PartyRole",
  "tmfType": {
    "type": "Text",
    "value": "PartyRole"
  },
  "tmfId": {
    "type": "Text",
    "value": "7321-7c0d"
  },
  "name": {
    "type": "Text",
    "value": "Mobile catalog administrator"
  },
  "role": {
    "type": "Text",
    "value": "CatalogAdmin"
  },
  "engagedParty": {
    "type": "StructuredValue",
    "value": {
      "@type": "PartyRef",
      "href": "https:/host:port/tmf-api/partyManagement/v2/individual/3b1c-74f1",
      "id": "3b1c-74f1",
      "@referredType": "Individual"
    }
  },
  "partyRoleSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:PartyRoleSpecification:5713"
  },
  "characteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "StringCharacteristic",
        "name": "CatalogDomain",
        "valueType": "string",
        "value": "mobile catalog"
      }
    ]
  },
  "contactMedium": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "PhoneContactMedium",
        "id": "1",
        "phoneNumber": "+44 7700 900102"
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "RelatedPartyOrPartyRole",
        "role": "manager",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https:/host:port/tmf-api/partyManagement/v4/individual/1a0b-961f",
          "id": "1a0b-961f",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "status": {
    "type": "Text",
    "value": "validationInProgress"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2022-06-24T00:00:00.000Z",
      "endDateTime": "2024-06-24T00:00:00.000Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'PartyRole_retrieve_example_response' of the TMF669 Party Role Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### PartyRole NGSI-LD key-values Example

Here is an example of a PartyRole in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRole:7321-7c0d",
  "type": "PartyRole",
  "tmfType": "PartyRole",
  "tmfId": "7321-7c0d",
  "name": "Mobile catalog administrator",
  "role": "CatalogAdmin",
  "engagedParty": {
    "@type": "PartyRef",
    "href": "https:/host:port/tmf-api/partyManagement/v2/individual/3b1c-74f1",
    "id": "3b1c-74f1",
    "@referredType": "Individual"
  },
  "partyRoleSpecification": "urn:ngsi-ld:PartyRoleSpecification:5713",
  "characteristic": [
    {
      "@type": "StringCharacteristic",
      "name": "CatalogDomain",
      "valueType": "string",
      "value": "mobile catalog"
    }
  ],
  "contactMedium": [
    {
      "@type": "PhoneContactMedium",
      "id": "1",
      "phoneNumber": "+44 7700 900102"
    }
  ],
  "relatedParty": [
    {
      "@type": "RelatedPartyOrPartyRole",
      "role": "manager",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https:/host:port/tmf-api/partyManagement/v4/individual/1a0b-961f",
        "id": "1a0b-961f",
        "@referredType": "Individual"
      }
    }
  ],
  "status": "validationInProgress",
  "validFor": {
    "startDateTime": "2022-06-24T00:00:00.000Z",
    "endDateTime": "2024-06-24T00:00:00.000Z"
  },
  "source": "Adapted from the example payload 'PartyRole_retrieve_example_response' of the TMF669 Party Role Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRole/context.jsonld"
  ]
}
```

</details>

#### PartyRole NGSI-LD normalized Example

Here is an example of a PartyRole in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRole:7321-7c0d",
  "type": "PartyRole",
  "tmfType": {
    "type": "Property",
    "value": "PartyRole"
  },
  "tmfId": {
    "type": "Property",
    "value": "7321-7c0d"
  },
  "name": {
    "type": "Property",
    "value": "Mobile catalog administrator"
  },
  "role": {
    "type": "Property",
    "value": "CatalogAdmin"
  },
  "engagedParty": {
    "type": "Property",
    "value": {
      "@type": "PartyRef",
      "href": "https:/host:port/tmf-api/partyManagement/v2/individual/3b1c-74f1",
      "id": "3b1c-74f1",
      "@referredType": "Individual"
    }
  },
  "partyRoleSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PartyRoleSpecification:5713"
  },
  "characteristic": {
    "type": "Property",
    "value": [
      {
        "@type": "StringCharacteristic",
        "name": "CatalogDomain",
        "valueType": "string",
        "value": "mobile catalog"
      }
    ]
  },
  "contactMedium": {
    "type": "Property",
    "value": [
      {
        "@type": "PhoneContactMedium",
        "id": "1",
        "phoneNumber": "+44 7700 900102"
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "@type": "RelatedPartyOrPartyRole",
        "role": "manager",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https:/host:port/tmf-api/partyManagement/v4/individual/1a0b-961f",
          "id": "1a0b-961f",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "status": {
    "type": "Property",
    "value": "validationInProgress"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2022-06-24T00:00:00.000Z",
      "endDateTime": "2024-06-24T00:00:00.000Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'PartyRole_retrieve_example_response' of the TMF669 Party Role Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRole/context.jsonld"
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

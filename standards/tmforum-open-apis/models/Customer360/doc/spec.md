<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Customer360
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Object represents a consolidated Customer overview. The id of the Customer360 equals the id of the Customer. (TM Forum TMF717 Customer360 5.0.1, OpenAPI component Customer360; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Customer360:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Customer360'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Customer360' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Customer360:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Addressable/properties/id)
- `customer[*]`: Customer value object to contain the important information about the customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/customer](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/customer)
- `account[array]`: List of accounts of a customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/account](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/account)
- `agreement[array]`: List of agreements of a customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/agreement](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/agreement)
- `appointment[array]`: List of appointments of a customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/appointment](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/appointment)
- `customerBill[array]`: List of bills of a customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/customerBill](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/customerBill)
- `partyInteraction[array]`: List of party interactions of a customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/partyInteraction](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/partyInteraction)
- `loyaltyAccount[array]`: List of loyalty accounts of a customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/loyaltyAccount](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/loyaltyAccount)
- `paymentMethod[array]`: List of payment methods of a customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/paymentMethod](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/paymentMethod)
- `productOrder[array]`: List of product orders of a customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/productOrder](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/productOrder)
- `product[array]`: List of products of a customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/product](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/product)
- `promotion[array]`: List of promotions of a customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/promotion](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/promotion)
- `quote[array]`: List of quotes of a customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/quote](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/quote)
- `serviceProblem[array]`: List of service problems of a customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/serviceProblem](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/serviceProblem)
- `troubleTicket[array]`: List of trouble tickets for a customer. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/troubleTicket](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/troubleTicket)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/validFor](https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETF-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETF-RFC-3339 format
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `customer`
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
Customer360:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Customer360:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Customer360
      description: NGSI-LD Entity type. It must be equal to 'Customer360'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Customer360'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Customer360:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Addressable/properties/id
    customer:
      description: Customer value object to contain the important information about the customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/customer
      allOf:
      - type: object
        description: Base entity schema for use in TM Forum Open APIs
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
      - contactMedium:
          type: array
          items:
            description: 'Indicates the contact medium that could be used to contact the party. This is an abstract base class, the actual value is in one of the strongly-typed subclasses : EmailContactMedium, FaxContactMedium, PhoneContactMedium, GeographicAddressContactMedium, SocialMediaContactMedium...'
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
                description: Type of the contact medium to qualify it like pro email / personal email. This is not used to define the contact medium used.
              validFor:
                type: object
                description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                properties:
                  startDateTime: {}
                  endDateTime: {}
        engagedParty:
          description: A Party reference
          allOf:
          - description: Entity reference schema to be use for all entityRef class.
            allOf:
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
            properties:
              '@type':
                type: string
                enum:
                - PartyRef
        name:
          type: string
          description: A word, term, or phrase by which the Customer is known and distinguished from other Customers.
        relatedParty:
          type: array
          items:
            description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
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
                - $ref: '#/$defs/PartyRef'
                - $ref: '#/$defs/PartyRoleRef'
                - $ref: '#/$defs/Individual'
                - $ref: '#/$defs/Organization'
                - $ref: '#/$defs/PartyRole'
                - $ref: '#/$defs/Supplier'
                - $ref: '#/$defs/BusinessPartner'
                - $ref: '#/$defs/Consumer'
                - $ref: '#/$defs/Producer'
        status:
          type: string
          description: Used to track the lifecycle status of the party role.
        validFor:
          type: object
          description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
          properties:
            startDateTime:
              description: Start of the time period, using IETF-RFC-3339 format
              type: string
              format: date-time
              examples:
              - '1985-04-12T23:20:50.52Z'
            endDateTime:
              description: End of the time period, using IETF-RFC-3339 format
              type: string
              format: date-time
              examples:
              - '1985-04-12T23:20:50.52Z'
    account:
      type: array
      items:
        description: Acount value object to contain the important information about the accounts of a customer.
        allOf:
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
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
        - accountType:
            type: string
            description: 'A categorization of an account, such as individual, joint, and so forth, whose instances share some of the same characteristics. Note: for flexibility we use a String here but an implementation may use an enumeration with a limited list of valid values.'
          description:
            type: string
            description: Detailed description of the party account
          lastUpdate:
            type: string
            format: date-time
            description: Date of last modification of the account
          name:
            type: string
            description: Name of the account
          state:
            type: string
            description: 'Contains the lifecycle state such as: Active, Closed, Suspended and so on.'
      description: List of accounts of a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/account
    agreement:
      type: array
      items:
        description: Agreement value object to contain the important information about the agreements of a customer.
        allOf:
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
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
        - agreementPeriod:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
            properties:
              startDateTime:
                description: Start of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
              endDateTime:
                description: End of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
          agreementSpecification:
            description: Agreement specification reference. An AgreementSpecification represents a template of an agreement that can be used when establishing partnerships.
            allOf:
            - description: Entity reference schema to be use for all entityRef class.
              allOf:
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
              properties:
                description:
                  type: string
                  description: A narrative that explains in detail what the agreement specification is about.
                version:
                  type: string
                  description: Agreement specification version
          agreementType:
            type: string
            description: The type of the agreement. For example commercial
          engagedParty:
            type: array
            items:
              type: object
              description: ''
              anyOf:
              - description: A Party reference
                allOf:
                - {}
                - {}
              - description: Party role reference. A party role represents the part played by a party in a given context.
                allOf:
                - {}
                - {}
            description: The parties that sign the agreement and are bound by its terms
          name:
            type: string
            description: A human-readable name for the agreement
          status:
            type: string
            description: 'The current status of the agreement. Typical values are: in process, approved and rejected'
      description: List of agreements of a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/agreement
    appointment:
      type: array
      items:
        description: Appointment value object to contain the important information about the appointments of a customer.
        allOf:
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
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
        - calendarEvent:
            type: object
            description: Reference of a CalendarEvent
            allOf:
            - description: Entity reference schema to be use for all entityRef class.
              allOf:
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
          category:
            description: 'Business category : intervention for example or to be more precise after SalesIntervention, orderDeliveryIntervention,...'
            type: string
          creationDate:
            description: Appointment creation date
            type: string
            format: date-time
          description:
            description: Short free text describing the appointment
            type: string
          externalId:
            description: External reference known by the Partner
            type: string
          lastUpdate:
            description: Date of last appointment update
            type: string
            format: date-time
          status:
            enum:
            - confirmed
            - cancelled
            - pending
            - rescheduled
            - inProgress
            - completed
            - expired
            - failed
            type: string
            description: Valid values for the lifecycle state of the appointment
          validFor:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
            properties:
              startDateTime:
                description: Start of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
              endDateTime:
                description: End of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
      description: List of appointments of a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/appointment
    customerBill:
      type: array
      items:
        description: CustomerBill value object to contain the important information about the bills of a customer.
        allOf:
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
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
        - billNo:
            type: string
            description: Bill reference known by the customer or the party and displayed on the bill. Could be different from the id
          category:
            type: string
            description: 'Category of the bill produced : normal, duplicate, interim, last, trial customer or credit note for example'
          state:
            enum:
            - new
            - onHold
            - validated
            - sent
            - settled
            - partiallyPaid
            type: string
            description: 'Recommended Enumeration Type (not formal forced in standard): Valid values for the lifecycle state of the bill: new = ''bill is ready to validate or to sent'', validated = ''bill is checked (manual / automatic)'', sent = ''bill is sent with the channel defined in the billingaccount'', settled = ''bill is payed'', partiallySettled = ''bill is partially payed'', onHold = ''bill will not be in further processing until open issues connected to the bill are solved'''
      description: List of bills of a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/customerBill
    partyInteraction:
      type: array
      items:
        description: PartyInteraction value object to contain the important information about the party interactions of a customer.
        allOf:
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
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
        - interactionDate:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
            properties:
              startDateTime:
                description: Start of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
              endDateTime:
                description: End of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
          description:
            type: string
            description: Description of the interaction
          reason:
            type: string
            description: Reason why the interaction happened
          status:
            type: string
            description: Status of the interaction (opened, inProgress, completed)
      description: List of party interactions of a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/partyInteraction
    loyaltyAccount:
      type: array
      items:
        description: LoyaltyAccount value object to contain the important information about the loyalty account of a customer. A LoyaltyAccount corresponds to a set of balances to carry loyalty movement according to different validity period and unit.
        allOf:
        - description: Acount value object to contain the important information about the accounts of a customer.
          allOf:
          - type: object
            description: Base entity schema for use in TM Forum Open APIs
            x-ngsi:
              type: Property
            allOf:
            - $ref: '#/$defs/Extensible'
            - $ref: '#/$defs/Addressable'
          - accountType:
              type: string
              description: 'A categorization of an account, such as individual, joint, and so forth, whose instances share some of the same characteristics. Note: for flexibility we use a String here but an implementation may use an enumeration with a limited list of valid values.'
            description:
              type: string
              description: Detailed description of the party account
            lastUpdate:
              type: string
              format: date-time
              description: Date of last modification of the account
            name:
              type: string
              description: Name of the account
            state:
              type: string
              description: 'Contains the lifecycle state such as: Active, Closed, Suspended and so on.'
        - accountBalance:
            type: array
            items:
              description: Balances linked to the account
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
                  properties: {}
                balanceType:
                  type: string
                  description: 'Type of the balance : deposit balance, disputed balance, loyalty balance, receivable balance...'
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties: {}
            description: List of balances for the account, for example loyalty earnings wallet, loyalty banked wallet.
          relatedParty:
            type: array
            items:
              description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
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
                  - {}
                  - {}
            description: List of parties that have some relationship with the account, for example the loyalty program member
          externalIdentifier:
            type: array
            description: Collection of external identifiers
            items:
              description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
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
              - owner:
                  type: string
                  description: Name of the external system that owns the entity.
                  examples:
                  - MagentoCommerce
                externalIdentifierType:
                  type: string
                  description: Type of the identification, typically would be the type of the entity within the external system
                  examples:
                  - ProductOrder
                id:
                  type: string
                  description: identification of the entity within the external system.
      description: List of loyalty accounts of a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/loyaltyAccount
    paymentMethod:
      type: array
      items:
        description: PaymentMethod value object to contain the important information about the payment methods of a customer.
        allOf:
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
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
        - description:
            type: string
            description: The contents of the payment method
          isPreferred:
            type: boolean
            description: If the method is the preferred one by the owner. Typically used when querying for the payment methods of a specific customer or account
          validFor:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
            properties:
              startDateTime:
                description: Start of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
              endDateTime:
                description: End of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
          name:
            type: string
            description: Friendly name assigned to the payment method
          status:
            type: string
          statusDate:
            type: string
            format: date-time
            description: The date when the status was set
      description: List of payment methods of a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/paymentMethod
    productOrder:
      type: array
      items:
        description: ProductOrder value object to contain the important information about the product orders of a customer.
        allOf:
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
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
        - category:
            type: string
            description: Used to categorize the order from a business perspective that can be useful for the OM system (e.g. enterprise, residential, ...)
          completionDate:
            type: string
            format: date-time
            description: Date when the order was completed
          description:
            type: string
            description: Description of the product order
          expectedCompletionDate:
            type: string
            format: date-time
            description: Expected delivery date amended by the provider
          externalId:
            type: string
            description: ID given by the consumer and only understandable by him (to facilitate his searches afterwards)
          creationDate:
            type: string
            format: date-time
            description: Date when the order was created
          priority:
            type: string
            description: 'A way that can be used by consumers to prioritize orders in OM system (from 0 to 4 : 0 is the highest priority, and 4 the lowest)'
          productOrderItem:
            type: array
            description: Collection of product order items
            items:
              description: An identified part of the order. A product order is decomposed into one or more order items.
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
              - quantity:
                  type: integer
                  description: Quantity ordered
                action:
                  enum:
                  - add
                  - modify
                  - delete
                  - noChange
                  type: string
                  description: action to be performed on the entity managed by the item
                appointment:
                  description: Refers an appointment, such as a Customer presentation or internal meeting or site visit
                  allOf:
                  - {}
                  - {}
                  - {}
                billingAccount:
                  description: BillingAccount reference. A BillingAccount is a detailed description of a bill structure.
                  allOf:
                  - {}
                  - {}
                  - {}
                itemPrice:
                  type: array
                  description: Collection of product order item prices
                  items: {}
                itemTerm:
                  type: array
                  description: Collection of product order item terms
                  items: {}
                itemTotalPrice:
                  type: array
                  description: Collection of order item prices
                  items: {}
                note:
                  type: array
                  description: Collection of order item notes
                  items: {}
                payment:
                  type: array
                  description: Collection of order item payments
                  items: {}
                product:
                  type: object
                  description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Product entity and not the ProductRefOrValue class itself
                  anyOf:
                  - {}
                  - {}
                productOffering:
                  description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information.
                  allOf:
                  - {}
                  - {}
                productOfferingQualificationItem:
                  description: It's a productOfferingQualification item that has been executed previously.
                  allOf:
                  - {}
                  - {}
                quoteItem:
                  description: A reference to Quote item that has been executed previously.
                  allOf:
                  - {}
                  - {}
                productOrderItem:
                  type: array
                  description: Collection of order items
                  items: {}
                productOrderItemRelationship:
                  type: array
                  description: Collection of order items relationships
                  items: {}
                state:
                  enum:
                  - acknowledged
                  - rejected
                  - pending
                  - held
                  - inProgress
                  - cancelled
                  - completed
                  - failed
                  - partial
                  - assessingCancellation
                  - pendingCancellation
                  type: string
                  description: Possible values for the state of the product order item
                qualification:
                  type: array
                  description: Collection of order item qualifications
                  items: {}
                id:
                  type: string
                  description: Identifier of the ProductOrder item (generally it is a sequence number 01, 02, 03, ...)
          state:
            enum:
            - acknowledged
            - rejected
            - pending
            - held
            - inProgress
            - cancelled
            - completed
            - failed
            - partial
            - assessingCancellation
            - pendingCancellation
            - draft
            - inProgress.accepted
            type: string
            description: Possible values for the state of the order
      description: List of product orders of a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/productOrder
    product:
      type: array
      items:
        description: Product value object to contain the important information about the products of a customer.
        allOf:
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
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
        - description:
            type: string
            description: Is the description of the product. It could be copied from the description of the Product Offering.
          name:
            type: string
            description: Name of the product. It could be the same as the name of the product offering
          productOffering:
            description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information.
            allOf:
            - description: Entity reference schema to be use for all entityRef class.
              allOf:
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
              properties:
                version:
                  type: string
                  description: Version of the product offering
          status:
            enum:
            - created
            - pendingActive
            - cancelled
            - active
            - pendingTerminate
            - terminated
            - suspended
            - aborted
            type: string
            description: Possible values for the status of the product
      description: List of products of a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/product
    promotion:
      type: array
      items:
        description: Promotion value object to contain the important information about the promotions of a customer.
        allOf:
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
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
        - description:
            type: string
            description: Description of Promotion
          lastUpdate:
            type: string
            format: date-time
            description: Latest update date of Promotion
          lifecycleStatus:
            type: string
            description: Status of Promotion, including draft/Test/WaitForApproval/Release/Suspend/Retirement.
          name:
            type: string
            description: Name of Promotion.
          type:
            type: string
            description: Type of promotion.The basic type is Award/Discount/Reduction. More types can be extended in future.
          validFor:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
            properties:
              startDateTime:
                description: Start of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
              endDateTime:
                description: End of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
      description: List of promotions of a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/promotion
    quote:
      type: array
      items:
        description: Quote value object to contain the important information about the quotes of a customer.
        allOf:
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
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
        - category:
            type: string
            description: Used to categorize the quote from a business perspective that can be useful for the CRM system (e.g. enterprise, residential, ...)
          creationDate:
            type: string
            format: date-time
            description: Date and time when the quote was created
          description:
            type: string
            description: Description of the quote
          effectiveQuoteCompletionDate:
            type: string
            format: date-time
            description: Date when the quote has been completed
          expectedFulfillmentStartDate:
            type: string
            format: date-time
            description: this is the date wished by the requester to have the requested quote item delivered
          expectedQuoteCompletionDate:
            type: string
            format: date-time
            description: This is expected date - from quote supplier - to be able to send back a response for this quote
          state:
            enum:
            - acknowledged
            - rejected
            - pending
            - inProgress
            - cancelled
            - approved
            - accepted
            - declined
            type: string
            description: Possible values for the state of the quote
          validFor:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
            properties:
              startDateTime:
                description: Start of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
              endDateTime:
                description: End of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
          version:
            type: string
            description: Quote version - if the Partner rejected the quote but negotiations still open a new version of the quote is managed
      description: List of quotes of a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/quote
    serviceProblem:
      type: array
      items:
        description: ServiceProblem value object to contain the important information about the service problems of a customer.
        allOf:
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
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
        - affectedService:
            type: array
            description: List of affected services. At least one of affectedResource, affectedService or affectedLocation should be present.
            items:
              type: object
              description: Service reference, for when Service is used by other entities.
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
              - description: Entity reference schema to be use for all entityRef class.
                allOf:
                - {}
                - {}
                - {}
          category:
            type: string
            description: 'Classifier for the problem. Settable. For example, this is used for distinguish the category of problem originator in [role].[category] format. Example: serviceProvider.declarer, supplier.originated, system.originated'
          description:
            type: string
            description: Free form text describing the Service Problem
          originatingSystem:
            type: string
            description: Indicates where the problem was generated
          priority:
            type: integer
            description: An indication varying from 1 (highest) to 10 (lowest) of how important it is for the service provider to correct the Service Problem.
          reason:
            type: string
            description: Reason, if known, for the service problem that will assist the Service Provider in understanding the underlying cause or contributing factors, enabling more accurate diagnosis and resolution. This can be set to Unknown, otherwise.
          status:
            type: string
            description: The current status of the service problem. Possible values are Submitted, Rejected, Acknowledged, In Progress [Held, Pending], Resolved, Closed, and Cancelled.
      description: List of service problems of a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/serviceProblem
    troubleTicket:
      type: array
      items:
        description: TroubleTicket value object to contain the important information about the trouble tickets for a customer.
        allOf:
        - type: object
          description: Base entity schema for use in TM Forum Open APIs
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
        - creationDate:
            type: string
            format: date-time
            description: The date on which the trouble ticket was created
          description:
            type: string
            description: Description of the trouble or issue
          expectedResolutionDate:
            type: string
            format: date-time
            description: The expected resolution date determined by the trouble ticket system
          externalIdentifier:
            type: string
            description: Additional identifier coming from an external system
          lastUpdate:
            type: string
            format: date-time
            description: The date and time that the trouble ticked was last updated
          name:
            type: string
            description: Name of the trouble ticket, typically a short description provided by the user that create the ticket
          priority:
            type: string
            description: 'The priority of the trouble ticket and how quickly the issue should be resolved. Example: Critical, High, Medium, Low. The value is set by the ticket management system considering the severity, ticket type etc...'
          requestedResolutionDate:
            type: string
            format: date-time
            description: The resolution date requested by the user
          severity:
            type: string
            description: 'The severity of the issue. Indicate the implication of the issue on the expected functionality e.g. of a system, application, service etc.. Severity values can be for example : Critical, Major, Minor'
          status:
            enum:
            - acknowledged
            - rejected
            - pending
            - held
            - inProgress
            - cancelled
            - closed
            - resolved
            type: string
            description: Possible values for the status of the trouble ticket
          statusChangeDate:
            type: string
            format: date-time
            description: The date and time the status changed.
          statusChangeReason:
            type: string
            description: The reason for changing the status
          ticketType:
            type: string
            description: represent a business type of the trouble ticket e.g. incident, complain, request
      description: List of trouble tickets for a customer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/troubleTicket
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF717_Customer360Management/blob/v5.0.1/TMF717-Customer360-v5.0.1.oas.yaml#/components/schemas/Customer360/properties/validFor
      properties:
        startDateTime:
          description: Start of the time period, using IETF-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
        endDateTime:
          description: End of the time period, using IETF-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
  type: object
  description: Object represents a consolidated Customer overview. The id of the Customer360 equals the id of the Customer. (TM Forum TMF717 Customer360 5.0.1, OpenAPI component Customer360; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  - customer
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Customer360/schema.json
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

#### Customer360 NGSI-v2 key-values Example

Here is an example of a Customer360 in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Customer360:1140",
  "type": "Customer360",
  "tmfType": "Customer360",
  "tmfId": "1140",
  "validFor": {
    "startDateTime": "2018-06-13T00:00:00.000Z",
    "endDateTime": "2019-01-11T00:00:00.000Z"
  },
  "customer": {
    "@type": "Customer360CustomerVO",
    "href": "https://host:port/tmf-api/customerManagement/v5/customer/1140",
    "id": "1140",
    "contactMedium": [
      {
        "@type": "PhoneContactMedium",
        "@baseType": "ContactMedium",
        "@schemaLocation": "/schema-registry/schema/PhoneContactMedium",
        "id": "2256789876",
        "preferred": true,
        "contactType": "homePhone",
        "validFor": {
          "startDateTime": "2018-06-13T00:00:00.000Z",
          "endDateTime": "2019-01-11T00:00:00.000Z"
        },
        "phoneNumber": "+44 7700 900105"
      },
      {
        "@type": "GeographicAddressContactMedium",
        "@baseType": "ContactMedium",
        "@schemaLocation": "/schema-registry/schema/GeographicAddressContactMedium",
        "id": "12345",
        "stateOrProvince": "NY",
        "preferred": false,
        "contactType": "homeAddress",
        "validFor": {
          "startDateTime": "2018-06-13T00:00:00.000Z",
          "endDateTime": "2019-01-11T00:00:00.000Z"
        },
        "geographicAddress": {
          "@type": "GeographicAddressRef",
          "href": "https://host:port/tmf-api/geographicAddressManagement/v5/geographicAddress/12345",
          "id": "12345",
          "@referredType": "GeographicAddress"
        },
        "city": "Exampletown",
        "country": "France",
        "postCode": "00000",
        "street1": "1 Example Street"
      }
    ],
    "engagedParty": {
      "@type": "PartyRef",
      "href": "https://host:port/tmf-api/partyManagement/v4/organization/500",
      "id": "500",
      "name": "Happy Travellers",
      "@referredType": "Organization"
    },
    "name": "Moon Football Club",
    "relatedParty": [
      {
        "@type": "RelatedPartyOrPartyRole",
        "role": "bill receiver",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://host:port/tmf-api/partyManagement/v5/organization/2777",
          "id": "2777",
          "@schemaLocation": "/schema-registry/schema/PartyRef",
          "@referredType": "Organization",
          "name": "John Doe (Accounting) Ltd"
        }
      }
    ],
    "status": "Approved",
    "validFor": {
      "startDateTime": "2018-06-12T00:00:00.000Z",
      "endDateTime": "2019-01-11T00:00:00.000Z"
    }
  },
  "account": [
    {
      "@type": "Customer360AccountVO",
      "href": "https://host:port/tmf-api/accountManagement/v5/account/5430",
      "id": "5430",
      "accountType": "Business",
      "description": "This billing account ...",
      "lastUpdate": "2018-06-14T10:30:00.000Z",
      "name": "Home Account",
      "state": "Inactive"
    }
  ],
  "agreement": [
    {
      "@type": "Customer360AgreementVO",
      "href": "https://host:port/tmf-api/agreementManagement/v4/agreement/28",
      "id": "28",
      "agreementPeriod": {
        "startDateTime": "2024-04-25T00:00:00.000Z",
        "endDateTime": "2028-04-25T00:00:00.000Z"
      },
      "agreementSpecification": {
        "@type": "AgreementSpecificationRef",
        "href": "https://host:port/tmf-api/agreementManagement/v4/agreementSpecification/9834-11",
        "id": "9834-11",
        "name": "Bandwith extender",
        "@referredType": "AgreementSpecification",
        "description": "Special agreement with higher bandwith."
      },
      "agreementType": "commercial",
      "engagedParty": [
        {
          "@type": "PartyRef",
          "href": "https://host:port/tmf-api/partyManagement/v4/organization/1140",
          "id": "1140",
          "name": "Moon Football Club",
          "@referredType": "Organization"
        }
      ],
      "name": "Summer Contract Agreement"
    }
  ],
  "appointment": [
    {
      "@type": "Customer360AppointmentVO",
      "href": "https://serverRoot/tmf-api/appointment/v4/appointment/21",
      "id": "21",
      "calendarEvent": {
        "@type": "CalendarEventRef",
        "href": "https://serverRoot/tmf-api/timeManagement/v4/calendarEvent/33",
        "id": "33",
        "name": "Intervention calendar event",
        "@referredType": "CalendarEvent"
      },
      "category": "intervention",
      "creationDate": "2018-02-01T14:40:43.000Z",
      "description": "Fix an internet connexion problem for a customer",
      "externalId": "432113",
      "lastUpdate": "2018-02-04T14:40:43.000Z",
      "status": "confirmed",
      "validFor": {
        "startDateTime": "2018-02-15T14:00:00.000Z",
        "endDateTime": "2018-02-15T16:00:00.000Z"
      }
    }
  ],
  "customerBill": [
    {
      "@type": "Customer360CustomerBillVO",
      "href": "https://server:port/tmf-api/Customer_Bill_Management/v5/customerBill/CB-123",
      "id": "CB-123",
      "billNo": "33-3419823740981023948701987340912365912873487927635901ß2084370129347-23A",
      "category": "Monthly",
      "state": "sent"
    },
    {
      "@type": "Customer360CustomerBillVO",
      "href": "https://server:port/tmf-api/Customer_Bill_Management/v5/customerBill/CB-123",
      "id": "CB-123",
      "billNo": "780123456",
      "category": "normal",
      "state": "settled"
    }
  ],
  "loyaltyAccount": [
    {
      "@type": "Customer360LoyaltyAccountVO",
      "@baseType": "PartyAccount",
      "href": "https://host:port/tmf-api/loyaltyManagement/v5/loyaltyAccount/12345",
      "id": "12345",
      "description": "Loyalty account for loyalty program member",
      "lastUpdate": "2024-05-01T20:30:52.370Z",
      "name": "Loyalty Account",
      "state": "Active",
      "accountType": "Loyalty Account",
      "relatedParty": [
        {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "Loyalty Program Member",
          "partyOrPartyRole": {
            "id": "1140",
            "href": "https://host:port/tmf-api/partyRoleManagement/v5/partyRole/1140",
            "@type": "PartyRoleRef",
            "name": "Moon Football Club",
            "@referredType": "LoyaltyProgramMember"
          }
        }
      ],
      "accountBalance": [
        {
          "id": "AB123",
          "@type": "AccountBalance",
          "amount": {
            "value": 50,
            "unit": "POINTS"
          },
          "balanceType": "LoyaltyEarningsWallet",
          "validFor": {
            "startDateTime": "2021-03-17T00:00:00.000Z",
            "endDateTime": "2022-03-17T00:00:00.000Z"
          }
        }
      ]
    }
  ],
  "partyInteraction": [
    {
      "@type": "Customer360PartyInteractionVO",
      "href": "https://host:port/partyInteraction/v5/partyInteraction/123",
      "id": "123",
      "interactionDate": {
        "startDateTime": "2019-10-02T11:36:18.758Z",
        "endDateTime": "2019-10-02T11:53:21.789Z"
      },
      "description": "Visit to store",
      "reason": "The user wanted to buy TV and internet plan",
      "status": "ongoing"
    }
  ],
  "paymentMethod": [
    {
      "@type": "Customer360PaymentMethodVO",
      "href": "https://host:port/tmf-api/paymentMethod/v5/paymentMethod/12345",
      "id": "12345",
      "description": "My gold mastercard",
      "isPreferred": true,
      "validFor": {
        "startDateTime": "2021-03-17T00:00:00.000Z",
        "endDateTime": "2024-04-16T00:00:00.000Z"
      },
      "name": "Main credit card",
      "status": "active",
      "statusDate": "2021-03-17T00:00:00.000Z"
    }
  ],
  "productOrder": [
    {
      "@type": "Customer360ProductOrderVO",
      "href": "https://host:port/productOrderingManagement/v5/productOrder/30001",
      "id": "30001",
      "category": "B2C product order",
      "completionDate": "2019-05-02T08:13:59.506Z",
      "description": "Product Order illustration sample",
      "expectedCompletionDate": "2019-05-02T08:13:59.506Z",
      "externalId": "PO-456",
      "creationDate": "2019-04-30T08:13:59.506Z",
      "priority": "1",
      "productOrderItem": [
        {
          "@type": "ProductOrderItem",
          "id": "1",
          "action": "add",
          "quantity": 1,
          "state": "completed"
        }
      ],
      "state": "completed"
    }
  ],
  "product": [
    {
      "@type": "Customer360ProductVO",
      "href": "https://host:port/productInventoryManagement/v5/product/g265-tf85",
      "id": "g265-tf85",
      "description": "product description",
      "name": "Voice Over IP Basic instance",
      "productOffering": {
        "@type": "ProductOfferingRef",
        "href": "https://host:port/productCatalogManagement/v5/productOffering/PO-101-1",
        "id": "PO-101-1",
        "name": "Voice Over IP Basic",
        "@referredType": "ProductOffering"
      },
      "status": "active"
    }
  ],
  "quote": [
    {
      "@type": "Customer360QuoteVO",
      "href": "https://host:port/quoteManagement/v4/quote/12dd-78hg",
      "id": "12dd-78hg",
      "category": "BSBS Quote",
      "creationDate": "2021-05-05T12:45:12.028Z",
      "description": "Quote illustration",
      "effectiveQuoteCompletionDate": "2021-05-21T12:45:12.028Z",
      "expectedFulfillmentStartDate": "2021-05-21T12:45:12.028Z",
      "expectedQuoteCompletionDate": "2021-05-14T12:45:12.028Z",
      "state": "approved",
      "validFor": {
        "startDateTime": "2021-05-06T12:45:12.033Z",
        "endDateTime": "2021-06-06T12:45:12.033Z"
      },
      "version": "1"
    }
  ],
  "serviceProblem": [
    {
      "@type": "Customer360ServiceProblemVO",
      "href": "https://mycsp.com:8080/tmf-api/serviceProblemManagement/v5/serviceProblem/problemxxxx0000",
      "id": "problemxxxx0000",
      "affectedService": [
        {
          "@type": "ServiceRef",
          "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/NW1_Tokyo_Osaka",
          "id": "NW1_Tokyo_Osaka",
          "@referredType": "Service"
        },
        {
          "@type": "ServiceRef",
          "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/NW1_Tokyo_xxxx",
          "id": "NW1_Tokyo_xxxx",
          "@referredType": "Service"
        }
      ],
      "category": "supplier.originated",
      "description": "connection failure between Tokyo and Osaka",
      "originatingSystem": "System_001",
      "priority": 1,
      "reason": "Network infrastructure failure",
      "status": "resolved"
    }
  ],
  "troubleTicket": [
    {
      "@type": "Customer360TroubleTicketVO",
      "href": "https://mycsp.com:8080/tmf-api/troubleTicket/v5/troubleTicket/3180",
      "id": "3180",
      "creationDate": "2019-05-31T07:34:45.968Z",
      "description": "I do not accept the last VOD charge, since the movie was constantly interrupted, I had to quit watching the movie in the middle",
      "expectedResolutionDate": "2019-06-10T07:34:45.968Z",
      "externalIdentifier": "213-9909",
      "lastUpdate": "2019-06-01T10:15:30.500Z",
      "name": "Compliant over last bill",
      "priority": "High",
      "requestedResolutionDate": "2019-05-31T07:34:45.968Z",
      "severity": "Urgent",
      "status": "pending",
      "statusChangeDate": "2019-06-01T10:15:30.500Z",
      "statusChangeReason": "Need more information from the customer",
      "ticketType": "Bill Dispute"
    }
  ],
  "source": "Adapted from the example payload 'Customer360_retrieve_example_response' of the TMF717 Customer360 5.0.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### Customer360 NGSI-v2 normalized Example

Here is an example of a Customer360 in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Customer360:1140",
  "type": "Customer360",
  "tmfType": {
    "type": "Text",
    "value": "Customer360"
  },
  "tmfId": {
    "type": "Text",
    "value": "1140"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2018-06-13T00:00:00.000Z",
      "endDateTime": "2019-01-11T00:00:00.000Z"
    }
  },
  "customer": {
    "type": "StructuredValue",
    "value": {
      "@type": "Customer360CustomerVO",
      "href": "https://host:port/tmf-api/customerManagement/v5/customer/1140",
      "id": "1140",
      "contactMedium": [
        {
          "@type": "PhoneContactMedium",
          "@baseType": "ContactMedium",
          "@schemaLocation": "/schema-registry/schema/PhoneContactMedium",
          "id": "2256789876",
          "preferred": true,
          "contactType": "homePhone",
          "validFor": {
            "startDateTime": "2018-06-13T00:00:00.000Z",
            "endDateTime": "2019-01-11T00:00:00.000Z"
          },
          "phoneNumber": "+44 7700 900105"
        },
        {
          "@type": "GeographicAddressContactMedium",
          "@baseType": "ContactMedium",
          "@schemaLocation": "/schema-registry/schema/GeographicAddressContactMedium",
          "id": "12345",
          "stateOrProvince": "NY",
          "preferred": false,
          "contactType": "homeAddress",
          "validFor": {
            "startDateTime": "2018-06-13T00:00:00.000Z",
            "endDateTime": "2019-01-11T00:00:00.000Z"
          },
          "geographicAddress": {
            "@type": "GeographicAddressRef",
            "href": "https://host:port/tmf-api/geographicAddressManagement/v5/geographicAddress/12345",
            "id": "12345",
            "@referredType": "GeographicAddress"
          },
          "city": "Exampletown",
          "country": "France",
          "postCode": "00000",
          "street1": "1 Example Street"
        }
      ],
      "engagedParty": {
        "@type": "PartyRef",
        "href": "https://host:port/tmf-api/partyManagement/v4/organization/500",
        "id": "500",
        "name": "Happy Travellers",
        "@referredType": "Organization"
      },
      "name": "Moon Football Club",
      "relatedParty": [
        {
          "@type": "RelatedPartyOrPartyRole",
          "role": "bill receiver",
          "partyOrPartyRole": {
            "@type": "PartyRef",
            "href": "https://host:port/tmf-api/partyManagement/v5/organization/2777",
            "id": "2777",
            "@schemaLocation": "/schema-registry/schema/PartyRef",
            "@referredType": "Organization",
            "name": "John Doe (Accounting) Ltd"
          }
        }
      ],
      "status": "Approved",
      "validFor": {
        "startDateTime": "2018-06-12T00:00:00.000Z",
        "endDateTime": "2019-01-11T00:00:00.000Z"
      }
    }
  },
  "account": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Customer360AccountVO",
        "href": "https://host:port/tmf-api/accountManagement/v5/account/5430",
        "id": "5430",
        "accountType": "Business",
        "description": "This billing account ...",
        "lastUpdate": "2018-06-14T10:30:00.000Z",
        "name": "Home Account",
        "state": "Inactive"
      }
    ]
  },
  "agreement": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Customer360AgreementVO",
        "href": "https://host:port/tmf-api/agreementManagement/v4/agreement/28",
        "id": "28",
        "agreementPeriod": {
          "startDateTime": "2024-04-25T00:00:00.000Z",
          "endDateTime": "2028-04-25T00:00:00.000Z"
        },
        "agreementSpecification": {
          "@type": "AgreementSpecificationRef",
          "href": "https://host:port/tmf-api/agreementManagement/v4/agreementSpecification/9834-11",
          "id": "9834-11",
          "name": "Bandwith extender",
          "@referredType": "AgreementSpecification",
          "description": "Special agreement with higher bandwith."
        },
        "agreementType": "commercial",
        "engagedParty": [
          {
            "@type": "PartyRef",
            "href": "https://host:port/tmf-api/partyManagement/v4/organization/1140",
            "id": "1140",
            "name": "Moon Football Club",
            "@referredType": "Organization"
          }
        ],
        "name": "Summer Contract Agreement"
      }
    ]
  },
  "appointment": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Customer360AppointmentVO",
        "href": "https://serverRoot/tmf-api/appointment/v4/appointment/21",
        "id": "21",
        "calendarEvent": {
          "@type": "CalendarEventRef",
          "href": "https://serverRoot/tmf-api/timeManagement/v4/calendarEvent/33",
          "id": "33",
          "name": "Intervention calendar event",
          "@referredType": "CalendarEvent"
        },
        "category": "intervention",
        "creationDate": "2018-02-01T14:40:43.000Z",
        "description": "Fix an internet connexion problem for a customer",
        "externalId": "432113",
        "lastUpdate": "2018-02-04T14:40:43.000Z",
        "status": "confirmed",
        "validFor": {
          "startDateTime": "2018-02-15T14:00:00.000Z",
          "endDateTime": "2018-02-15T16:00:00.000Z"
        }
      }
    ]
  },
  "customerBill": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Customer360CustomerBillVO",
        "href": "https://server:port/tmf-api/Customer_Bill_Management/v5/customerBill/CB-123",
        "id": "CB-123",
        "billNo": "33-3419823740981023948701987340912365912873487927635901ß2084370129347-23A",
        "category": "Monthly",
        "state": "sent"
      },
      {
        "@type": "Customer360CustomerBillVO",
        "href": "https://server:port/tmf-api/Customer_Bill_Management/v5/customerBill/CB-123",
        "id": "CB-123",
        "billNo": "780123456",
        "category": "normal",
        "state": "settled"
      }
    ]
  },
  "loyaltyAccount": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Customer360LoyaltyAccountVO",
        "@baseType": "PartyAccount",
        "href": "https://host:port/tmf-api/loyaltyManagement/v5/loyaltyAccount/12345",
        "id": "12345",
        "description": "Loyalty account for loyalty program member",
        "lastUpdate": "2024-05-01T20:30:52.370Z",
        "name": "Loyalty Account",
        "state": "Active",
        "accountType": "Loyalty Account",
        "relatedParty": [
          {
            "@type": "RelatedPartyRefOrPartyRoleRef",
            "role": "Loyalty Program Member",
            "partyOrPartyRole": {
              "id": "1140",
              "href": "https://host:port/tmf-api/partyRoleManagement/v5/partyRole/1140",
              "@type": "PartyRoleRef",
              "name": "Moon Football Club",
              "@referredType": "LoyaltyProgramMember"
            }
          }
        ],
        "accountBalance": [
          {
            "id": "AB123",
            "@type": "AccountBalance",
            "amount": {
              "value": 50,
              "unit": "POINTS"
            },
            "balanceType": "LoyaltyEarningsWallet",
            "validFor": {
              "startDateTime": "2021-03-17T00:00:00.000Z",
              "endDateTime": "2022-03-17T00:00:00.000Z"
            }
          }
        ]
      }
    ]
  },
  "partyInteraction": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Customer360PartyInteractionVO",
        "href": "https://host:port/partyInteraction/v5/partyInteraction/123",
        "id": "123",
        "interactionDate": {
          "startDateTime": "2019-10-02T11:36:18.758Z",
          "endDateTime": "2019-10-02T11:53:21.789Z"
        },
        "description": "Visit to store",
        "reason": "The user wanted to buy TV and internet plan",
        "status": "ongoing"
      }
    ]
  },
  "paymentMethod": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Customer360PaymentMethodVO",
        "href": "https://host:port/tmf-api/paymentMethod/v5/paymentMethod/12345",
        "id": "12345",
        "description": "My gold mastercard",
        "isPreferred": true,
        "validFor": {
          "startDateTime": "2021-03-17T00:00:00.000Z",
          "endDateTime": "2024-04-16T00:00:00.000Z"
        },
        "name": "Main credit card",
        "status": "active",
        "statusDate": "2021-03-17T00:00:00.000Z"
      }
    ]
  },
  "productOrder": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Customer360ProductOrderVO",
        "href": "https://host:port/productOrderingManagement/v5/productOrder/30001",
        "id": "30001",
        "category": "B2C product order",
        "completionDate": "2019-05-02T08:13:59.506Z",
        "description": "Product Order illustration sample",
        "expectedCompletionDate": "2019-05-02T08:13:59.506Z",
        "externalId": "PO-456",
        "creationDate": "2019-04-30T08:13:59.506Z",
        "priority": "1",
        "productOrderItem": [
          {
            "@type": "ProductOrderItem",
            "id": "1",
            "action": "add",
            "quantity": 1,
            "state": "completed"
          }
        ],
        "state": "completed"
      }
    ]
  },
  "product": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Customer360ProductVO",
        "href": "https://host:port/productInventoryManagement/v5/product/g265-tf85",
        "id": "g265-tf85",
        "description": "product description",
        "name": "Voice Over IP Basic instance",
        "productOffering": {
          "@type": "ProductOfferingRef",
          "href": "https://host:port/productCatalogManagement/v5/productOffering/PO-101-1",
          "id": "PO-101-1",
          "name": "Voice Over IP Basic",
          "@referredType": "ProductOffering"
        },
        "status": "active"
      }
    ]
  },
  "quote": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Customer360QuoteVO",
        "href": "https://host:port/quoteManagement/v4/quote/12dd-78hg",
        "id": "12dd-78hg",
        "category": "BSBS Quote",
        "creationDate": "2021-05-05T12:45:12.028Z",
        "description": "Quote illustration",
        "effectiveQuoteCompletionDate": "2021-05-21T12:45:12.028Z",
        "expectedFulfillmentStartDate": "2021-05-21T12:45:12.028Z",
        "expectedQuoteCompletionDate": "2021-05-14T12:45:12.028Z",
        "state": "approved",
        "validFor": {
          "startDateTime": "2021-05-06T12:45:12.033Z",
          "endDateTime": "2021-06-06T12:45:12.033Z"
        },
        "version": "1"
      }
    ]
  },
  "serviceProblem": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Customer360ServiceProblemVO",
        "href": "https://mycsp.com:8080/tmf-api/serviceProblemManagement/v5/serviceProblem/problemxxxx0000",
        "id": "problemxxxx0000",
        "affectedService": [
          {
            "@type": "ServiceRef",
            "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/NW1_Tokyo_Osaka",
            "id": "NW1_Tokyo_Osaka",
            "@referredType": "Service"
          },
          {
            "@type": "ServiceRef",
            "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/NW1_Tokyo_xxxx",
            "id": "NW1_Tokyo_xxxx",
            "@referredType": "Service"
          }
        ],
        "category": "supplier.originated",
        "description": "connection failure between Tokyo and Osaka",
        "originatingSystem": "System_001",
        "priority": 1,
        "reason": "Network infrastructure failure",
        "status": "resolved"
      }
    ]
  },
  "troubleTicket": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Customer360TroubleTicketVO",
        "href": "https://mycsp.com:8080/tmf-api/troubleTicket/v5/troubleTicket/3180",
        "id": "3180",
        "creationDate": "2019-05-31T07:34:45.968Z",
        "description": "I do not accept the last VOD charge, since the movie was constantly interrupted, I had to quit watching the movie in the middle",
        "expectedResolutionDate": "2019-06-10T07:34:45.968Z",
        "externalIdentifier": "213-9909",
        "lastUpdate": "2019-06-01T10:15:30.500Z",
        "name": "Compliant over last bill",
        "priority": "High",
        "requestedResolutionDate": "2019-05-31T07:34:45.968Z",
        "severity": "Urgent",
        "status": "pending",
        "statusChangeDate": "2019-06-01T10:15:30.500Z",
        "statusChangeReason": "Need more information from the customer",
        "ticketType": "Bill Dispute"
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Customer360_retrieve_example_response' of the TMF717 Customer360 5.0.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### Customer360 NGSI-LD key-values Example

Here is an example of a Customer360 in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Customer360:1140",
  "type": "Customer360",
  "tmfType": "Customer360",
  "tmfId": "1140",
  "validFor": {
    "startDateTime": "2018-06-13T00:00:00.000Z",
    "endDateTime": "2019-01-11T00:00:00.000Z"
  },
  "customer": {
    "@type": "Customer360CustomerVO",
    "href": "https://host:port/tmf-api/customerManagement/v5/customer/1140",
    "id": "1140",
    "contactMedium": [
      {
        "@type": "PhoneContactMedium",
        "@baseType": "ContactMedium",
        "@schemaLocation": "/schema-registry/schema/PhoneContactMedium",
        "id": "2256789876",
        "preferred": true,
        "contactType": "homePhone",
        "validFor": {
          "startDateTime": "2018-06-13T00:00:00.000Z",
          "endDateTime": "2019-01-11T00:00:00.000Z"
        },
        "phoneNumber": "+44 7700 900105"
      },
      {
        "@type": "GeographicAddressContactMedium",
        "@baseType": "ContactMedium",
        "@schemaLocation": "/schema-registry/schema/GeographicAddressContactMedium",
        "id": "12345",
        "stateOrProvince": "NY",
        "preferred": false,
        "contactType": "homeAddress",
        "validFor": {
          "startDateTime": "2018-06-13T00:00:00.000Z",
          "endDateTime": "2019-01-11T00:00:00.000Z"
        },
        "geographicAddress": {
          "@type": "GeographicAddressRef",
          "href": "https://host:port/tmf-api/geographicAddressManagement/v5/geographicAddress/12345",
          "id": "12345",
          "@referredType": "GeographicAddress"
        },
        "city": "Exampletown",
        "country": "France",
        "postCode": "00000",
        "street1": "1 Example Street"
      }
    ],
    "engagedParty": {
      "@type": "PartyRef",
      "href": "https://host:port/tmf-api/partyManagement/v4/organization/500",
      "id": "500",
      "name": "Happy Travellers",
      "@referredType": "Organization"
    },
    "name": "Moon Football Club",
    "relatedParty": [
      {
        "@type": "RelatedPartyOrPartyRole",
        "role": "bill receiver",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://host:port/tmf-api/partyManagement/v5/organization/2777",
          "id": "2777",
          "@schemaLocation": "/schema-registry/schema/PartyRef",
          "@referredType": "Organization",
          "name": "John Doe (Accounting) Ltd"
        }
      }
    ],
    "status": "Approved",
    "validFor": {
      "startDateTime": "2018-06-12T00:00:00.000Z",
      "endDateTime": "2019-01-11T00:00:00.000Z"
    }
  },
  "account": [
    {
      "@type": "Customer360AccountVO",
      "href": "https://host:port/tmf-api/accountManagement/v5/account/5430",
      "id": "5430",
      "accountType": "Business",
      "description": "This billing account ...",
      "lastUpdate": "2018-06-14T10:30:00.000Z",
      "name": "Home Account",
      "state": "Inactive"
    }
  ],
  "agreement": [
    {
      "@type": "Customer360AgreementVO",
      "href": "https://host:port/tmf-api/agreementManagement/v4/agreement/28",
      "id": "28",
      "agreementPeriod": {
        "startDateTime": "2024-04-25T00:00:00.000Z",
        "endDateTime": "2028-04-25T00:00:00.000Z"
      },
      "agreementSpecification": {
        "@type": "AgreementSpecificationRef",
        "href": "https://host:port/tmf-api/agreementManagement/v4/agreementSpecification/9834-11",
        "id": "9834-11",
        "name": "Bandwith extender",
        "@referredType": "AgreementSpecification",
        "description": "Special agreement with higher bandwith."
      },
      "agreementType": "commercial",
      "engagedParty": [
        {
          "@type": "PartyRef",
          "href": "https://host:port/tmf-api/partyManagement/v4/organization/1140",
          "id": "1140",
          "name": "Moon Football Club",
          "@referredType": "Organization"
        }
      ],
      "name": "Summer Contract Agreement"
    }
  ],
  "appointment": [
    {
      "@type": "Customer360AppointmentVO",
      "href": "https://serverRoot/tmf-api/appointment/v4/appointment/21",
      "id": "21",
      "calendarEvent": {
        "@type": "CalendarEventRef",
        "href": "https://serverRoot/tmf-api/timeManagement/v4/calendarEvent/33",
        "id": "33",
        "name": "Intervention calendar event",
        "@referredType": "CalendarEvent"
      },
      "category": "intervention",
      "creationDate": "2018-02-01T14:40:43.000Z",
      "description": "Fix an internet connexion problem for a customer",
      "externalId": "432113",
      "lastUpdate": "2018-02-04T14:40:43.000Z",
      "status": "confirmed",
      "validFor": {
        "startDateTime": "2018-02-15T14:00:00.000Z",
        "endDateTime": "2018-02-15T16:00:00.000Z"
      }
    }
  ],
  "customerBill": [
    {
      "@type": "Customer360CustomerBillVO",
      "href": "https://server:port/tmf-api/Customer_Bill_Management/v5/customerBill/CB-123",
      "id": "CB-123",
      "billNo": "33-3419823740981023948701987340912365912873487927635901ß2084370129347-23A",
      "category": "Monthly",
      "state": "sent"
    },
    {
      "@type": "Customer360CustomerBillVO",
      "href": "https://server:port/tmf-api/Customer_Bill_Management/v5/customerBill/CB-123",
      "id": "CB-123",
      "billNo": "780123456",
      "category": "normal",
      "state": "settled"
    }
  ],
  "loyaltyAccount": [
    {
      "@type": "Customer360LoyaltyAccountVO",
      "@baseType": "PartyAccount",
      "href": "https://host:port/tmf-api/loyaltyManagement/v5/loyaltyAccount/12345",
      "id": "12345",
      "description": "Loyalty account for loyalty program member",
      "lastUpdate": "2024-05-01T20:30:52.370Z",
      "name": "Loyalty Account",
      "state": "Active",
      "accountType": "Loyalty Account",
      "relatedParty": [
        {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "Loyalty Program Member",
          "partyOrPartyRole": {
            "id": "1140",
            "href": "https://host:port/tmf-api/partyRoleManagement/v5/partyRole/1140",
            "@type": "PartyRoleRef",
            "name": "Moon Football Club",
            "@referredType": "LoyaltyProgramMember"
          }
        }
      ],
      "accountBalance": [
        {
          "id": "AB123",
          "@type": "AccountBalance",
          "amount": {
            "value": 50,
            "unit": "POINTS"
          },
          "balanceType": "LoyaltyEarningsWallet",
          "validFor": {
            "startDateTime": "2021-03-17T00:00:00.000Z",
            "endDateTime": "2022-03-17T00:00:00.000Z"
          }
        }
      ]
    }
  ],
  "partyInteraction": [
    {
      "@type": "Customer360PartyInteractionVO",
      "href": "https://host:port/partyInteraction/v5/partyInteraction/123",
      "id": "123",
      "interactionDate": {
        "startDateTime": "2019-10-02T11:36:18.758Z",
        "endDateTime": "2019-10-02T11:53:21.789Z"
      },
      "description": "Visit to store",
      "reason": "The user wanted to buy TV and internet plan",
      "status": "ongoing"
    }
  ],
  "paymentMethod": [
    {
      "@type": "Customer360PaymentMethodVO",
      "href": "https://host:port/tmf-api/paymentMethod/v5/paymentMethod/12345",
      "id": "12345",
      "description": "My gold mastercard",
      "isPreferred": true,
      "validFor": {
        "startDateTime": "2021-03-17T00:00:00.000Z",
        "endDateTime": "2024-04-16T00:00:00.000Z"
      },
      "name": "Main credit card",
      "status": "active",
      "statusDate": "2021-03-17T00:00:00.000Z"
    }
  ],
  "productOrder": [
    {
      "@type": "Customer360ProductOrderVO",
      "href": "https://host:port/productOrderingManagement/v5/productOrder/30001",
      "id": "30001",
      "category": "B2C product order",
      "completionDate": "2019-05-02T08:13:59.506Z",
      "description": "Product Order illustration sample",
      "expectedCompletionDate": "2019-05-02T08:13:59.506Z",
      "externalId": "PO-456",
      "creationDate": "2019-04-30T08:13:59.506Z",
      "priority": "1",
      "productOrderItem": [
        {
          "@type": "ProductOrderItem",
          "id": "1",
          "action": "add",
          "quantity": 1,
          "state": "completed"
        }
      ],
      "state": "completed"
    }
  ],
  "product": [
    {
      "@type": "Customer360ProductVO",
      "href": "https://host:port/productInventoryManagement/v5/product/g265-tf85",
      "id": "g265-tf85",
      "description": "product description",
      "name": "Voice Over IP Basic instance",
      "productOffering": {
        "@type": "ProductOfferingRef",
        "href": "https://host:port/productCatalogManagement/v5/productOffering/PO-101-1",
        "id": "PO-101-1",
        "name": "Voice Over IP Basic",
        "@referredType": "ProductOffering"
      },
      "status": "active"
    }
  ],
  "quote": [
    {
      "@type": "Customer360QuoteVO",
      "href": "https://host:port/quoteManagement/v4/quote/12dd-78hg",
      "id": "12dd-78hg",
      "category": "BSBS Quote",
      "creationDate": "2021-05-05T12:45:12.028Z",
      "description": "Quote illustration",
      "effectiveQuoteCompletionDate": "2021-05-21T12:45:12.028Z",
      "expectedFulfillmentStartDate": "2021-05-21T12:45:12.028Z",
      "expectedQuoteCompletionDate": "2021-05-14T12:45:12.028Z",
      "state": "approved",
      "validFor": {
        "startDateTime": "2021-05-06T12:45:12.033Z",
        "endDateTime": "2021-06-06T12:45:12.033Z"
      },
      "version": "1"
    }
  ],
  "serviceProblem": [
    {
      "@type": "Customer360ServiceProblemVO",
      "href": "https://mycsp.com:8080/tmf-api/serviceProblemManagement/v5/serviceProblem/problemxxxx0000",
      "id": "problemxxxx0000",
      "affectedService": [
        {
          "@type": "ServiceRef",
          "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/NW1_Tokyo_Osaka",
          "id": "NW1_Tokyo_Osaka",
          "@referredType": "Service"
        },
        {
          "@type": "ServiceRef",
          "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/NW1_Tokyo_xxxx",
          "id": "NW1_Tokyo_xxxx",
          "@referredType": "Service"
        }
      ],
      "category": "supplier.originated",
      "description": "connection failure between Tokyo and Osaka",
      "originatingSystem": "System_001",
      "priority": 1,
      "reason": "Network infrastructure failure",
      "status": "resolved"
    }
  ],
  "troubleTicket": [
    {
      "@type": "Customer360TroubleTicketVO",
      "href": "https://mycsp.com:8080/tmf-api/troubleTicket/v5/troubleTicket/3180",
      "id": "3180",
      "creationDate": "2019-05-31T07:34:45.968Z",
      "description": "I do not accept the last VOD charge, since the movie was constantly interrupted, I had to quit watching the movie in the middle",
      "expectedResolutionDate": "2019-06-10T07:34:45.968Z",
      "externalIdentifier": "213-9909",
      "lastUpdate": "2019-06-01T10:15:30.500Z",
      "name": "Compliant over last bill",
      "priority": "High",
      "requestedResolutionDate": "2019-05-31T07:34:45.968Z",
      "severity": "Urgent",
      "status": "pending",
      "statusChangeDate": "2019-06-01T10:15:30.500Z",
      "statusChangeReason": "Need more information from the customer",
      "ticketType": "Bill Dispute"
    }
  ],
  "source": "Adapted from the example payload 'Customer360_retrieve_example_response' of the TMF717 Customer360 5.0.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Customer360/context.jsonld"
  ]
}
```

</details>

#### Customer360 NGSI-LD normalized Example

Here is an example of a Customer360 in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Customer360:1140",
  "type": "Customer360",
  "tmfType": {
    "type": "Property",
    "value": "Customer360"
  },
  "tmfId": {
    "type": "Property",
    "value": "1140"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2018-06-13T00:00:00.000Z",
      "endDateTime": "2019-01-11T00:00:00.000Z"
    }
  },
  "customer": {
    "type": "Property",
    "value": {
      "@type": "Customer360CustomerVO",
      "href": "https://host:port/tmf-api/customerManagement/v5/customer/1140",
      "id": "1140",
      "contactMedium": [
        {
          "@type": "PhoneContactMedium",
          "@baseType": "ContactMedium",
          "@schemaLocation": "/schema-registry/schema/PhoneContactMedium",
          "id": "2256789876",
          "preferred": true,
          "contactType": "homePhone",
          "validFor": {
            "startDateTime": "2018-06-13T00:00:00.000Z",
            "endDateTime": "2019-01-11T00:00:00.000Z"
          },
          "phoneNumber": "+44 7700 900105"
        },
        {
          "@type": "GeographicAddressContactMedium",
          "@baseType": "ContactMedium",
          "@schemaLocation": "/schema-registry/schema/GeographicAddressContactMedium",
          "id": "12345",
          "stateOrProvince": "NY",
          "preferred": false,
          "contactType": "homeAddress",
          "validFor": {
            "startDateTime": "2018-06-13T00:00:00.000Z",
            "endDateTime": "2019-01-11T00:00:00.000Z"
          },
          "geographicAddress": {
            "@type": "GeographicAddressRef",
            "href": "https://host:port/tmf-api/geographicAddressManagement/v5/geographicAddress/12345",
            "id": "12345",
            "@referredType": "GeographicAddress"
          },
          "city": "Exampletown",
          "country": "France",
          "postCode": "00000",
          "street1": "1 Example Street"
        }
      ],
      "engagedParty": {
        "@type": "PartyRef",
        "href": "https://host:port/tmf-api/partyManagement/v4/organization/500",
        "id": "500",
        "name": "Happy Travellers",
        "@referredType": "Organization"
      },
      "name": "Moon Football Club",
      "relatedParty": [
        {
          "@type": "RelatedPartyOrPartyRole",
          "role": "bill receiver",
          "partyOrPartyRole": {
            "@type": "PartyRef",
            "href": "https://host:port/tmf-api/partyManagement/v5/organization/2777",
            "id": "2777",
            "@schemaLocation": "/schema-registry/schema/PartyRef",
            "@referredType": "Organization",
            "name": "John Doe (Accounting) Ltd"
          }
        }
      ],
      "status": "Approved",
      "validFor": {
        "startDateTime": "2018-06-12T00:00:00.000Z",
        "endDateTime": "2019-01-11T00:00:00.000Z"
      }
    }
  },
  "account": {
    "type": "Property",
    "value": [
      {
        "@type": "Customer360AccountVO",
        "href": "https://host:port/tmf-api/accountManagement/v5/account/5430",
        "id": "5430",
        "accountType": "Business",
        "description": "This billing account ...",
        "lastUpdate": "2018-06-14T10:30:00.000Z",
        "name": "Home Account",
        "state": "Inactive"
      }
    ]
  },
  "agreement": {
    "type": "Property",
    "value": [
      {
        "@type": "Customer360AgreementVO",
        "href": "https://host:port/tmf-api/agreementManagement/v4/agreement/28",
        "id": "28",
        "agreementPeriod": {
          "startDateTime": "2024-04-25T00:00:00.000Z",
          "endDateTime": "2028-04-25T00:00:00.000Z"
        },
        "agreementSpecification": {
          "@type": "AgreementSpecificationRef",
          "href": "https://host:port/tmf-api/agreementManagement/v4/agreementSpecification/9834-11",
          "id": "9834-11",
          "name": "Bandwith extender",
          "@referredType": "AgreementSpecification",
          "description": "Special agreement with higher bandwith."
        },
        "agreementType": "commercial",
        "engagedParty": [
          {
            "@type": "PartyRef",
            "href": "https://host:port/tmf-api/partyManagement/v4/organization/1140",
            "id": "1140",
            "name": "Moon Football Club",
            "@referredType": "Organization"
          }
        ],
        "name": "Summer Contract Agreement"
      }
    ]
  },
  "appointment": {
    "type": "Property",
    "value": [
      {
        "@type": "Customer360AppointmentVO",
        "href": "https://serverRoot/tmf-api/appointment/v4/appointment/21",
        "id": "21",
        "calendarEvent": {
          "@type": "CalendarEventRef",
          "href": "https://serverRoot/tmf-api/timeManagement/v4/calendarEvent/33",
          "id": "33",
          "name": "Intervention calendar event",
          "@referredType": "CalendarEvent"
        },
        "category": "intervention",
        "creationDate": "2018-02-01T14:40:43.000Z",
        "description": "Fix an internet connexion problem for a customer",
        "externalId": "432113",
        "lastUpdate": "2018-02-04T14:40:43.000Z",
        "status": "confirmed",
        "validFor": {
          "startDateTime": "2018-02-15T14:00:00.000Z",
          "endDateTime": "2018-02-15T16:00:00.000Z"
        }
      }
    ]
  },
  "customerBill": {
    "type": "Property",
    "value": [
      {
        "@type": "Customer360CustomerBillVO",
        "href": "https://server:port/tmf-api/Customer_Bill_Management/v5/customerBill/CB-123",
        "id": "CB-123",
        "billNo": "33-3419823740981023948701987340912365912873487927635901ß2084370129347-23A",
        "category": "Monthly",
        "state": "sent"
      },
      {
        "@type": "Customer360CustomerBillVO",
        "href": "https://server:port/tmf-api/Customer_Bill_Management/v5/customerBill/CB-123",
        "id": "CB-123",
        "billNo": "780123456",
        "category": "normal",
        "state": "settled"
      }
    ]
  },
  "loyaltyAccount": {
    "type": "Property",
    "value": [
      {
        "@type": "Customer360LoyaltyAccountVO",
        "@baseType": "PartyAccount",
        "href": "https://host:port/tmf-api/loyaltyManagement/v5/loyaltyAccount/12345",
        "id": "12345",
        "description": "Loyalty account for loyalty program member",
        "lastUpdate": "2024-05-01T20:30:52.370Z",
        "name": "Loyalty Account",
        "state": "Active",
        "accountType": "Loyalty Account",
        "relatedParty": [
          {
            "@type": "RelatedPartyRefOrPartyRoleRef",
            "role": "Loyalty Program Member",
            "partyOrPartyRole": {
              "id": "1140",
              "href": "https://host:port/tmf-api/partyRoleManagement/v5/partyRole/1140",
              "@type": "PartyRoleRef",
              "name": "Moon Football Club",
              "@referredType": "LoyaltyProgramMember"
            }
          }
        ],
        "accountBalance": [
          {
            "id": "AB123",
            "@type": "AccountBalance",
            "amount": {
              "value": 50,
              "unit": "POINTS"
            },
            "balanceType": "LoyaltyEarningsWallet",
            "validFor": {
              "startDateTime": "2021-03-17T00:00:00.000Z",
              "endDateTime": "2022-03-17T00:00:00.000Z"
            }
          }
        ]
      }
    ]
  },
  "partyInteraction": {
    "type": "Property",
    "value": [
      {
        "@type": "Customer360PartyInteractionVO",
        "href": "https://host:port/partyInteraction/v5/partyInteraction/123",
        "id": "123",
        "interactionDate": {
          "startDateTime": "2019-10-02T11:36:18.758Z",
          "endDateTime": "2019-10-02T11:53:21.789Z"
        },
        "description": "Visit to store",
        "reason": "The user wanted to buy TV and internet plan",
        "status": "ongoing"
      }
    ]
  },
  "paymentMethod": {
    "type": "Property",
    "value": [
      {
        "@type": "Customer360PaymentMethodVO",
        "href": "https://host:port/tmf-api/paymentMethod/v5/paymentMethod/12345",
        "id": "12345",
        "description": "My gold mastercard",
        "isPreferred": true,
        "validFor": {
          "startDateTime": "2021-03-17T00:00:00.000Z",
          "endDateTime": "2024-04-16T00:00:00.000Z"
        },
        "name": "Main credit card",
        "status": "active",
        "statusDate": "2021-03-17T00:00:00.000Z"
      }
    ]
  },
  "productOrder": {
    "type": "Property",
    "value": [
      {
        "@type": "Customer360ProductOrderVO",
        "href": "https://host:port/productOrderingManagement/v5/productOrder/30001",
        "id": "30001",
        "category": "B2C product order",
        "completionDate": "2019-05-02T08:13:59.506Z",
        "description": "Product Order illustration sample",
        "expectedCompletionDate": "2019-05-02T08:13:59.506Z",
        "externalId": "PO-456",
        "creationDate": "2019-04-30T08:13:59.506Z",
        "priority": "1",
        "productOrderItem": [
          {
            "@type": "ProductOrderItem",
            "id": "1",
            "action": "add",
            "quantity": 1,
            "state": "completed"
          }
        ],
        "state": "completed"
      }
    ]
  },
  "product": {
    "type": "Property",
    "value": [
      {
        "@type": "Customer360ProductVO",
        "href": "https://host:port/productInventoryManagement/v5/product/g265-tf85",
        "id": "g265-tf85",
        "description": "product description",
        "name": "Voice Over IP Basic instance",
        "productOffering": {
          "@type": "ProductOfferingRef",
          "href": "https://host:port/productCatalogManagement/v5/productOffering/PO-101-1",
          "id": "PO-101-1",
          "name": "Voice Over IP Basic",
          "@referredType": "ProductOffering"
        },
        "status": "active"
      }
    ]
  },
  "quote": {
    "type": "Property",
    "value": [
      {
        "@type": "Customer360QuoteVO",
        "href": "https://host:port/quoteManagement/v4/quote/12dd-78hg",
        "id": "12dd-78hg",
        "category": "BSBS Quote",
        "creationDate": "2021-05-05T12:45:12.028Z",
        "description": "Quote illustration",
        "effectiveQuoteCompletionDate": "2021-05-21T12:45:12.028Z",
        "expectedFulfillmentStartDate": "2021-05-21T12:45:12.028Z",
        "expectedQuoteCompletionDate": "2021-05-14T12:45:12.028Z",
        "state": "approved",
        "validFor": {
          "startDateTime": "2021-05-06T12:45:12.033Z",
          "endDateTime": "2021-06-06T12:45:12.033Z"
        },
        "version": "1"
      }
    ]
  },
  "serviceProblem": {
    "type": "Property",
    "value": [
      {
        "@type": "Customer360ServiceProblemVO",
        "href": "https://mycsp.com:8080/tmf-api/serviceProblemManagement/v5/serviceProblem/problemxxxx0000",
        "id": "problemxxxx0000",
        "affectedService": [
          {
            "@type": "ServiceRef",
            "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/NW1_Tokyo_Osaka",
            "id": "NW1_Tokyo_Osaka",
            "@referredType": "Service"
          },
          {
            "@type": "ServiceRef",
            "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/NW1_Tokyo_xxxx",
            "id": "NW1_Tokyo_xxxx",
            "@referredType": "Service"
          }
        ],
        "category": "supplier.originated",
        "description": "connection failure between Tokyo and Osaka",
        "originatingSystem": "System_001",
        "priority": 1,
        "reason": "Network infrastructure failure",
        "status": "resolved"
      }
    ]
  },
  "troubleTicket": {
    "type": "Property",
    "value": [
      {
        "@type": "Customer360TroubleTicketVO",
        "href": "https://mycsp.com:8080/tmf-api/troubleTicket/v5/troubleTicket/3180",
        "id": "3180",
        "creationDate": "2019-05-31T07:34:45.968Z",
        "description": "I do not accept the last VOD charge, since the movie was constantly interrupted, I had to quit watching the movie in the middle",
        "expectedResolutionDate": "2019-06-10T07:34:45.968Z",
        "externalIdentifier": "213-9909",
        "lastUpdate": "2019-06-01T10:15:30.500Z",
        "name": "Compliant over last bill",
        "priority": "High",
        "requestedResolutionDate": "2019-05-31T07:34:45.968Z",
        "severity": "Urgent",
        "status": "pending",
        "statusChangeDate": "2019-06-01T10:15:30.500Z",
        "statusChangeReason": "Need more information from the customer",
        "ticketType": "Bill Dispute"
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Customer360_retrieve_example_response' of the TMF717 Customer360 5.0.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Customer360/context.jsonld"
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

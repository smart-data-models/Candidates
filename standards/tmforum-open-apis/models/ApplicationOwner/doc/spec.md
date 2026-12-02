<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ApplicationOwner
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Application Owner represents the role played by the organization that owns an Application that can consume API products. It's a specialization of a PartyRole in the Open Gateway context. (TM Forum TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1, OpenAPI component ApplicationOwner; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ApplicationOwner:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ApplicationOwner'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ApplicationOwner' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ApplicationOwner:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: A word, term, or phrase by which the ApplicationOwner is known and distinguished from other PartyRoles. It's the name of the ApplicationOwner unique entity. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/name](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/name)
- `description[string]`: A description of the ApplicationOwner. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/description](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/description)
- `engagedParty[*]`: Application Organization represents a group of people identified by shared interests or purpose. Examples include business, department and enterprise. Because of the complex nature of many businesses, both organizations and organization units are represented by the same data. It's a specialization of Party in the Open Gateway context. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/engagedParty](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/engagedParty)
- `channelPartner[uri]`: Party role reference. A party role represents the part played by a party in a given context. In TMF this is a PartyRoleRef object; here the NGSI-LD id of the referenced PartyRole entity (urn:ngsi-ld:PartyRole:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/channelPartner](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/channelPartner)
- `approvalStatus[string]`: Valid values for an ApprovalStatus in the context of an approval process. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/approvalStatus](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/approvalStatus)
- `approvalStatusReason[string]`: The reason why the approval status changed. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/approvalStatusReason](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/approvalStatusReason)
- `status[string]`: Used to track the lifecycle status of the ApplicationOwner in Channel Partner IT. So this attribute is allowed to be contributed by the Channel Partner and patchable. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/status](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/status)
- `statusReason[string]`: A string providing an explanation on the value of the Status lifecycle. For instance if the Status is Rejected, statusReason will provide the reason for rejection. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/statusReason](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/statusReason)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/validFor](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `creationDate[date-time]`: Date and time when the ApplicationOwner was created. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/creationDate](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/creationDate)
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
ApplicationOwner:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ApplicationOwner:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ApplicationOwner
      description: NGSI-LD Entity type. It must be equal to 'ApplicationOwner'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ApplicationOwner'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ApplicationOwner:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      description: A word, term, or phrase by which the ApplicationOwner is known and distinguished from other PartyRoles. It's the name of the ApplicationOwner unique entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/name
    description:
      type: string
      description: A description of the ApplicationOwner.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/description
    engagedParty:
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
      - name:
          type: string
          description: Organization name (department name for example)
        nameType:
          type: string
          description: 'Type of the name : Co, Inc, Ltd, etc.'
        tradingName:
          type: string
          description: Name that the organization (unit) trades under
        organizationType:
          enum:
          - dpv:AcademicScientificOrganisation
          - dpv:ForProfitOrganisation
          - dpv:GovernmentalOrganisation
          - dpv:IndustryConsortium
          - dpv:InternationalOrganisation
          - dpv:NonGovernmentalOrganisation
          - dpv:NonProfitOrganisation
          - dpv:OrganisationalUnit
          type: string
          description: Valid values for a type of organization based on W3C Data Privacy Vocabulary v2 https://w3c.github.io/dpv/2.0/dpv.
        organizationIdentification:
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
            - identificationId:
                type: string
                description: Identifier
              issuingAuthority:
                type: string
                description: Authority which has issued the identifier (chamber of commerce...)
              issuingDate:
                type: string
                format: date-time
                description: Date at which the identifier was issued
              identificationType:
                type: string
                description: Type of identification information used to identify the company in a country or internationally
              validFor:
                type: object
                description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                properties:
                  startDateTime: {}
                  endDateTime: {}
              attachment:
                type: object
                description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself
                anyOf:
                - $ref: '#/$defs/Attachment'
                - $ref: '#/$defs/AttachmentRef'
          description: List of official identifiers given to the organization, for example company number in the registry of companies
        isLegalEntity:
          type: boolean
          description: If value is true, the organization is a legal entity known by a national referential.
        externalReference:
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
          description: List of identifiers of the Party in an external system, for example when party information is imported from a commerce system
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
                description: Type of the contact medium to qualify it like pro email / personal email. This is not used to define the contact medium used.
              validFor:
                type: object
                description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                properties:
                  startDateTime: {}
                  endDateTime: {}
          description: List of means for contacting the party, e.g. mobile phone, email address
        legalRepresentative:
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
            description: ApplicationOwnerRelatedIndividual represents an Individual that has a role within the ApplicationOwner, in the Open Gateway context. Typically an employee of the company.
            properties:
              familyName:
                type: string
                description: Contains the non-chosen or inherited name. Also known as last name in the Western context
              givenName:
                type: string
                description: First name of the individual
              contactMedium:
                type: array
                items:
                  allOf:
                  - $ref: '#/$defs/Extensible'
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
                      $ref: '#/$defs/TimePeriod'
                description: List of means for contacting the party, e.g. mobile phone, email address
        localRepresentative:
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
            - countryCode:
                allOf:
                - $ref: '#/$defs/Extensible'
                - type: object
                  description: The corresponding identification of the resource in different standard, regulatory definitions. The standard specification identifier (e.g., ISO 3166-1 Alpha-2) and the corresponding value (e.g., BE) relevant to a particular resource.
                  properties:
                    value:
                      type: string
                      description: The value of the resource in the ISO 3166-1 Alpha 2 standard
                      pattern: '[A-Z]{2}'
                      examples:
                      - GB
              representative:
                allOf:
                - $ref: '#/$defs/Extensible'
                - type: object
                  description: ApplicationOwnerRelatedIndividual represents an Individual that has a role within the ApplicationOwner, in the Open Gateway context. Typically an employee of the company.
                  properties:
                    familyName:
                      type: string
                      description: Contains the non-chosen or inherited name. Also known as last name in the Western context
                    givenName:
                      type: string
                      description: First name of the individual
                    contactMedium:
                      type: array
                      items: {}
                      description: List of means for contacting the party, e.g. mobile phone, email address
          description: Represents a Party representing the Organization within a geographic localization.
        dataProtectionOfficer:
          type: object
          description: Schema that permits to identify an Individual or an Organisation in the Open Gateway context.
          anyOf:
          - allOf:
            - $ref: '#/$defs/Extensible'
            - familyName:
                type: string
                description: Contains the non-chosen or inherited name. Also known as last name in the Western context
              givenName:
                type: string
                description: First name of the individual
              contactMedium:
                type: array
                items:
                  $ref: '#/$defs/ContactMedium'
                description: List of means for contacting the party, e.g. mobile phone, email address
          - allOf:
            - $ref: '#/$defs/Extensible'
            - name:
                type: string
                description: Organization name (department name for example)
              contactMedium:
                type: array
                items:
                  $ref: '#/$defs/ContactMedium'
                description: List of means for contacting the party, e.g. mobile phone, email address
              organizationType:
                $ref: '#/$defs/DpvOrganizationType'
        privacyManager:
          type: object
          description: Schema that permits to identify an Individual or an Organisation in the Open Gateway context.
          anyOf:
          - allOf:
            - $ref: '#/$defs/Extensible'
            - familyName:
                type: string
                description: Contains the non-chosen or inherited name. Also known as last name in the Western context
              givenName:
                type: string
                description: First name of the individual
              contactMedium:
                type: array
                items:
                  $ref: '#/$defs/ContactMedium'
                description: List of means for contacting the party, e.g. mobile phone, email address
          - allOf:
            - $ref: '#/$defs/Extensible'
            - name:
                type: string
                description: Organization name (department name for example)
              contactMedium:
                type: array
                items:
                  $ref: '#/$defs/ContactMedium'
                description: List of means for contacting the party, e.g. mobile phone, email address
              organizationType:
                $ref: '#/$defs/DpvOrganizationType'
        registeredGeographicAddress:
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
            description: 'Structured textual way of describing how to find a Property in an urban area (country properties are often defined differently). Note : Address corresponds to SID UrbanPropertyAddress'
            properties:
              streetNr:
                type: string
                description: Number identifying a specific property on a public street.
              streetName:
                type: string
                description: Name of the street
              locality:
                type: string
                description: An area of defined or undefined boundaries within a local authority or other legislatively defined area, usually rural or semi rural in nature, or a suburb, a bounded locality within a city, town or shire principally of urban character
              city:
                type: string
                description: City that the address is in
              stateOrProvince:
                type: string
                description: the State or Province that the address is in
              countryCode:
                allOf:
                - $ref: '#/$defs/Extensible'
                - type: object
                  description: The corresponding identification of the resource in different standard, regulatory definitions. The standard specification identifier (e.g., ISO 3166-1 Alpha-2) and the corresponding value (e.g., BE) relevant to a particular resource.
                  properties:
                    value:
                      type: string
                      description: The value of the resource in the ISO 3166-1 Alpha 2 standard
                      pattern: '[A-Z]{2}'
                      examples:
                      - GB
              postcode:
                type: string
                description: descriptor for a postal delivery area, used to speed and simplify the delivery of mail (also know as zipcode)
              geographicSubAddress:
                allOf:
                - $ref: '#/$defs/Extensible'
                - type: object
                  description: Representation of a GeographicSubAddress. It is used for addressing within a property in an urban area (country properties are often defined differently). It may refer to a building, a building cluster, or a floor of a multistory building.
                  properties:
                    buildingName:
                      type: string
                      description: allows for buildings that have well-known names
                    levelNumber:
                      type: string
                      description: used where a level type may be repeated e.g. BASEMENT 1, BASEMENT 2
                    levelType:
                      type: string
                      description: describes level types within a building
                    privateStreetName:
                      type: string
                      description: private streets internal to a property (e.g. a university) may have internal names that are not recorded by the land title office.
                    privateStreetNumber:
                      type: string
                      description: private streets numbers internal to a private street
        taxNumber:
          type: string
          description: Tax number of the Organization in the country
        privacyPolicyURL:
          type: string
          description: Url to privacy policy.
      description: Application Organization represents a group of people identified by shared interests or purpose. Examples include business, department and enterprise. Because of the complex nature of many businesses, both organizations and organization units are represented by the same data. It's a specialization of Party in the Open Gateway context.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/engagedParty
    channelPartner:
      type: string
      format: uri
      description: Party role reference. A party role represents the part played by a party in a given context. In TMF this is a PartyRoleRef object; here the NGSI-LD id of the referenced PartyRole entity (urn:ngsi-ld:PartyRole:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/channelPartner
    approvalStatus:
      enum:
      - pendingApproval
      - approved
      - rejected
      type: string
      description: Valid values for an ApprovalStatus in the context of an approval process.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/approvalStatus
    approvalStatusReason:
      type: string
      description: The reason why the approval status changed.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/approvalStatusReason
    status:
      enum:
      - active
      - inactive
      type: string
      description: Used to track the lifecycle status of the ApplicationOwner in Channel Partner IT. So this attribute is allowed to be contributed by the Channel Partner and patchable.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/status
    statusReason:
      type: string
      description: A string providing an explanation on the value of the Status lifecycle. For instance if the Status is Rejected, statusReason will provide the reason for rejection.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/statusReason
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/validFor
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
    creationDate:
      type: string
      format: date-time
      description: Date and time when the ApplicationOwner was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApplicationOwner/properties/creationDate
  type: object
  description: Application Owner represents the role played by the organization that owns an Application that can consume API products. It's a specialization of a PartyRole in the Open Gateway context. (TM Forum TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1, OpenAPI component ApplicationOwner; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ApplicationOwner/schema.json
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

#### ApplicationOwner NGSI-v2 key-values Example

Here is an example of a ApplicationOwner in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ApplicationOwner:e05b75dc-f843-40d9-8d16-112275a28385",
  "type": "ApplicationOwner",
  "tmfType": "ApplicationOwner",
  "tmfId": "e05b75dc-f843-40d9-8d16-112275a28385",
  "name": "Funtastic Games application owner role",
  "creationDate": "2024-12-01T13:00:00.00Z",
  "description": "Application owner role in the Open Gateway context",
  "engagedParty": {
    "@type": "ApplicationOwnerOrganization",
    "name": "Funtastic Games SA",
    "tradingName": "Funtastic Games",
    "isLegalEntity": true,
    "organizationType": "dpv:ForProfitOrganisation",
    "privacyPolicyURL": "https://www.funtasticgames.com/privacy",
    "taxNumber": "00.623.904/0001-73",
    "organizationIdentification": [
      {
        "@type": "OrganizationIdentification",
        "identificationType": "CNPJ",
        "identificationId": "EXAMPLE-0001",
        "issuingAuthority": "Receita Federal"
      }
    ],
    "externalReference": [
      {
        "@type": "ExternalIdentifier",
        "id": "funtastic_games_asp",
        "externalIdentifierType": "ApplicationOwnerOrganization",
        "owner": "ChannelPartner"
      }
    ],
    "registeredGeographicAddress": {
      "@type": "LightGeographicAddress",
      "streetNr": "1",
      "streetName": "Example Street",
      "locality": "Exampletown",
      "city": "Exampletown",
      "stateOrProvince": "Sao Paulo",
      "countryCode": {
        "@type": "ISO31661Alpha2StandardIdentifier",
        "value": "BR"
      },
      "postcode": "00000",
      "geographicSubAddress": {
        "@type": "LightGeographicSubAddress",
        "buildingName": "Fogo",
        "levelNumber": "Planta 4"
      }
    },
    "contactMedium": [
      {
        "@type": "EmailContactMedium",
        "@baseType": "ContactMedium",
        "id": "1",
        "preferred": true,
        "emailAddress": "contact@example.com"
      }
    ],
    "legalRepresentative": {
      "@type": "ApplicationOwnerRelatedIndividual",
      "familyName": "Doe",
      "givenName": "Jane",
      "contactMedium": [
        {
          "@type": "EmailContactMedium",
          "@baseType": "ContactMedium",
          "id": "1",
          "preferred": true,
          "emailAddress": "contact@example.com"
        }
      ]
    },
    "dataProtectionOfficer": {
      "@type": "ApplicationOwnerRelatedOrganization",
      "name": "DPO Office",
      "organizationType": "dpv:OrganisationalUnit",
      "contactMedium": [
        {
          "@type": "EmailContactMedium",
          "@baseType": "ContactMedium",
          "id": "1",
          "preferred": true,
          "emailAddress": "contact@example.com"
        }
      ]
    },
    "privacyManager": {
      "@type": "ApplicationOwnerRelatedOrganization",
      "name": "Privacy Office",
      "organizationType": "dpv:OrganisationalUnit",
      "contactMedium": [
        {
          "@type": "EmailContactMedium",
          "@baseType": "ContactMedium",
          "id": "1",
          "preferred": true,
          "emailAddress": "contact@example.com"
        }
      ]
    },
    "localRepresentative": [
      {
        "@type": "ApplicationOwnerRelatedLocalRepresentative",
        "countryCode": {
          "@type": "ISO31661Alpha2StandardIdentifier",
          "value": "EU"
        },
        "representative": {
          "@type": "ApplicationOwnerRelatedIndividual",
          "familyName": "Doe",
          "givenName": "Jane",
          "contactMedium": [
            {
              "@type": "EmailContactMedium",
              "@baseType": "ContactMedium",
              "@schemaLocation": "https://mycsp.com/tmf-api/schema/Common/EmailContactMedium.schema.json",
              "id": "jgarcia",
              "preferred": true,
              "emailAddress": "contact@example.com"
            }
          ]
        }
      }
    ]
  },
  "status": "active",
  "approvalStatus": "pendingApproval",
  "channelPartner": "urn:ngsi-ld:PartyRole:15",
  "source": "Adapted from the example payload 'Retrieve_an_ApplicationOwner_from_its_identifier_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ApplicationOwner NGSI-v2 normalized Example

Here is an example of a ApplicationOwner in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ApplicationOwner:e05b75dc-f843-40d9-8d16-112275a28385",
  "type": "ApplicationOwner",
  "tmfType": {
    "type": "Text",
    "value": "ApplicationOwner"
  },
  "tmfId": {
    "type": "Text",
    "value": "e05b75dc-f843-40d9-8d16-112275a28385"
  },
  "name": {
    "type": "Text",
    "value": "Funtastic Games application owner role"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2024-12-01T13:00:00.00Z"
  },
  "description": {
    "type": "Text",
    "value": "Application owner role in the Open Gateway context"
  },
  "engagedParty": {
    "type": "StructuredValue",
    "value": {
      "@type": "ApplicationOwnerOrganization",
      "name": "Funtastic Games SA",
      "tradingName": "Funtastic Games",
      "isLegalEntity": true,
      "organizationType": "dpv:ForProfitOrganisation",
      "privacyPolicyURL": "https://www.funtasticgames.com/privacy",
      "taxNumber": "00.623.904/0001-73",
      "organizationIdentification": [
        {
          "@type": "OrganizationIdentification",
          "identificationType": "CNPJ",
          "identificationId": "EXAMPLE-0001",
          "issuingAuthority": "Receita Federal"
        }
      ],
      "externalReference": [
        {
          "@type": "ExternalIdentifier",
          "id": "funtastic_games_asp",
          "externalIdentifierType": "ApplicationOwnerOrganization",
          "owner": "ChannelPartner"
        }
      ],
      "registeredGeographicAddress": {
        "@type": "LightGeographicAddress",
        "streetNr": "1",
        "streetName": "Example Street",
        "locality": "Exampletown",
        "city": "Exampletown",
        "stateOrProvince": "Sao Paulo",
        "countryCode": {
          "@type": "ISO31661Alpha2StandardIdentifier",
          "value": "BR"
        },
        "postcode": "00000",
        "geographicSubAddress": {
          "@type": "LightGeographicSubAddress",
          "buildingName": "Fogo",
          "levelNumber": "Planta 4"
        }
      },
      "contactMedium": [
        {
          "@type": "EmailContactMedium",
          "@baseType": "ContactMedium",
          "id": "1",
          "preferred": true,
          "emailAddress": "contact@example.com"
        }
      ],
      "legalRepresentative": {
        "@type": "ApplicationOwnerRelatedIndividual",
        "familyName": "Doe",
        "givenName": "Jane",
        "contactMedium": [
          {
            "@type": "EmailContactMedium",
            "@baseType": "ContactMedium",
            "id": "1",
            "preferred": true,
            "emailAddress": "contact@example.com"
          }
        ]
      },
      "dataProtectionOfficer": {
        "@type": "ApplicationOwnerRelatedOrganization",
        "name": "DPO Office",
        "organizationType": "dpv:OrganisationalUnit",
        "contactMedium": [
          {
            "@type": "EmailContactMedium",
            "@baseType": "ContactMedium",
            "id": "1",
            "preferred": true,
            "emailAddress": "contact@example.com"
          }
        ]
      },
      "privacyManager": {
        "@type": "ApplicationOwnerRelatedOrganization",
        "name": "Privacy Office",
        "organizationType": "dpv:OrganisationalUnit",
        "contactMedium": [
          {
            "@type": "EmailContactMedium",
            "@baseType": "ContactMedium",
            "id": "1",
            "preferred": true,
            "emailAddress": "contact@example.com"
          }
        ]
      },
      "localRepresentative": [
        {
          "@type": "ApplicationOwnerRelatedLocalRepresentative",
          "countryCode": {
            "@type": "ISO31661Alpha2StandardIdentifier",
            "value": "EU"
          },
          "representative": {
            "@type": "ApplicationOwnerRelatedIndividual",
            "familyName": "Doe",
            "givenName": "Jane",
            "contactMedium": [
              {
                "@type": "EmailContactMedium",
                "@baseType": "ContactMedium",
                "@schemaLocation": "https://mycsp.com/tmf-api/schema/Common/EmailContactMedium.schema.json",
                "id": "jgarcia",
                "preferred": true,
                "emailAddress": "contact@example.com"
              }
            ]
          }
        }
      ]
    }
  },
  "status": {
    "type": "Text",
    "value": "active"
  },
  "approvalStatus": {
    "type": "Text",
    "value": "pendingApproval"
  },
  "channelPartner": {
    "type": "URL",
    "value": "urn:ngsi-ld:PartyRole:15"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Retrieve_an_ApplicationOwner_from_its_identifier_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ApplicationOwner NGSI-LD key-values Example

Here is an example of a ApplicationOwner in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ApplicationOwner:e05b75dc-f843-40d9-8d16-112275a28385",
  "type": "ApplicationOwner",
  "tmfType": "ApplicationOwner",
  "tmfId": "e05b75dc-f843-40d9-8d16-112275a28385",
  "name": "Funtastic Games application owner role",
  "creationDate": "2024-12-01T13:00:00.00Z",
  "description": "Application owner role in the Open Gateway context",
  "engagedParty": {
    "@type": "ApplicationOwnerOrganization",
    "name": "Funtastic Games SA",
    "tradingName": "Funtastic Games",
    "isLegalEntity": true,
    "organizationType": "dpv:ForProfitOrganisation",
    "privacyPolicyURL": "https://www.funtasticgames.com/privacy",
    "taxNumber": "00.623.904/0001-73",
    "organizationIdentification": [
      {
        "@type": "OrganizationIdentification",
        "identificationType": "CNPJ",
        "identificationId": "EXAMPLE-0001",
        "issuingAuthority": "Receita Federal"
      }
    ],
    "externalReference": [
      {
        "@type": "ExternalIdentifier",
        "id": "funtastic_games_asp",
        "externalIdentifierType": "ApplicationOwnerOrganization",
        "owner": "ChannelPartner"
      }
    ],
    "registeredGeographicAddress": {
      "@type": "LightGeographicAddress",
      "streetNr": "1",
      "streetName": "Example Street",
      "locality": "Exampletown",
      "city": "Exampletown",
      "stateOrProvince": "Sao Paulo",
      "countryCode": {
        "@type": "ISO31661Alpha2StandardIdentifier",
        "value": "BR"
      },
      "postcode": "00000",
      "geographicSubAddress": {
        "@type": "LightGeographicSubAddress",
        "buildingName": "Fogo",
        "levelNumber": "Planta 4"
      }
    },
    "contactMedium": [
      {
        "@type": "EmailContactMedium",
        "@baseType": "ContactMedium",
        "id": "1",
        "preferred": true,
        "emailAddress": "contact@example.com"
      }
    ],
    "legalRepresentative": {
      "@type": "ApplicationOwnerRelatedIndividual",
      "familyName": "Doe",
      "givenName": "Jane",
      "contactMedium": [
        {
          "@type": "EmailContactMedium",
          "@baseType": "ContactMedium",
          "id": "1",
          "preferred": true,
          "emailAddress": "contact@example.com"
        }
      ]
    },
    "dataProtectionOfficer": {
      "@type": "ApplicationOwnerRelatedOrganization",
      "name": "DPO Office",
      "organizationType": "dpv:OrganisationalUnit",
      "contactMedium": [
        {
          "@type": "EmailContactMedium",
          "@baseType": "ContactMedium",
          "id": "1",
          "preferred": true,
          "emailAddress": "contact@example.com"
        }
      ]
    },
    "privacyManager": {
      "@type": "ApplicationOwnerRelatedOrganization",
      "name": "Privacy Office",
      "organizationType": "dpv:OrganisationalUnit",
      "contactMedium": [
        {
          "@type": "EmailContactMedium",
          "@baseType": "ContactMedium",
          "id": "1",
          "preferred": true,
          "emailAddress": "contact@example.com"
        }
      ]
    },
    "localRepresentative": [
      {
        "@type": "ApplicationOwnerRelatedLocalRepresentative",
        "countryCode": {
          "@type": "ISO31661Alpha2StandardIdentifier",
          "value": "EU"
        },
        "representative": {
          "@type": "ApplicationOwnerRelatedIndividual",
          "familyName": "Doe",
          "givenName": "Jane",
          "contactMedium": [
            {
              "@type": "EmailContactMedium",
              "@baseType": "ContactMedium",
              "@schemaLocation": "https://mycsp.com/tmf-api/schema/Common/EmailContactMedium.schema.json",
              "id": "jgarcia",
              "preferred": true,
              "emailAddress": "contact@example.com"
            }
          ]
        }
      }
    ]
  },
  "status": "active",
  "approvalStatus": "pendingApproval",
  "channelPartner": "urn:ngsi-ld:PartyRole:15",
  "source": "Adapted from the example payload 'Retrieve_an_ApplicationOwner_from_its_identifier_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ApplicationOwner/context.jsonld"
  ]
}
```

</details>

#### ApplicationOwner NGSI-LD normalized Example

Here is an example of a ApplicationOwner in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ApplicationOwner:e05b75dc-f843-40d9-8d16-112275a28385",
  "type": "ApplicationOwner",
  "tmfType": {
    "type": "Property",
    "value": "ApplicationOwner"
  },
  "tmfId": {
    "type": "Property",
    "value": "e05b75dc-f843-40d9-8d16-112275a28385"
  },
  "name": {
    "type": "Property",
    "value": "Funtastic Games application owner role"
  },
  "creationDate": {
    "type": "Property",
    "value": "2024-12-01T13:00:00.00Z"
  },
  "description": {
    "type": "Property",
    "value": "Application owner role in the Open Gateway context"
  },
  "engagedParty": {
    "type": "Property",
    "value": {
      "@type": "ApplicationOwnerOrganization",
      "name": "Funtastic Games SA",
      "tradingName": "Funtastic Games",
      "isLegalEntity": true,
      "organizationType": "dpv:ForProfitOrganisation",
      "privacyPolicyURL": "https://www.funtasticgames.com/privacy",
      "taxNumber": "00.623.904/0001-73",
      "organizationIdentification": [
        {
          "@type": "OrganizationIdentification",
          "identificationType": "CNPJ",
          "identificationId": "EXAMPLE-0001",
          "issuingAuthority": "Receita Federal"
        }
      ],
      "externalReference": [
        {
          "@type": "ExternalIdentifier",
          "id": "funtastic_games_asp",
          "externalIdentifierType": "ApplicationOwnerOrganization",
          "owner": "ChannelPartner"
        }
      ],
      "registeredGeographicAddress": {
        "@type": "LightGeographicAddress",
        "streetNr": "1",
        "streetName": "Example Street",
        "locality": "Exampletown",
        "city": "Exampletown",
        "stateOrProvince": "Sao Paulo",
        "countryCode": {
          "@type": "ISO31661Alpha2StandardIdentifier",
          "value": "BR"
        },
        "postcode": "00000",
        "geographicSubAddress": {
          "@type": "LightGeographicSubAddress",
          "buildingName": "Fogo",
          "levelNumber": "Planta 4"
        }
      },
      "contactMedium": [
        {
          "@type": "EmailContactMedium",
          "@baseType": "ContactMedium",
          "id": "1",
          "preferred": true,
          "emailAddress": "contact@example.com"
        }
      ],
      "legalRepresentative": {
        "@type": "ApplicationOwnerRelatedIndividual",
        "familyName": "Doe",
        "givenName": "Jane",
        "contactMedium": [
          {
            "@type": "EmailContactMedium",
            "@baseType": "ContactMedium",
            "id": "1",
            "preferred": true,
            "emailAddress": "contact@example.com"
          }
        ]
      },
      "dataProtectionOfficer": {
        "@type": "ApplicationOwnerRelatedOrganization",
        "name": "DPO Office",
        "organizationType": "dpv:OrganisationalUnit",
        "contactMedium": [
          {
            "@type": "EmailContactMedium",
            "@baseType": "ContactMedium",
            "id": "1",
            "preferred": true,
            "emailAddress": "contact@example.com"
          }
        ]
      },
      "privacyManager": {
        "@type": "ApplicationOwnerRelatedOrganization",
        "name": "Privacy Office",
        "organizationType": "dpv:OrganisationalUnit",
        "contactMedium": [
          {
            "@type": "EmailContactMedium",
            "@baseType": "ContactMedium",
            "id": "1",
            "preferred": true,
            "emailAddress": "contact@example.com"
          }
        ]
      },
      "localRepresentative": [
        {
          "@type": "ApplicationOwnerRelatedLocalRepresentative",
          "countryCode": {
            "@type": "ISO31661Alpha2StandardIdentifier",
            "value": "EU"
          },
          "representative": {
            "@type": "ApplicationOwnerRelatedIndividual",
            "familyName": "Doe",
            "givenName": "Jane",
            "contactMedium": [
              {
                "@type": "EmailContactMedium",
                "@baseType": "ContactMedium",
                "@schemaLocation": "https://mycsp.com/tmf-api/schema/Common/EmailContactMedium.schema.json",
                "id": "jgarcia",
                "preferred": true,
                "emailAddress": "contact@example.com"
              }
            ]
          }
        }
      ]
    }
  },
  "status": {
    "type": "Property",
    "value": "active"
  },
  "approvalStatus": {
    "type": "Property",
    "value": "pendingApproval"
  },
  "channelPartner": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PartyRole:15"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Retrieve_an_ApplicationOwner_from_its_identifier_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ApplicationOwner/context.jsonld"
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

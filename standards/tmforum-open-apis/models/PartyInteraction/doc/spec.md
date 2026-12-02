<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PartyInteraction
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **PartyInteraction (TM Forum TMF683 Party Interaction 5.0.0, OpenAPI component PartyInteraction; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PartyInteraction:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PartyInteraction'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PartyInteraction' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyInteraction:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `relatedChannel[array]`: Where the interaction took place (e.g. web, mobile app, store, kiosk, etc.). Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/relatedChannel](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/relatedChannel)
- `direction[string]`: Specifies who started the interaction. It might be the party or the enterprise exposing this API. Possible values are “inbound” and “outbound”. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/direction](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/direction)
- `reason[string]`: Reason why the interaction happened. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/reason](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/reason)
- `interactionDate[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/interactionDate](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/interactionDate)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `description[string]`: Description of the interaction. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/description](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/description)
- `status[string]`: Status of the interaction (opened, inProgress, completed). Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/status](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/status)
- `statusChangeDate[date-time]`: Last time the status changed. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/statusChangeDate](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/statusChangeDate)
- `creationDate[date-time]`: Date when the interaction was created in the system. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/creationDate](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/creationDate)
- `lastUpdate[date-time]`: Date when the interaction last updated in the system. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/lastUpdate](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/lastUpdate)
- `relatedParty[array]`: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/relatedParty](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/relatedParty)
- `attachment[array]`: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/attachment](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/attachment)
- `note[array]`: Extra information about a given entity. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/note](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/note)
- `interactionItem[array]`: . Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/interactionItem.](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/interactionItem.)
- `interactionRelationship[array]`: . Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/interactionRelationship.](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/interactionRelationship.)
- `externalIdentifier[array]`: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list. Model: [https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/externalIdentifier](https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/externalIdentifier)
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
PartyInteraction:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PartyInteraction:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PartyInteraction
      description: NGSI-LD Entity type. It must be equal to 'PartyInteraction'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PartyInteraction'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyInteraction:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    relatedChannel:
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
      description: Where the interaction took place (e.g. web, mobile app, store, kiosk, etc.)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/relatedChannel
    direction:
      type: string
      description: Specifies who started the interaction. It might be the party or the enterprise exposing this API. Possible values are “inbound” and “outbound”
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/direction
    reason:
      type: string
      description: Reason why the interaction happened
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/reason
    interactionDate:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/interactionDate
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
    description:
      type: string
      description: Description of the interaction
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/description
    status:
      type: string
      description: Status of the interaction (opened, inProgress, completed)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/status
    statusChangeDate:
      type: string
      format: date-time
      description: Last time the status changed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/statusChangeDate
    creationDate:
      type: string
      format: date-time
      description: Date when the interaction was created in the system
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/creationDate
    lastUpdate:
      type: string
      format: date-time
      description: Date when the interaction last updated in the system
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/lastUpdate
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
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/relatedParty
    attachment:
      type: array
      items:
        type: object
        description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself
        anyOf:
        - allOf:
          - type: object
            description: Base entity schema for use in TMForum Open-APIs
            x-ngsi:
              type: Property
            allOf:
            - $ref: '#/$defs/Extensible'
            - $ref: '#/$defs/Addressable'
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
              type: object
              description: An amount in a given unit
              properties:
                amount: {}
                units: {}
            validFor:
              type: object
              description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
              properties:
                startDateTime: {}
                endDateTime: {}
            attachmentType:
              type: string
              description: a business characterization of the purpose of the attachment, for example logo, instructionManual, contractCopy
            mimeType:
              type: string
              description: a technical characterization of the attachment content format using IETF Mime Types
        - allOf:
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
          - description:
              type: string
              description: A narrative text describing the content of the attachment
            url:
              description: Link to the attachment media/content
              type: string
      description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/attachment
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
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/note
    interactionItem:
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
            description: Unique identifier of the interaction item
          itemDate:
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
          reason:
            type: string
            description: Reason why this item is referred
          resolution:
            type: string
            description: Resolution of the interaction item
          creationDate:
            type: string
            format: date-time
            description: Date when the interaction item was created in the system
          lastUpdate:
            type: string
            format: date-time
            description: Date when the interaction item was last updateed in the system
          item:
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
              description: A reference to an entity, where the type of the entity is not known in advance. A related entity defines a entity described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the Entity and not the RelatedEntityRefOrValue class itself
              properties:
                role:
                  type: string
                entity:
                  type: object
                  description: ''
                  anyOf:
                  - $ref: '#/$defs/Entity'
                  - $ref: '#/$defs/EntityRef'
          relatedChannel:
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
                  - {}
            description: 'Where the interaction item took place (e.g.: web, mobile app, store, kiosk, etc.)'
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
                  - {}
                  - {}
          attachment:
            type: array
            items:
              type: object
              description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself
              anyOf:
              - allOf:
                - {}
                - {}
              - allOf:
                - {}
                - {}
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
          interactionItemRelationship:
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
                  description: Unique identifier of the referenced to interaction item (must be in the same PartyInteraction
                relationshipType:
                  type: string
                  description: Type of the interaction item relationship
          interactionItemType:
            type: string
            description: Classification and sub-classification. E.g. Case (type) (subtype/s) Ticket, Incident
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/interactionItem.
    interactionRelationship:
      type: array
      items:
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
        - id:
            type: string
            description: Id of the related party interaction
          relationshipType:
            type: string
            description: Relationship type such as parent, handover, etc...
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/interactionRelationship.
    externalIdentifier:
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
      description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF683_PartyInteraction/blob/v5.0.0/TMF683-Party_Interaction-v5.0.0.oas.yaml#/components/schemas/PartyInteraction/properties/externalIdentifier
  type: object
  description: PartyInteraction (TM Forum TMF683 Party Interaction 5.0.0, OpenAPI component PartyInteraction; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyInteraction/schema.json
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

#### PartyInteraction NGSI-v2 key-values Example

Here is an example of a PartyInteraction in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyInteraction:123",
  "type": "PartyInteraction",
  "tmfId": "123",
  "tmfType": "PartyInteraction",
  "interactionDate": {
    "startDateTime": "2020-10-02T11:36:18.758Z",
    "endDateTime": "2020-10-02T11:53:21.789Z"
  },
  "description": "Visit to store",
  "reason": "The user wanted to buy TV and internet plan",
  "status": "ongoing",
  "statusChangeDate": "2020-10-02T11:53:21.789Z",
  "direction": "inbounds",
  "creationDate": "2020-10-02T11:37:08.013Z",
  "relatedParty": [
    {
      "role": "user",
      "@type": "RelatedPartyOrPartyRole",
      "partyOrPartyRole": {
        "id": "999",
        "href": "https://host:port/partyManagement/v5/individual/999",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    },
    {
      "role": "agent",
      "@type": "RelatedPartyOrPartyRole",
      "partyOrPartyRole": {
        "id": "888",
        "href": "https://host:port/partyManagement/v5/individual/888",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "interactionItem": [
    {
      "id": "5678",
      "reason": "The user signed up to new TV bundle and paid the decoder",
      "@type": "InteractionItem",
      "itemDate": {
        "endDateTime": "2020-10-02T11:56:01.895Z",
        "startDateTime": "2020-10-02T11:50:01.895Z"
      },
      "resolution": "Product order is created",
      "creationDate": "2020-10-02T11:50:01.895Z",
      "lastUpdateDate": "2020-11-02T11:37:08.013Z",
      "item": {
        "role": "interaction",
        "@type": "RelatedEntityRefOrValue",
        "entity": {
          "id": "30001",
          "href": "https://host:port/productOrderingManagement/5/productOrder/30001",
          "name": "Product Order illustration sample by reference",
          "@referredType": "ProductOrder",
          "@type": "EntityRef"
        }
      }
    },
    {
      "id": "1212",
      "reason": "The user is purchasing unlimited internet plan",
      "@type": "InteractionItem",
      "itemDate": {
        "endDateTime": "2020-10-02T11:59:01.895Z",
        "startDateTime": "2020-10-02T11:50:01.895Z"
      },
      "resolution": "Product order is created",
      "creationDate": "2020-10-02T11:50:01.895Z",
      "item": {
        "role": "interaction",
        "@type": "RelatedEntityRefOrValue",
        "entity": {
          "id": "88",
          "href": "https://host:port/productOrderingManagement/v5/productOrder/88",
          "@type": "ProductOrder",
          "productOrderItem": [
            {
              "id": "13219",
              "action": "add",
              "productOffering": {
                "id": "2445",
                "name": "Unlimited Internet Plus",
                "@type": "ProductOfferingRef",
                "@referredType": "ProductOrder"
              }
            }
          ]
        }
      }
    },
    {
      "id": "9999",
      "reason": "The user paid the decoder in the store with credit card",
      "@type": "InteractionItem",
      "itemDate": {
        "endDateTime": "2020-10-02T11:56:01.895Z",
        "startDateTime": "2020-10-02T11:50:01.895Z"
      },
      "resolution": "TODO",
      "creationDate": "2020-10-02T11:50:01.895Z",
      "item": {
        "role": "interaction",
        "@type": "RelatedEntityRefOrValue",
        "entity": {
          "id": "666",
          "href": "https://host:port/paymentManagement/5/payment/666",
          "name": "TV bundle plus decoder payment",
          "@type": "EntityRef",
          "@referredType": "Payment"
        }
      }
    }
  ],
  "relatedChannel": [
    {
      "role": "interaction creation",
      "@type": "RelatedChannel",
      "channel": {
        "id": "555",
        "name": "Madrid Gran Store",
        "@type": "ChannelRef"
      }
    }
  ],
  "attachment": [
    {
      "id": "111222444",
      "href": "https://host:port/partyInteraction/5/partyInteraction/123/attachment/111222444",
      "name": "Some cool attachment",
      "@type": "AttachmentRef",
      "description": "blahblahblah",
      "attachmentType": "receipt",
      "mimeType": "application/pdf",
      "size": {
        "amount": 321321,
        "units": "KB"
      },
      "URL": "https://whereverthpdfis.com"
    }
  ],
  "note": [
    {
      "id": "121",
      "text": "loren ipsum ...",
      "author": "customer care agent",
      "date": "2020-10-02T11:36:18.758Z",
      "@type": "Note"
    }
  ],
  "interactionRelationship": [
    {
      "id": "1034",
      "href": "https://host:port/partyInteraction/v5/partyInteraction/1034",
      "@type": "InteractionRelationship",
      "relationshipType": "parentInteraction"
    }
  ],
  "source": "Adapted from the example payload 'PartyInteraction_retrieve_example_response' of the TMF683 Party Interaction 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### PartyInteraction NGSI-v2 normalized Example

Here is an example of a PartyInteraction in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyInteraction:123",
  "type": "PartyInteraction",
  "tmfId": {
    "type": "Text",
    "value": "123"
  },
  "tmfType": {
    "type": "Text",
    "value": "PartyInteraction"
  },
  "interactionDate": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2020-10-02T11:36:18.758Z",
      "endDateTime": "2020-10-02T11:53:21.789Z"
    }
  },
  "description": {
    "type": "Text",
    "value": "Visit to store"
  },
  "reason": {
    "type": "Text",
    "value": "The user wanted to buy TV and internet plan"
  },
  "status": {
    "type": "Text",
    "value": "ongoing"
  },
  "statusChangeDate": {
    "type": "DateTime",
    "value": "2020-10-02T11:53:21.789Z"
  },
  "direction": {
    "type": "Text",
    "value": "inbounds"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2020-10-02T11:37:08.013Z"
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "user",
        "@type": "RelatedPartyOrPartyRole",
        "partyOrPartyRole": {
          "id": "999",
          "href": "https://host:port/partyManagement/v5/individual/999",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      },
      {
        "role": "agent",
        "@type": "RelatedPartyOrPartyRole",
        "partyOrPartyRole": {
          "id": "888",
          "href": "https://host:port/partyManagement/v5/individual/888",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "interactionItem": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "5678",
        "reason": "The user signed up to new TV bundle and paid the decoder",
        "@type": "InteractionItem",
        "itemDate": {
          "endDateTime": "2020-10-02T11:56:01.895Z",
          "startDateTime": "2020-10-02T11:50:01.895Z"
        },
        "resolution": "Product order is created",
        "creationDate": "2020-10-02T11:50:01.895Z",
        "lastUpdateDate": "2020-11-02T11:37:08.013Z",
        "item": {
          "role": "interaction",
          "@type": "RelatedEntityRefOrValue",
          "entity": {
            "id": "30001",
            "href": "https://host:port/productOrderingManagement/5/productOrder/30001",
            "name": "Product Order illustration sample by reference",
            "@referredType": "ProductOrder",
            "@type": "EntityRef"
          }
        }
      },
      {
        "id": "1212",
        "reason": "The user is purchasing unlimited internet plan",
        "@type": "InteractionItem",
        "itemDate": {
          "endDateTime": "2020-10-02T11:59:01.895Z",
          "startDateTime": "2020-10-02T11:50:01.895Z"
        },
        "resolution": "Product order is created",
        "creationDate": "2020-10-02T11:50:01.895Z",
        "item": {
          "role": "interaction",
          "@type": "RelatedEntityRefOrValue",
          "entity": {
            "id": "88",
            "href": "https://host:port/productOrderingManagement/v5/productOrder/88",
            "@type": "ProductOrder",
            "productOrderItem": [
              {
                "id": "13219",
                "action": "add",
                "productOffering": {
                  "id": "2445",
                  "name": "Unlimited Internet Plus",
                  "@type": "ProductOfferingRef",
                  "@referredType": "ProductOrder"
                }
              }
            ]
          }
        }
      },
      {
        "id": "9999",
        "reason": "The user paid the decoder in the store with credit card",
        "@type": "InteractionItem",
        "itemDate": {
          "endDateTime": "2020-10-02T11:56:01.895Z",
          "startDateTime": "2020-10-02T11:50:01.895Z"
        },
        "resolution": "TODO",
        "creationDate": "2020-10-02T11:50:01.895Z",
        "item": {
          "role": "interaction",
          "@type": "RelatedEntityRefOrValue",
          "entity": {
            "id": "666",
            "href": "https://host:port/paymentManagement/5/payment/666",
            "name": "TV bundle plus decoder payment",
            "@type": "EntityRef",
            "@referredType": "Payment"
          }
        }
      }
    ]
  },
  "relatedChannel": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "interaction creation",
        "@type": "RelatedChannel",
        "channel": {
          "id": "555",
          "name": "Madrid Gran Store",
          "@type": "ChannelRef"
        }
      }
    ]
  },
  "attachment": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "111222444",
        "href": "https://host:port/partyInteraction/5/partyInteraction/123/attachment/111222444",
        "name": "Some cool attachment",
        "@type": "AttachmentRef",
        "description": "blahblahblah",
        "attachmentType": "receipt",
        "mimeType": "application/pdf",
        "size": {
          "amount": 321321,
          "units": "KB"
        },
        "URL": "https://whereverthpdfis.com"
      }
    ]
  },
  "note": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "121",
        "text": "loren ipsum ...",
        "author": "customer care agent",
        "date": "2020-10-02T11:36:18.758Z",
        "@type": "Note"
      }
    ]
  },
  "interactionRelationship": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1034",
        "href": "https://host:port/partyInteraction/v5/partyInteraction/1034",
        "@type": "InteractionRelationship",
        "relationshipType": "parentInteraction"
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'PartyInteraction_retrieve_example_response' of the TMF683 Party Interaction 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### PartyInteraction NGSI-LD key-values Example

Here is an example of a PartyInteraction in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyInteraction:123",
  "type": "PartyInteraction",
  "tmfId": "123",
  "tmfType": "PartyInteraction",
  "interactionDate": {
    "startDateTime": "2020-10-02T11:36:18.758Z",
    "endDateTime": "2020-10-02T11:53:21.789Z"
  },
  "description": "Visit to store",
  "reason": "The user wanted to buy TV and internet plan",
  "status": "ongoing",
  "statusChangeDate": "2020-10-02T11:53:21.789Z",
  "direction": "inbounds",
  "creationDate": "2020-10-02T11:37:08.013Z",
  "relatedParty": [
    {
      "role": "user",
      "@type": "RelatedPartyOrPartyRole",
      "partyOrPartyRole": {
        "id": "999",
        "href": "https://host:port/partyManagement/v5/individual/999",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    },
    {
      "role": "agent",
      "@type": "RelatedPartyOrPartyRole",
      "partyOrPartyRole": {
        "id": "888",
        "href": "https://host:port/partyManagement/v5/individual/888",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "interactionItem": [
    {
      "id": "5678",
      "reason": "The user signed up to new TV bundle and paid the decoder",
      "@type": "InteractionItem",
      "itemDate": {
        "endDateTime": "2020-10-02T11:56:01.895Z",
        "startDateTime": "2020-10-02T11:50:01.895Z"
      },
      "resolution": "Product order is created",
      "creationDate": "2020-10-02T11:50:01.895Z",
      "lastUpdateDate": "2020-11-02T11:37:08.013Z",
      "item": {
        "role": "interaction",
        "@type": "RelatedEntityRefOrValue",
        "entity": {
          "id": "30001",
          "href": "https://host:port/productOrderingManagement/5/productOrder/30001",
          "name": "Product Order illustration sample by reference",
          "@referredType": "ProductOrder",
          "@type": "EntityRef"
        }
      }
    },
    {
      "id": "1212",
      "reason": "The user is purchasing unlimited internet plan",
      "@type": "InteractionItem",
      "itemDate": {
        "endDateTime": "2020-10-02T11:59:01.895Z",
        "startDateTime": "2020-10-02T11:50:01.895Z"
      },
      "resolution": "Product order is created",
      "creationDate": "2020-10-02T11:50:01.895Z",
      "item": {
        "role": "interaction",
        "@type": "RelatedEntityRefOrValue",
        "entity": {
          "id": "88",
          "href": "https://host:port/productOrderingManagement/v5/productOrder/88",
          "@type": "ProductOrder",
          "productOrderItem": [
            {
              "id": "13219",
              "action": "add",
              "productOffering": {
                "id": "2445",
                "name": "Unlimited Internet Plus",
                "@type": "ProductOfferingRef",
                "@referredType": "ProductOrder"
              }
            }
          ]
        }
      }
    },
    {
      "id": "9999",
      "reason": "The user paid the decoder in the store with credit card",
      "@type": "InteractionItem",
      "itemDate": {
        "endDateTime": "2020-10-02T11:56:01.895Z",
        "startDateTime": "2020-10-02T11:50:01.895Z"
      },
      "resolution": "TODO",
      "creationDate": "2020-10-02T11:50:01.895Z",
      "item": {
        "role": "interaction",
        "@type": "RelatedEntityRefOrValue",
        "entity": {
          "id": "666",
          "href": "https://host:port/paymentManagement/5/payment/666",
          "name": "TV bundle plus decoder payment",
          "@type": "EntityRef",
          "@referredType": "Payment"
        }
      }
    }
  ],
  "relatedChannel": [
    {
      "role": "interaction creation",
      "@type": "RelatedChannel",
      "channel": {
        "id": "555",
        "name": "Madrid Gran Store",
        "@type": "ChannelRef"
      }
    }
  ],
  "attachment": [
    {
      "id": "111222444",
      "href": "https://host:port/partyInteraction/5/partyInteraction/123/attachment/111222444",
      "name": "Some cool attachment",
      "@type": "AttachmentRef",
      "description": "blahblahblah",
      "attachmentType": "receipt",
      "mimeType": "application/pdf",
      "size": {
        "amount": 321321,
        "units": "KB"
      },
      "URL": "https://whereverthpdfis.com"
    }
  ],
  "note": [
    {
      "id": "121",
      "text": "loren ipsum ...",
      "author": "customer care agent",
      "date": "2020-10-02T11:36:18.758Z",
      "@type": "Note"
    }
  ],
  "interactionRelationship": [
    {
      "id": "1034",
      "href": "https://host:port/partyInteraction/v5/partyInteraction/1034",
      "@type": "InteractionRelationship",
      "relationshipType": "parentInteraction"
    }
  ],
  "source": "Adapted from the example payload 'PartyInteraction_retrieve_example_response' of the TMF683 Party Interaction 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyInteraction/context.jsonld"
  ]
}
```

</details>

#### PartyInteraction NGSI-LD normalized Example

Here is an example of a PartyInteraction in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyInteraction:123",
  "type": "PartyInteraction",
  "tmfId": {
    "type": "Property",
    "value": "123"
  },
  "tmfType": {
    "type": "Property",
    "value": "PartyInteraction"
  },
  "interactionDate": {
    "type": "Property",
    "value": {
      "startDateTime": "2020-10-02T11:36:18.758Z",
      "endDateTime": "2020-10-02T11:53:21.789Z"
    }
  },
  "description": {
    "type": "Property",
    "value": "Visit to store"
  },
  "reason": {
    "type": "Property",
    "value": "The user wanted to buy TV and internet plan"
  },
  "status": {
    "type": "Property",
    "value": "ongoing"
  },
  "statusChangeDate": {
    "type": "Property",
    "value": "2020-10-02T11:53:21.789Z"
  },
  "direction": {
    "type": "Property",
    "value": "inbounds"
  },
  "creationDate": {
    "type": "Property",
    "value": "2020-10-02T11:37:08.013Z"
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "user",
        "@type": "RelatedPartyOrPartyRole",
        "partyOrPartyRole": {
          "id": "999",
          "href": "https://host:port/partyManagement/v5/individual/999",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      },
      {
        "role": "agent",
        "@type": "RelatedPartyOrPartyRole",
        "partyOrPartyRole": {
          "id": "888",
          "href": "https://host:port/partyManagement/v5/individual/888",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "interactionItem": {
    "type": "Property",
    "value": [
      {
        "id": "5678",
        "reason": "The user signed up to new TV bundle and paid the decoder",
        "@type": "InteractionItem",
        "itemDate": {
          "endDateTime": "2020-10-02T11:56:01.895Z",
          "startDateTime": "2020-10-02T11:50:01.895Z"
        },
        "resolution": "Product order is created",
        "creationDate": "2020-10-02T11:50:01.895Z",
        "lastUpdateDate": "2020-11-02T11:37:08.013Z",
        "item": {
          "role": "interaction",
          "@type": "RelatedEntityRefOrValue",
          "entity": {
            "id": "30001",
            "href": "https://host:port/productOrderingManagement/5/productOrder/30001",
            "name": "Product Order illustration sample by reference",
            "@referredType": "ProductOrder",
            "@type": "EntityRef"
          }
        }
      },
      {
        "id": "1212",
        "reason": "The user is purchasing unlimited internet plan",
        "@type": "InteractionItem",
        "itemDate": {
          "endDateTime": "2020-10-02T11:59:01.895Z",
          "startDateTime": "2020-10-02T11:50:01.895Z"
        },
        "resolution": "Product order is created",
        "creationDate": "2020-10-02T11:50:01.895Z",
        "item": {
          "role": "interaction",
          "@type": "RelatedEntityRefOrValue",
          "entity": {
            "id": "88",
            "href": "https://host:port/productOrderingManagement/v5/productOrder/88",
            "@type": "ProductOrder",
            "productOrderItem": [
              {
                "id": "13219",
                "action": "add",
                "productOffering": {
                  "id": "2445",
                  "name": "Unlimited Internet Plus",
                  "@type": "ProductOfferingRef",
                  "@referredType": "ProductOrder"
                }
              }
            ]
          }
        }
      },
      {
        "id": "9999",
        "reason": "The user paid the decoder in the store with credit card",
        "@type": "InteractionItem",
        "itemDate": {
          "endDateTime": "2020-10-02T11:56:01.895Z",
          "startDateTime": "2020-10-02T11:50:01.895Z"
        },
        "resolution": "TODO",
        "creationDate": "2020-10-02T11:50:01.895Z",
        "item": {
          "role": "interaction",
          "@type": "RelatedEntityRefOrValue",
          "entity": {
            "id": "666",
            "href": "https://host:port/paymentManagement/5/payment/666",
            "name": "TV bundle plus decoder payment",
            "@type": "EntityRef",
            "@referredType": "Payment"
          }
        }
      }
    ]
  },
  "relatedChannel": {
    "type": "Property",
    "value": [
      {
        "role": "interaction creation",
        "@type": "RelatedChannel",
        "channel": {
          "id": "555",
          "name": "Madrid Gran Store",
          "@type": "ChannelRef"
        }
      }
    ]
  },
  "attachment": {
    "type": "Property",
    "value": [
      {
        "id": "111222444",
        "href": "https://host:port/partyInteraction/5/partyInteraction/123/attachment/111222444",
        "name": "Some cool attachment",
        "@type": "AttachmentRef",
        "description": "blahblahblah",
        "attachmentType": "receipt",
        "mimeType": "application/pdf",
        "size": {
          "amount": 321321,
          "units": "KB"
        },
        "URL": "https://whereverthpdfis.com"
      }
    ]
  },
  "note": {
    "type": "Property",
    "value": [
      {
        "id": "121",
        "text": "loren ipsum ...",
        "author": "customer care agent",
        "date": "2020-10-02T11:36:18.758Z",
        "@type": "Note"
      }
    ]
  },
  "interactionRelationship": {
    "type": "Property",
    "value": [
      {
        "id": "1034",
        "href": "https://host:port/partyInteraction/v5/partyInteraction/1034",
        "@type": "InteractionRelationship",
        "relationshipType": "parentInteraction"
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'PartyInteraction_retrieve_example_response' of the TMF683 Party Interaction 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyInteraction/context.jsonld"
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

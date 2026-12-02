<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PartyPrivacyAgreement
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A specific type of agreement that formalizes the privacy profiles requested for a party (TM Forum TMF644 Privacy 5.0.0, OpenAPI component PartyPrivacyAgreement; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PartyPrivacyAgreement:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PartyPrivacyAgreement'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PartyPrivacyAgreement' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyPrivacyAgreement:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: A human-readable name for the agreement. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/name](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/name)
- `agreementType[string]`: The type of the agreement. For example commercial. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementType](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementType)
- `agreementItem[array]`: A part of the agreement expressed in terms of a product offering and possibly including specific terms and conditions. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementItem](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementItem)
- `relatedParty[array]`: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/relatedParty](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/relatedParty)
- `engagedParty[array]`: . Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/engagedParty.](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/engagedParty.)
- `agreementPeriod[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementPeriod](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementPeriod)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `completionDate[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/completionDate](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/completionDate)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `description[string]`: Narrative that explains the agreement and details about the it , such as why the agreement is taking place. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/description](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/description)
- `relatedDocument[array]`: Documents related to the agreement, suc as signed off contract. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/relatedDocument](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/relatedDocument)
- `initialDate[date-time]`: Date at which the agreement was initialized. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/initialDate](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/initialDate)
- `statementOfIntent[string]`: An overview and goals of the Agreement. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/statementOfIntent](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/statementOfIntent)
- `status[string]`: The current status of the agreement. Typical values are: in process, approved and rejected. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/status](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/status)
- `version[string]`: A string identifying the version of the agreement. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/version](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/version)
- `agreementSpecification[uri]`: Agreement specification reference. An AgreementSpecification represents a template of an agreement that can be used when establishing partnerships. In TMF this is a AgreementSpecificationRef object; here the NGSI-LD id of the referenced AgreementSpecification entity (urn:ngsi-ld:AgreementSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementSpecification](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementSpecification)
- `agreementAuthorization[array]`: A business participant that is responsible for approving the agreement. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementAuthorization](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementAuthorization)
- `characteristic[array]`: Describes a given characteristic of an object or entity through a name/value pair. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/characteristic](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/characteristic)
- `agreementRelationship[array]`: A uni-directionmal relationship from this agreement to another agreement. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementRelationship](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementRelationship)
- `partyPrivacyProfile[array]`: The privacy profiles that are the subject of the agreement. In TMF this is an array of PartyPrivacyProfileRef objects; here the NGSI-LD ids of the referenced PartyPrivacyProfile entities (urn:ngsi-ld:PartyPrivacyProfile:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyAgreement/properties/partyPrivacyProfile](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyAgreement/properties/partyPrivacyProfile)
- `partyPrivacyProfileCharacteristic[array]`: A list of (typically) high criticality characteristics whose chosen privacy rules are included in the agreement. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyAgreement/properties/partyPrivacyProfileCharacteristic](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyAgreement/properties/partyPrivacyProfileCharacteristic)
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
PartyPrivacyAgreement:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PartyPrivacyAgreement:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PartyPrivacyAgreement
      description: NGSI-LD Entity type. It must be equal to 'PartyPrivacyAgreement'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PartyPrivacyAgreement'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyPrivacyAgreement:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      description: A human-readable name for the agreement
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/name
    agreementType:
      type: string
      description: The type of the agreement. For example commercial
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementType
    agreementItem:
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
            description: Identifier of the Agreement item (generally it is a sequence number 01, 02, 03, ...)
          termOrCondition:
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
              - description:
                  type: string
                  description: Text that explains the term or condition of the agreement.
                id:
                  type: string
                  description: Unique number assigned for reference.
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties: {}
      description: A part of the agreement expressed in terms of a product offering and possibly including specific terms and conditions.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementItem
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
      description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/relatedParty
    engagedParty:
      type: array
      items:
        type: object
        description: ''
        anyOf:
        - type: object
          description: A Party reference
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
          - partyId:
              type: string
              description: The identifier of the engaged party that is linked to the PartyRole object.
            partyName:
              type: string
              description: The name of the engaged party that is linked to the PartyRole object.
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/engagedParty.
    agreementPeriod:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementPeriod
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
    completionDate:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/completionDate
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
      description: Narrative that explains the agreement and details about the it , such as why the agreement is taking place.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/description
    relatedDocument:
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
          document:
            type: object
            description: ''
            anyOf:
            - allOf:
              - $ref: '#/$defs/Entity'
              - attachment:
                  type: array
                  items: {}
                category:
                  type: array
                  items: {}
                characteristic:
                  type: array
                  items: {}
                creationDate:
                  type: string
                  format: date-time
                  description: The date and time the document was created. A date and time formatted in compliance with the ISO8601 standard must be used.
                description:
                  type: string
                  description: free-text description of the document
                documentRelationship:
                  type: array
                  items: {}
                documentSpecification:
                  $ref: '#/$defs/DocumentSpecification'
                lastUpdate:
                  type: string
                  format: date-time
                  description: The date and time the document was last modified. A date and time formatted in compliance with the ISO8601 standard must be used.
                lifecycleState:
                  type: string
                  description: The life cycle state of the document.
                relatedEntity:
                  $ref: '#/$defs/RelatedEntity'
                relatedParty:
                  type: array
                  items: {}
                documentType:
                  type: string
                  description: Name of the document type
                version:
                  type: string
                  description: A particular form or variety of an artefact that is different from others or from the original. The form represents differences in properties that characterize an artefact, that are not enough to warrant creating a new artefact
                name:
                  type: string
                  description: A string used to give a name to the document
            - type: object
              allOf:
              - $ref: '#/$defs/EntityRef'
      description: Documents related to the agreement, suc as signed off contract
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/relatedDocument
    initialDate:
      type: string
      format: date-time
      description: Date at which the agreement was initialized
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/initialDate
    statementOfIntent:
      type: string
      description: An overview and goals of the Agreement
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/statementOfIntent
    status:
      type: string
      description: 'The current status of the agreement. Typical values are: in process, approved and rejected'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/status
    version:
      type: string
      description: A string identifying the version of the agreement
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/version
    agreementSpecification:
      type: string
      format: uri
      description: Agreement specification reference. An AgreementSpecification represents a template of an agreement that can be used when establishing partnerships. In TMF this is a AgreementSpecificationRef object; here the NGSI-LD id of the referenced AgreementSpecification entity (urn:ngsi-ld:AgreementSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementSpecification
    agreementAuthorization:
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
        - date:
            type: string
            format: date-time
            description: The date associated with the authorization state.
          signatureRepresentation:
            type: string
            description: Indication that represents whether the signature is a physical paper signature or a digital signature.
          state:
            type: string
            description: Current status of the authorization, for example in process, approved, rejected.
      description: A business participant that is responsible for approving the agreement.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementAuthorization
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
      description: Describes a given characteristic of an object or entity through a name/value pair.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/characteristic
    agreementRelationship:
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
            description: Unique identifier of the related agreement
          name:
            type: string
            description: Name of the agreement
          relationshipType:
            type: string
            description: Type of relationship such as containment, substitution, dependency, exclusivity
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
      description: A uni-directionmal relationship from this agreement to another agreement
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Agreement/properties/agreementRelationship
    partyPrivacyProfile:
      type: array
      items:
        type: string
        format: uri
      description: The privacy profiles that are the subject of the agreement. In TMF this is an array of PartyPrivacyProfileRef objects; here the NGSI-LD ids of the referenced PartyPrivacyProfile entities (urn:ngsi-ld:PartyPrivacyProfile:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyAgreement/properties/partyPrivacyProfile
    partyPrivacyProfileCharacteristic:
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
        - characterisitc:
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
              description: 'Describes a given characteristic of an object or entity through a name/value pair. The value is given by the sub-class named in @type (discriminator in the TMF specification): StringCharacteristic, StringArrayCharacteristic, ObjectCharacteristic, ObjectArrayCharacteristic, NumberCharacteristic, NumberArrayCharacteristic, MapAnyCharacteristicValue, IntegerCharacteristic, IntegerArrayCharacteristic, FloatCharacteristic; see $defs.'
              properties:
                id:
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
                    - {}
                    - {}
            type: object
          relatedParty:
            type: array
            description: A list of parties to which the allowed use of the characteristic applies.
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
          privacyUsagePurpose:
            type: string
            description: Defines the purpose authorized or refused for the characteristic (e.g. ADMIN, INFORMATION, MARKETING, RESEARCH, etc.
      description: A list of (typically) high criticality characteristics whose chosen privacy rules are included in the agreement
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyAgreement/properties/partyPrivacyProfileCharacteristic
  type: object
  description: A specific type of agreement that formalizes the privacy profiles requested for a party (TM Forum TMF644 Privacy 5.0.0, OpenAPI component PartyPrivacyAgreement; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyPrivacyAgreement/schema.json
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

#### PartyPrivacyAgreement NGSI-v2 key-values Example

Here is an example of a PartyPrivacyAgreement in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyPrivacyAgreement:6810",
  "type": "PartyPrivacyAgreement",
  "tmfId": "6810",
  "tmfType": "PartyPrivacyAgreement",
  "agreementType": "commercial",
  "description": "This agreements is between the individual user annd the service provider ...",
  "relatedDocument": [
    {
      "@type": "RelatedDocumentRefOrValue",
      "role": "string",
      "document": {
        "@type": "DocumentRef",
        "@referredType": "Document",
        "href": "http://serverlocation:port/document/v5/document/1999",
        "id": "1999",
        "name": "Agreeemnt document"
      }
    }
  ],
  "initialDate": "2019-08-06T09:56:38.679Z",
  "name": "Customer mass market privacy agreement",
  "statementOfIntent": "Agreement on customer mass market privacy profile",
  "status": "initialized",
  "version": "1",
  "agreementItem": [
    {
      "id": "6810_988",
      "@type": "ProductAgreementItem",
      "productOffering": [
        {
          "id": "9559",
          "href": "https://host:port/productCatalog/v5/productOffering/bundledProductOffering/7120",
          "name": "Magic Offer",
          "@type": "ProductOfferingRef"
        }
      ],
      "termOrCondition": [
        {
          "id": "8905",
          "description": "This agreement term or condition",
          "validFor": {
            "endDateTime": "2019-09-06T09:56:38.679Z",
            "startDateTime": "2020-09-06T09:56:38.679Z"
          },
          "@type": "AgreementTermOrCondition"
        }
      ]
    }
  ],
  "agreementPeriod": {
    "endDateTime": "2020-09-06T09:56:38.679Z",
    "startDateTime": "2019-09-06T09:56:38.679Z"
  },
  "agreementSpecification": "urn:ngsi-ld:AgreementSpecification:8139",
  "agreementRelationship": [
    {
      "@type": "AgreementRelationship",
      "id": "987654",
      "href": "http://serverlocation:port/privacyManagement/v5/partyPrivacyAgreement/987654",
      "name": "General Privacy Agreement",
      "relationshipType": "addendum "
    }
  ],
  "relatedParty": [
    {
      "role": "customer agent",
      "@type": "PartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "5467",
        "href": "http://serverlocation:port/partyManagement/v5/individual/5467",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "engagedParty": [
    {
      "id": "5467",
      "href": "http://serverLocation:port/partyManagement/v5/individual/5467",
      "@type": "PartyRef",
      "@referredType": "Individual"
    }
  ],
  "partyPrivacyProfile": [
    "urn:ngsi-ld:PartyPrivacyProfile:103"
  ],
  "partyPrivacyProfileCharacteristic": [
    {
      "@type": "partyPrivacyProfileCharacteristic",
      "characterisitc": {
        "id": "43",
        "name": "emailAddress",
        "valueType": "string",
        "value": "Yes",
        "@type": "StringCharacteristic"
      },
      "privacyUsagePurpose": "INFORMATION",
      "relatedParty": [
        {
          "role": "Vendor",
          "@type": "PartyRefOrPartyRoleRef",
          "partyOrPartyRole": {
            "id": "8632",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/8632",
            "@type": "PartyRef",
            "@referredType": "Individual"
          }
        }
      ]
    }
  ],
  "source": "Adapted from the example payload 'PartyPrivacyAgreement_retrieve_example_response' of the TMF644 Privacy 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### PartyPrivacyAgreement NGSI-v2 normalized Example

Here is an example of a PartyPrivacyAgreement in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyPrivacyAgreement:6810",
  "type": "PartyPrivacyAgreement",
  "tmfId": {
    "type": "Text",
    "value": "6810"
  },
  "tmfType": {
    "type": "Text",
    "value": "PartyPrivacyAgreement"
  },
  "agreementType": {
    "type": "Text",
    "value": "commercial"
  },
  "description": {
    "type": "Text",
    "value": "This agreements is between the individual user annd the service provider ..."
  },
  "relatedDocument": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "RelatedDocumentRefOrValue",
        "role": "string",
        "document": {
          "@type": "DocumentRef",
          "@referredType": "Document",
          "href": "http://serverlocation:port/document/v5/document/1999",
          "id": "1999",
          "name": "Agreeemnt document"
        }
      }
    ]
  },
  "initialDate": {
    "type": "DateTime",
    "value": "2019-08-06T09:56:38.679Z"
  },
  "name": {
    "type": "Text",
    "value": "Customer mass market privacy agreement"
  },
  "statementOfIntent": {
    "type": "Text",
    "value": "Agreement on customer mass market privacy profile"
  },
  "status": {
    "type": "Text",
    "value": "initialized"
  },
  "version": {
    "type": "Text",
    "value": "1"
  },
  "agreementItem": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "6810_988",
        "@type": "ProductAgreementItem",
        "productOffering": [
          {
            "id": "9559",
            "href": "https://host:port/productCatalog/v5/productOffering/bundledProductOffering/7120",
            "name": "Magic Offer",
            "@type": "ProductOfferingRef"
          }
        ],
        "termOrCondition": [
          {
            "id": "8905",
            "description": "This agreement term or condition",
            "validFor": {
              "endDateTime": "2019-09-06T09:56:38.679Z",
              "startDateTime": "2020-09-06T09:56:38.679Z"
            },
            "@type": "AgreementTermOrCondition"
          }
        ]
      }
    ]
  },
  "agreementPeriod": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "2020-09-06T09:56:38.679Z",
      "startDateTime": "2019-09-06T09:56:38.679Z"
    }
  },
  "agreementSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:AgreementSpecification:8139"
  },
  "agreementRelationship": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "AgreementRelationship",
        "id": "987654",
        "href": "http://serverlocation:port/privacyManagement/v5/partyPrivacyAgreement/987654",
        "name": "General Privacy Agreement",
        "relationshipType": "addendum "
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "customer agent",
        "@type": "PartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "5467",
          "href": "http://serverlocation:port/partyManagement/v5/individual/5467",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "engagedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "5467",
        "href": "http://serverLocation:port/partyManagement/v5/individual/5467",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    ]
  },
  "partyPrivacyProfile": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PartyPrivacyProfile:103"
    ]
  },
  "partyPrivacyProfileCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "partyPrivacyProfileCharacteristic",
        "characterisitc": {
          "id": "43",
          "name": "emailAddress",
          "valueType": "string",
          "value": "Yes",
          "@type": "StringCharacteristic"
        },
        "privacyUsagePurpose": "INFORMATION",
        "relatedParty": [
          {
            "role": "Vendor",
            "@type": "PartyRefOrPartyRoleRef",
            "partyOrPartyRole": {
              "id": "8632",
              "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/8632",
              "@type": "PartyRef",
              "@referredType": "Individual"
            }
          }
        ]
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'PartyPrivacyAgreement_retrieve_example_response' of the TMF644 Privacy 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### PartyPrivacyAgreement NGSI-LD key-values Example

Here is an example of a PartyPrivacyAgreement in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyPrivacyAgreement:6810",
  "type": "PartyPrivacyAgreement",
  "tmfId": "6810",
  "tmfType": "PartyPrivacyAgreement",
  "agreementType": "commercial",
  "description": "This agreements is between the individual user annd the service provider ...",
  "relatedDocument": [
    {
      "@type": "RelatedDocumentRefOrValue",
      "role": "string",
      "document": {
        "@type": "DocumentRef",
        "@referredType": "Document",
        "href": "http://serverlocation:port/document/v5/document/1999",
        "id": "1999",
        "name": "Agreeemnt document"
      }
    }
  ],
  "initialDate": "2019-08-06T09:56:38.679Z",
  "name": "Customer mass market privacy agreement",
  "statementOfIntent": "Agreement on customer mass market privacy profile",
  "status": "initialized",
  "version": "1",
  "agreementItem": [
    {
      "id": "6810_988",
      "@type": "ProductAgreementItem",
      "productOffering": [
        {
          "id": "9559",
          "href": "https://host:port/productCatalog/v5/productOffering/bundledProductOffering/7120",
          "name": "Magic Offer",
          "@type": "ProductOfferingRef"
        }
      ],
      "termOrCondition": [
        {
          "id": "8905",
          "description": "This agreement term or condition",
          "validFor": {
            "endDateTime": "2019-09-06T09:56:38.679Z",
            "startDateTime": "2020-09-06T09:56:38.679Z"
          },
          "@type": "AgreementTermOrCondition"
        }
      ]
    }
  ],
  "agreementPeriod": {
    "endDateTime": "2020-09-06T09:56:38.679Z",
    "startDateTime": "2019-09-06T09:56:38.679Z"
  },
  "agreementSpecification": "urn:ngsi-ld:AgreementSpecification:8139",
  "agreementRelationship": [
    {
      "@type": "AgreementRelationship",
      "id": "987654",
      "href": "http://serverlocation:port/privacyManagement/v5/partyPrivacyAgreement/987654",
      "name": "General Privacy Agreement",
      "relationshipType": "addendum "
    }
  ],
  "relatedParty": [
    {
      "role": "customer agent",
      "@type": "PartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "5467",
        "href": "http://serverlocation:port/partyManagement/v5/individual/5467",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "engagedParty": [
    {
      "id": "5467",
      "href": "http://serverLocation:port/partyManagement/v5/individual/5467",
      "@type": "PartyRef",
      "@referredType": "Individual"
    }
  ],
  "partyPrivacyProfile": [
    "urn:ngsi-ld:PartyPrivacyProfile:103"
  ],
  "partyPrivacyProfileCharacteristic": [
    {
      "@type": "partyPrivacyProfileCharacteristic",
      "characterisitc": {
        "id": "43",
        "name": "emailAddress",
        "valueType": "string",
        "value": "Yes",
        "@type": "StringCharacteristic"
      },
      "privacyUsagePurpose": "INFORMATION",
      "relatedParty": [
        {
          "role": "Vendor",
          "@type": "PartyRefOrPartyRoleRef",
          "partyOrPartyRole": {
            "id": "8632",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/8632",
            "@type": "PartyRef",
            "@referredType": "Individual"
          }
        }
      ]
    }
  ],
  "source": "Adapted from the example payload 'PartyPrivacyAgreement_retrieve_example_response' of the TMF644 Privacy 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyPrivacyAgreement/context.jsonld"
  ]
}
```

</details>

#### PartyPrivacyAgreement NGSI-LD normalized Example

Here is an example of a PartyPrivacyAgreement in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyPrivacyAgreement:6810",
  "type": "PartyPrivacyAgreement",
  "tmfId": {
    "type": "Property",
    "value": "6810"
  },
  "tmfType": {
    "type": "Property",
    "value": "PartyPrivacyAgreement"
  },
  "agreementType": {
    "type": "Property",
    "value": "commercial"
  },
  "description": {
    "type": "Property",
    "value": "This agreements is between the individual user annd the service provider ..."
  },
  "relatedDocument": {
    "type": "Property",
    "value": [
      {
        "@type": "RelatedDocumentRefOrValue",
        "role": "string",
        "document": {
          "@type": "DocumentRef",
          "@referredType": "Document",
          "href": "http://serverlocation:port/document/v5/document/1999",
          "id": "1999",
          "name": "Agreeemnt document"
        }
      }
    ]
  },
  "initialDate": {
    "type": "Property",
    "value": "2019-08-06T09:56:38.679Z"
  },
  "name": {
    "type": "Property",
    "value": "Customer mass market privacy agreement"
  },
  "statementOfIntent": {
    "type": "Property",
    "value": "Agreement on customer mass market privacy profile"
  },
  "status": {
    "type": "Property",
    "value": "initialized"
  },
  "version": {
    "type": "Property",
    "value": "1"
  },
  "agreementItem": {
    "type": "Property",
    "value": [
      {
        "id": "6810_988",
        "@type": "ProductAgreementItem",
        "productOffering": [
          {
            "id": "9559",
            "href": "https://host:port/productCatalog/v5/productOffering/bundledProductOffering/7120",
            "name": "Magic Offer",
            "@type": "ProductOfferingRef"
          }
        ],
        "termOrCondition": [
          {
            "id": "8905",
            "description": "This agreement term or condition",
            "validFor": {
              "endDateTime": "2019-09-06T09:56:38.679Z",
              "startDateTime": "2020-09-06T09:56:38.679Z"
            },
            "@type": "AgreementTermOrCondition"
          }
        ]
      }
    ]
  },
  "agreementPeriod": {
    "type": "Property",
    "value": {
      "endDateTime": "2020-09-06T09:56:38.679Z",
      "startDateTime": "2019-09-06T09:56:38.679Z"
    }
  },
  "agreementSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:AgreementSpecification:8139"
  },
  "agreementRelationship": {
    "type": "Property",
    "value": [
      {
        "@type": "AgreementRelationship",
        "id": "987654",
        "href": "http://serverlocation:port/privacyManagement/v5/partyPrivacyAgreement/987654",
        "name": "General Privacy Agreement",
        "relationshipType": "addendum "
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "customer agent",
        "@type": "PartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "5467",
          "href": "http://serverlocation:port/partyManagement/v5/individual/5467",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "engagedParty": {
    "type": "Property",
    "value": [
      {
        "id": "5467",
        "href": "http://serverLocation:port/partyManagement/v5/individual/5467",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    ]
  },
  "partyPrivacyProfile": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PartyPrivacyProfile:103"
    ]
  },
  "partyPrivacyProfileCharacteristic": {
    "type": "Property",
    "value": [
      {
        "@type": "partyPrivacyProfileCharacteristic",
        "characterisitc": {
          "id": "43",
          "name": "emailAddress",
          "valueType": "string",
          "value": "Yes",
          "@type": "StringCharacteristic"
        },
        "privacyUsagePurpose": "INFORMATION",
        "relatedParty": [
          {
            "role": "Vendor",
            "@type": "PartyRefOrPartyRoleRef",
            "partyOrPartyRole": {
              "id": "8632",
              "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/8632",
              "@type": "PartyRef",
              "@referredType": "Individual"
            }
          }
        ]
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'PartyPrivacyAgreement_retrieve_example_response' of the TMF644 Privacy 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyPrivacyAgreement/context.jsonld"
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

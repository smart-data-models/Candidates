<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PartyPrivacyProfileSpecification
========================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Party Privacy Profile Specification serves as a template for creating Privacy Profiles. The specification defines characteristics for the profile. For example there might be a profile specification for residential customers, and a different specification for partners. (TM Forum TMF644 Privacy 5.0.0, OpenAPI component PartyPrivacyProfileSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PartyPrivacyProfileSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PartyPrivacyProfileSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PartyPrivacyProfileSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyPrivacyProfileSpecification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Description of the specification. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/description](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/description)
- `applicableRole[array]`: A list of roles to which this specification can apply. For example: Shop Agent, Call Center Agent. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/applicableRole](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/applicableRole)
- `lastUpdate[date-time]`: Date and time when the specification was last updated. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/lastUpdate](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/lastUpdate)
- `lifecycleStatus[string]`: Lifecycle status of the specification (for example: In Design, Active, Rejected, Retired). Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/lifecycleStatus)
- `name[string]`: Name of the specification. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/name](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/name)
- `productOffering[array]`: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information. In TMF this is an array of ProductOfferingRef objects; here the NGSI-LD ids of the referenced ProductOffering entities (urn:ngsi-ld:ProductOffering:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/productOffering](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/productOffering)
- `relatedParty[array]`: List of parties or party roles involved in the definition or management of the specification. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/relatedParty](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/relatedParty)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/validFor](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `version[string]`: The version of the specification, in case it is desired to maintain multiple versions of profile specifications. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/version](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/version)
- `specCharacteristic[array]`: List of characteristics of the specification, whose values would typically be supplied when the profile is instantiated. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/specCharacteristic](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/specCharacteristic)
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
PartyPrivacyProfileSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PartyPrivacyProfileSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PartyPrivacyProfileSpecification
      description: NGSI-LD Entity type. It must be equal to 'PartyPrivacyProfileSpecification'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PartyPrivacyProfileSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyPrivacyProfileSpecification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: Description of the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/description
    applicableRole:
      type: array
      items:
        allOf:
        - type: object
          description: Party role specification reference. A party role specification gives additional details on the part played by a party in a given context.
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
        - agreementSpecification:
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
                - {}
                - {}
                - {}
              - description:
                  type: string
                  description: A narrative that explains in detail what the agreement specification is about.
                name:
                  type: string
                  description: Name of the agreement specification
      description: 'A list of roles to which this specification can apply. For example: Shop Agent, Call Center Agent.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/applicableRole
    lastUpdate:
      type: string
      format: date-time
      description: Date and time when the specification was last updated
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: 'Lifecycle status of the specification (for example: In Design, Active, Rejected, Retired)'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/lifecycleStatus
    name:
      type: string
      description: Name of the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/name
    productOffering:
      type: array
      items:
        type: string
        format: uri
      description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information. In TMF this is an array of ProductOfferingRef objects; here the NGSI-LD ids of the referenced ProductOffering entities (urn:ngsi-ld:ProductOffering:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/productOffering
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
      description: List of parties or party roles involved in the definition or management of the specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/relatedParty
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/validFor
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
    version:
      type: string
      description: The version of the specification, in case it is desired to maintain multiple versions of profile specifications
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/version
    specCharacteristic:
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
          - id:
              type: string
              description: Unique ID for the characteristic
            name:
              type: string
              description: A word, term, or phrase by which this characteristic specification is known and distinguished from other characteristic specifications.
            valueType:
              type: string
              description: A kind of value that the characteristic can take on, such as numeric, text and so forth
            description:
              type: string
              description: A narrative that explains the CharacteristicSpecification.
            configurable:
              type: boolean
              description: If true, the Boolean indicates that the target Characteristic is configurable
            validFor:
              type: object
              description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
              properties:
                startDateTime: {}
                endDateTime: {}
            minCardinality:
              type: integer
              description: The minimum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where zero is the value for the minCardinality.
            maxCardinality:
              type: integer
              description: The maximum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where five is the value for the maxCardinality.
            isUnique:
              type: boolean
              description: Specifies if the value of this characteristic is unique across all entities instantiated from the specification that uses this characteristc. For example, consider a ProductSpecification for a set-top box, with a CharacteristicSpecification cardID. Each set-top box must have a different value for cardID, so this isUnique attribute would be set to true for the characteristic.
            regex:
              type: string
              description: A rule or principle represented in regular expression used to derive the value of a characteristic value.
            extensible:
              type: boolean
              description: An indicator that specifies that the values for the characteristic can be extended by adding new values when instantiating a characteristic for a resource.
            '@valueSchemaLocation':
              type: string
              description: This (optional) field provides a link to the schema describing the value type.
            charSpecRelationship:
              type: array
              items:
                allOf:
                - {}
                - {}
              description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Specification Characteristics.
            characteristicValueSpecification:
              type: array
              items:
                allOf:
                - {}
                - {}
              description: A CharacteristicValueSpecification object is used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a CharacteristicSpecification object. The values of the attributes in the CharacteristicValueSpecification object describe the values of the attributes that a corresponding Characteristic object can take on.
        - name:
            type: string
            description: Name of the characteristic
          description:
            type: string
            description: Description of the characteristic
          criticalityLevel:
            type: string
            description: Level of criticality for this characteristic of personal identifiable information (e.g. in terms of the damage if this item was breached), such as low, medium, high.
          privacyUsagePurpose:
            type: string
            description: Defines the purpose authorized or refused for the characteristic (e.g. ADMIN, INFORMATION, MARKETING, RESEARCH).
          privacyType:
            type: string
            description: Type of privacy (e.g. Internal Purpose, External Purpose, Internal Retention, External Retention)
          allowedRole:
            type: array
            description: A list of roles in the organization who are allowed access to this characteristic
            items:
              type: object
              description: Party role specification reference. A party role specification gives additional details on the part played by a party in a given context.
              allOf:
              - allOf:
                - {}
                - {}
                - {}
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
      description: List of characteristics of the specification, whose values would typically be supplied when the profile is instantiated
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfileSpecification/properties/specCharacteristic
  type: object
  description: Party Privacy Profile Specification serves as a template for creating Privacy Profiles. The specification defines characteristics for the profile. For example there might be a profile specification for residential customers, and a different specification for partners. (TM Forum TMF644 Privacy 5.0.0, OpenAPI component PartyPrivacyProfileSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyPrivacyProfileSpecification/schema.json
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

#### PartyPrivacyProfileSpecification NGSI-v2 key-values Example

Here is an example of a PartyPrivacyProfileSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyPrivacyProfileSpecification:103",
  "type": "PartyPrivacyProfileSpecification",
  "tmfId": "103",
  "description": "This is the Individual Privacy Specification",
  "lastUpdate": "2019-07-06T10:36:30.709Z",
  "name": "Individual Privacy",
  "lifecycleStatus": "active",
  "version": "1",
  "applicableRole": [
    {
      "id": "owner_123",
      "@type": "PartyPrivacyRoleSpecification",
      "name": "owner"
    }
  ],
  "specCharacteristic": [
    {
      "id": "42",
      "criticalityLevel": "low",
      "description": "Can EmailAddress be used for information purpose",
      "name": "emailAddress",
      "configurable": true,
      "privacyType": "InternalPurpose",
      "privacyUsagePurpose": "ADMIN",
      "allowedRole": [
        {
          "id": "vendor_123",
          "@type": "PartyPrivacyRoleSpecification",
          "name": "vendor"
        }
      ],
      "characteristicValueSpecification": [
        {
          "isDefault": true,
          "valueType": "string",
          "value": "Yes",
          "@type": "StringCharacteristicValueSpecification"
        },
        {
          "isDefault": false,
          "valueType": "string",
          "value": "No",
          "@type": "StringCharacteristicValueSpecification"
        }
      ],
      "validFor": {
        "endDateTime": "2019-09-06T10:36:30.709Z",
        "startDateTime": "2020-09-06T10:36:30.709Z"
      },
      "@type": "PartyPrivacyProfileSpecificationCharacteristic"
    }
  ],
  "relatedParty": [
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "admin",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/203",
        "id": "203",
        "@referredType": "Individual"
      }
    }
  ],
  "validFor": {
    "endDateTime": "2019-09-06T10:36:30.709Z",
    "startDateTime": "2020-09-06T10:36:30.709Z"
  },
  "tmfType": "partyPrivacyProfileSpecification",
  "source": "Adapted from the example payload 'PartyPrivacyProfileSpecification_retrieve_example_response' of the TMF644 Privacy 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### PartyPrivacyProfileSpecification NGSI-v2 normalized Example

Here is an example of a PartyPrivacyProfileSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyPrivacyProfileSpecification:103",
  "type": "PartyPrivacyProfileSpecification",
  "tmfId": {
    "type": "Text",
    "value": "103"
  },
  "description": {
    "type": "Text",
    "value": "This is the Individual Privacy Specification"
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2019-07-06T10:36:30.709Z"
  },
  "name": {
    "type": "Text",
    "value": "Individual Privacy"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "active"
  },
  "version": {
    "type": "Text",
    "value": "1"
  },
  "applicableRole": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "owner_123",
        "@type": "PartyPrivacyRoleSpecification",
        "name": "owner"
      }
    ]
  },
  "specCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "42",
        "criticalityLevel": "low",
        "description": "Can EmailAddress be used for information purpose",
        "name": "emailAddress",
        "configurable": true,
        "privacyType": "InternalPurpose",
        "privacyUsagePurpose": "ADMIN",
        "allowedRole": [
          {
            "id": "vendor_123",
            "@type": "PartyPrivacyRoleSpecification",
            "name": "vendor"
          }
        ],
        "characteristicValueSpecification": [
          {
            "isDefault": true,
            "valueType": "string",
            "value": "Yes",
            "@type": "StringCharacteristicValueSpecification"
          },
          {
            "isDefault": false,
            "valueType": "string",
            "value": "No",
            "@type": "StringCharacteristicValueSpecification"
          }
        ],
        "validFor": {
          "endDateTime": "2019-09-06T10:36:30.709Z",
          "startDateTime": "2020-09-06T10:36:30.709Z"
        },
        "@type": "PartyPrivacyProfileSpecificationCharacteristic"
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "admin",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/203",
          "id": "203",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "2019-09-06T10:36:30.709Z",
      "startDateTime": "2020-09-06T10:36:30.709Z"
    }
  },
  "tmfType": {
    "type": "Text",
    "value": "partyPrivacyProfileSpecification"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'PartyPrivacyProfileSpecification_retrieve_example_response' of the TMF644 Privacy 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### PartyPrivacyProfileSpecification NGSI-LD key-values Example

Here is an example of a PartyPrivacyProfileSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyPrivacyProfileSpecification:103",
  "type": "PartyPrivacyProfileSpecification",
  "tmfId": "103",
  "description": "This is the Individual Privacy Specification",
  "lastUpdate": "2019-07-06T10:36:30.709Z",
  "name": "Individual Privacy",
  "lifecycleStatus": "active",
  "version": "1",
  "applicableRole": [
    {
      "id": "owner_123",
      "@type": "PartyPrivacyRoleSpecification",
      "name": "owner"
    }
  ],
  "specCharacteristic": [
    {
      "id": "42",
      "criticalityLevel": "low",
      "description": "Can EmailAddress be used for information purpose",
      "name": "emailAddress",
      "configurable": true,
      "privacyType": "InternalPurpose",
      "privacyUsagePurpose": "ADMIN",
      "allowedRole": [
        {
          "id": "vendor_123",
          "@type": "PartyPrivacyRoleSpecification",
          "name": "vendor"
        }
      ],
      "characteristicValueSpecification": [
        {
          "isDefault": true,
          "valueType": "string",
          "value": "Yes",
          "@type": "StringCharacteristicValueSpecification"
        },
        {
          "isDefault": false,
          "valueType": "string",
          "value": "No",
          "@type": "StringCharacteristicValueSpecification"
        }
      ],
      "validFor": {
        "endDateTime": "2019-09-06T10:36:30.709Z",
        "startDateTime": "2020-09-06T10:36:30.709Z"
      },
      "@type": "PartyPrivacyProfileSpecificationCharacteristic"
    }
  ],
  "relatedParty": [
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "admin",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/203",
        "id": "203",
        "@referredType": "Individual"
      }
    }
  ],
  "validFor": {
    "endDateTime": "2019-09-06T10:36:30.709Z",
    "startDateTime": "2020-09-06T10:36:30.709Z"
  },
  "tmfType": "partyPrivacyProfileSpecification",
  "source": "Adapted from the example payload 'PartyPrivacyProfileSpecification_retrieve_example_response' of the TMF644 Privacy 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyPrivacyProfileSpecification/context.jsonld"
  ]
}
```

</details>

#### PartyPrivacyProfileSpecification NGSI-LD normalized Example

Here is an example of a PartyPrivacyProfileSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyPrivacyProfileSpecification:103",
  "type": "PartyPrivacyProfileSpecification",
  "tmfId": {
    "type": "Property",
    "value": "103"
  },
  "description": {
    "type": "Property",
    "value": "This is the Individual Privacy Specification"
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2019-07-06T10:36:30.709Z"
  },
  "name": {
    "type": "Property",
    "value": "Individual Privacy"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "active"
  },
  "version": {
    "type": "Property",
    "value": "1"
  },
  "applicableRole": {
    "type": "Property",
    "value": [
      {
        "id": "owner_123",
        "@type": "PartyPrivacyRoleSpecification",
        "name": "owner"
      }
    ]
  },
  "specCharacteristic": {
    "type": "Property",
    "value": [
      {
        "id": "42",
        "criticalityLevel": "low",
        "description": "Can EmailAddress be used for information purpose",
        "name": "emailAddress",
        "configurable": true,
        "privacyType": "InternalPurpose",
        "privacyUsagePurpose": "ADMIN",
        "allowedRole": [
          {
            "id": "vendor_123",
            "@type": "PartyPrivacyRoleSpecification",
            "name": "vendor"
          }
        ],
        "characteristicValueSpecification": [
          {
            "isDefault": true,
            "valueType": "string",
            "value": "Yes",
            "@type": "StringCharacteristicValueSpecification"
          },
          {
            "isDefault": false,
            "valueType": "string",
            "value": "No",
            "@type": "StringCharacteristicValueSpecification"
          }
        ],
        "validFor": {
          "endDateTime": "2019-09-06T10:36:30.709Z",
          "startDateTime": "2020-09-06T10:36:30.709Z"
        },
        "@type": "PartyPrivacyProfileSpecificationCharacteristic"
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "admin",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/203",
          "id": "203",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "2019-09-06T10:36:30.709Z",
      "startDateTime": "2020-09-06T10:36:30.709Z"
    }
  },
  "tmfType": {
    "type": "Property",
    "value": "partyPrivacyProfileSpecification"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'PartyPrivacyProfileSpecification_retrieve_example_response' of the TMF644 Privacy 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyPrivacyProfileSpecification/context.jsonld"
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

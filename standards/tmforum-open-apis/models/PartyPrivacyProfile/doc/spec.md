<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PartyPrivacyProfile
===========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A Party Privacy Profile represents the set of Privacy settings defined for a Party (TM Forum TMF644 Privacy 5.0.0, OpenAPI component PartyPrivacyProfile; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PartyPrivacyProfile:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PartyPrivacyProfile'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PartyPrivacyProfile' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyPrivacyProfile:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `applicableForParty[*]`: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/applicableForParty](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/applicableForParty)
- `agreement[uri]`: Reference to Party Privacy Agreement resource. In TMF this is a PartyPrivacyAgreementRef object; here the NGSI-LD id of the referenced PartyPrivacyAgreement entity (urn:ngsi-ld:PartyPrivacyAgreement:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/agreement](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/agreement)
- `creationDate[date-time]`: The date on which the PartyPrivacyProfile was created. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/creationDate](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/creationDate)
- `lastUpdate[date-time]`: Date and time when the PartyPrivacyProfile was last updated. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/lastUpdate](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/lastUpdate)
- `description[string]`: Description of the privacy profile. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/description](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/description)
- `name[string]`: Name of the privacy profile. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/name](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/name)
- `status[string]`: The status of this profile (for example: created, terminated, etc.). Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/status](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/status)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/validFor](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `partyPrivacyProfileSpecification[uri]`: Reference to Party Privacy Specification resource. In TMF this is a PartyPrivacyProfileSpecificationRef object; here the NGSI-LD id of the referenced PartyPrivacyProfileSpecification entity (urn:ngsi-ld:PartyPrivacyProfileSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/partyPrivacyProfileSpecification](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/partyPrivacyProfileSpecification)
- `partyPrivacyProfileCharacteristic[array]`: List of characteristics of the privacy profile. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/partyPrivacyProfileCharacteristic](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/partyPrivacyProfileCharacteristic)
- `agreedByParty[*]`: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/agreedByParty](https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/agreedByParty)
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
PartyPrivacyProfile:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PartyPrivacyProfile:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PartyPrivacyProfile
      description: NGSI-LD Entity type. It must be equal to 'PartyPrivacyProfile'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PartyPrivacyProfile'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyPrivacyProfile:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    applicableForParty:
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
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/applicableForParty
    agreement:
      type: string
      format: uri
      description: Reference to Party Privacy Agreement resource. In TMF this is a PartyPrivacyAgreementRef object; here the NGSI-LD id of the referenced PartyPrivacyAgreement entity (urn:ngsi-ld:PartyPrivacyAgreement:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/agreement
    creationDate:
      type: string
      format: date-time
      description: The date on which the PartyPrivacyProfile was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/creationDate
    lastUpdate:
      type: string
      format: date-time
      description: Date and time when the PartyPrivacyProfile was last updated
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/lastUpdate
    description:
      type: string
      description: Description of the privacy profile
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/description
    name:
      type: string
      description: Name of the privacy profile
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/name
    status:
      type: string
      description: 'The status of this profile (for example: created, terminated, etc.)'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/status
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/validFor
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
    partyPrivacyProfileSpecification:
      type: string
      format: uri
      description: Reference to Party Privacy Specification resource. In TMF this is a PartyPrivacyProfileSpecificationRef object; here the NGSI-LD id of the referenced PartyPrivacyProfileSpecification entity (urn:ngsi-ld:PartyPrivacyProfileSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/partyPrivacyProfileSpecification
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
      description: List of characteristics of the privacy profile
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/partyPrivacyProfileCharacteristic
    agreedByParty:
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
        model: https://github.com/tmforum-apis/TMF644_Privacy/blob/v5.0.0/TMF644-Privacy-v5.0.0.oas.yaml#/components/schemas/PartyPrivacyProfile/properties/agreedByParty
  type: object
  description: A Party Privacy Profile represents the set of Privacy settings defined for a Party (TM Forum TMF644 Privacy 5.0.0, OpenAPI component PartyPrivacyProfile; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyPrivacyProfile/schema.json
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

#### PartyPrivacyProfile NGSI-v2 key-values Example

Here is an example of a PartyPrivacyProfile in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyPrivacyProfile:103",
  "type": "PartyPrivacyProfile",
  "tmfId": "103",
  "creationDate": "2019-09-06T04:54:42.690Z",
  "description": "Individual Privacy Profile",
  "name": "individual Consents",
  "status": "created",
  "agreedByParty": {
    "role": "owner",
    "partyOrPartyRole": {
      "id": "9176",
      "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/9176",
      "@type": "PartyRef",
      "@referredType": "Individual"
    },
    "@type": "RelatedPartyRefOrPartyRoleRef"
  },
  "agreement": "urn:ngsi-ld:PartyPrivacyAgreement:Agreement_5667789jjhbjklb7878",
  "applicableForParty": {
    "role": "user",
    "partyOrPartyRole": {
      "id": "7889",
      "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/7889",
      "@type": "PartyRef",
      "@referredType": "Individual"
    },
    "@type": "RelatedPartyRefOrPartyRoleRef"
  },
  "partyPrivacyProfileCharacteristic": [
    {
      "@type": "PartyPrivacyProfileCharacteristic",
      "characterisitc": {
        "id": "43",
        "name": "emailAddress",
        "valueType": "string",
        "value": "Yes",
        "@type": "StringCharacteristic"
      },
      "relatedParty": [
        {
          "role": "Vendor",
          "partyOrPartyRole": {
            "id": "8632",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/8632",
            "@type": "PartyRef",
            "@referredType": "Individual"
          },
          "@type": "RelatedPartyRefOrPartyRoleRef"
        }
      ]
    }
  ],
  "partyPrivacyProfileSpecification": "urn:ngsi-ld:PartyPrivacyProfileSpecification:103",
  "validFor": {
    "endDateTime": "2020-09-09T04:54:42.691Z",
    "startDateTime": "2019-09-06T04:54:42.691Z"
  },
  "tmfType": "PartyPrivacyProfile",
  "source": "Adapted from the example payload 'PartyPrivacyProfile_retrieve_example_response' of the TMF644 Privacy 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### PartyPrivacyProfile NGSI-v2 normalized Example

Here is an example of a PartyPrivacyProfile in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyPrivacyProfile:103",
  "type": "PartyPrivacyProfile",
  "tmfId": {
    "type": "Text",
    "value": "103"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2019-09-06T04:54:42.690Z"
  },
  "description": {
    "type": "Text",
    "value": "Individual Privacy Profile"
  },
  "name": {
    "type": "Text",
    "value": "individual Consents"
  },
  "status": {
    "type": "Text",
    "value": "created"
  },
  "agreedByParty": {
    "type": "StructuredValue",
    "value": {
      "role": "owner",
      "partyOrPartyRole": {
        "id": "9176",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/9176",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    }
  },
  "agreement": {
    "type": "URL",
    "value": "urn:ngsi-ld:PartyPrivacyAgreement:Agreement_5667789jjhbjklb7878"
  },
  "applicableForParty": {
    "type": "StructuredValue",
    "value": {
      "role": "user",
      "partyOrPartyRole": {
        "id": "7889",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/7889",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    }
  },
  "partyPrivacyProfileCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "PartyPrivacyProfileCharacteristic",
        "characterisitc": {
          "id": "43",
          "name": "emailAddress",
          "valueType": "string",
          "value": "Yes",
          "@type": "StringCharacteristic"
        },
        "relatedParty": [
          {
            "role": "Vendor",
            "partyOrPartyRole": {
              "id": "8632",
              "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/8632",
              "@type": "PartyRef",
              "@referredType": "Individual"
            },
            "@type": "RelatedPartyRefOrPartyRoleRef"
          }
        ]
      }
    ]
  },
  "partyPrivacyProfileSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:PartyPrivacyProfileSpecification:103"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "2020-09-09T04:54:42.691Z",
      "startDateTime": "2019-09-06T04:54:42.691Z"
    }
  },
  "tmfType": {
    "type": "Text",
    "value": "PartyPrivacyProfile"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'PartyPrivacyProfile_retrieve_example_response' of the TMF644 Privacy 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### PartyPrivacyProfile NGSI-LD key-values Example

Here is an example of a PartyPrivacyProfile in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyPrivacyProfile:103",
  "type": "PartyPrivacyProfile",
  "tmfId": "103",
  "creationDate": "2019-09-06T04:54:42.690Z",
  "description": "Individual Privacy Profile",
  "name": "individual Consents",
  "status": "created",
  "agreedByParty": {
    "role": "owner",
    "partyOrPartyRole": {
      "id": "9176",
      "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/9176",
      "@type": "PartyRef",
      "@referredType": "Individual"
    },
    "@type": "RelatedPartyRefOrPartyRoleRef"
  },
  "agreement": "urn:ngsi-ld:PartyPrivacyAgreement:Agreement_5667789jjhbjklb7878",
  "applicableForParty": {
    "role": "user",
    "partyOrPartyRole": {
      "id": "7889",
      "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/7889",
      "@type": "PartyRef",
      "@referredType": "Individual"
    },
    "@type": "RelatedPartyRefOrPartyRoleRef"
  },
  "partyPrivacyProfileCharacteristic": [
    {
      "@type": "PartyPrivacyProfileCharacteristic",
      "characterisitc": {
        "id": "43",
        "name": "emailAddress",
        "valueType": "string",
        "value": "Yes",
        "@type": "StringCharacteristic"
      },
      "relatedParty": [
        {
          "role": "Vendor",
          "partyOrPartyRole": {
            "id": "8632",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/8632",
            "@type": "PartyRef",
            "@referredType": "Individual"
          },
          "@type": "RelatedPartyRefOrPartyRoleRef"
        }
      ]
    }
  ],
  "partyPrivacyProfileSpecification": "urn:ngsi-ld:PartyPrivacyProfileSpecification:103",
  "validFor": {
    "endDateTime": "2020-09-09T04:54:42.691Z",
    "startDateTime": "2019-09-06T04:54:42.691Z"
  },
  "tmfType": "PartyPrivacyProfile",
  "source": "Adapted from the example payload 'PartyPrivacyProfile_retrieve_example_response' of the TMF644 Privacy 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyPrivacyProfile/context.jsonld"
  ]
}
```

</details>

#### PartyPrivacyProfile NGSI-LD normalized Example

Here is an example of a PartyPrivacyProfile in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyPrivacyProfile:103",
  "type": "PartyPrivacyProfile",
  "tmfId": {
    "type": "Property",
    "value": "103"
  },
  "creationDate": {
    "type": "Property",
    "value": "2019-09-06T04:54:42.690Z"
  },
  "description": {
    "type": "Property",
    "value": "Individual Privacy Profile"
  },
  "name": {
    "type": "Property",
    "value": "individual Consents"
  },
  "status": {
    "type": "Property",
    "value": "created"
  },
  "agreedByParty": {
    "type": "Property",
    "value": {
      "role": "owner",
      "partyOrPartyRole": {
        "id": "9176",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/9176",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    }
  },
  "agreement": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PartyPrivacyAgreement:Agreement_5667789jjhbjklb7878"
  },
  "applicableForParty": {
    "type": "Property",
    "value": {
      "role": "user",
      "partyOrPartyRole": {
        "id": "7889",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/7889",
        "@type": "PartyRef",
        "@referredType": "Individual"
      },
      "@type": "RelatedPartyRefOrPartyRoleRef"
    }
  },
  "partyPrivacyProfileCharacteristic": {
    "type": "Property",
    "value": [
      {
        "@type": "PartyPrivacyProfileCharacteristic",
        "characterisitc": {
          "id": "43",
          "name": "emailAddress",
          "valueType": "string",
          "value": "Yes",
          "@type": "StringCharacteristic"
        },
        "relatedParty": [
          {
            "role": "Vendor",
            "partyOrPartyRole": {
              "id": "8632",
              "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/8632",
              "@type": "PartyRef",
              "@referredType": "Individual"
            },
            "@type": "RelatedPartyRefOrPartyRoleRef"
          }
        ]
      }
    ]
  },
  "partyPrivacyProfileSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PartyPrivacyProfileSpecification:103"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "2020-09-09T04:54:42.691Z",
      "startDateTime": "2019-09-06T04:54:42.691Z"
    }
  },
  "tmfType": {
    "type": "Property",
    "value": "PartyPrivacyProfile"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'PartyPrivacyProfile_retrieve_example_response' of the TMF644 Privacy 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyPrivacyProfile/context.jsonld"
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

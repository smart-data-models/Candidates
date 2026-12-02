<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Partnership
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A partnership represents a formalized collaboration between various parties, each party playing a role in the partnership. The parties playing a role in the partnership represented by the Partner entity. The structure of a partnership is specified by a PartnershipSpecification which contain all the information for the setup of the partnership, including the list of identified roles and the agreement that should apply. (TM Forum TMF668 Partnership Management 4.0, Swagger definition Partnership; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Partnership:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Partnership'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Partnership:&lt;tmfId&gt;. The identifier of the partnership. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/id](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/id)
- `href[string]`: The reference url for this partnership. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/href](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/href)
- `description[string]`: An explanatory text regarding this partnership. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/description](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/description)
- `name[string]`: An identifying name for the partnership. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/name](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/name)
- `partner[array]`: The list of partners of the partnership, where a partner represents a party playing a given role. Hence a partner structure includes primarily a reference to the engaged party and a role name matching necessarily the name of one of the role specifications defined in the specification of the partnership. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/partner](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/partner)
- `specification[uri]`: The specification of this partnership. In TMF this is a PartnershipSpecificationRef object; here the NGSI-LD id of the referenced PartnershipSpecification entity (urn:ngsi-ld:PartnershipSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/specification](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/specification)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/@baseType](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/@schemaLocation](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Partnership' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/@type](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `name`
- `specification`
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
Partnership:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Partnership:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Partnership
      description: NGSI-LD Entity type. It must be equal to 'Partnership'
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
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Partnership:<tmfId>. The identifier of the partnership
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/id
    href:
      type: string
      description: The reference url for this partnership
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/href
    description:
      type: string
      description: An explanatory text regarding this partnership
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/description
    name:
      type: string
      description: An identifying name for the partnership.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/name
    partner:
      type: array
      items:
        type: object
        description: A party playing a given role in the partnership
        required:
        - engagedParty
        - name
        properties:
          id:
            type: string
            description: Unique identifier for Partners
          href:
            type: string
            description: Url used to reference the partner.
          name:
            type: string
            description: A word, term, or phrase by which the Partner is known and distinguished from other Partners.
          status:
            type: string
            description: Used to track the lifecycle status of the partner.
          statusReason:
            type: string
            description: A string providing an explanation on the value of the status lifecycle. For instance if the status is Rejected, statusReason will provide the reason for rejection.
          account:
            type: array
            items:
              type: object
              description: Account reference. A account may be a party account or a financial account.
              properties:
                id:
                  type: string
                  description: Unique identifier of the account
                href:
                  type: string
                  description: Reference of the account
                description:
                  type: string
                  description: Detailed description of the account
                name:
                  type: string
                  description: Name of the account
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  format: uri
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
              required:
              - id
          agreement:
            type: array
            items:
              type: object
              description: Agreement reference. An agreement represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications.
              properties:
                id:
                  type: string
                  description: Unique identifier of a related entity.
                href:
                  type: string
                  description: Reference of the related entity.
                name:
                  type: string
                  description: Name of the agreement
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  format: uri
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
              required:
              - id
          characteristic:
            type: array
            items:
              type: object
              description: Describes a given characteristic of an object or entity through a name/value pair.
              required:
              - name
              - value
              properties:
                name:
                  type: string
                  description: Name of the characteristic
                valueType:
                  type: string
                  description: Data type of the value of the characteristic
                value:
                  description: The value of the characteristic
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  format: uri
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
            description: Describes the characteristic of a partner.
          contactMedium:
            type: array
            items:
              type: object
              description: Indicates the contact medium that could be used to contact the party.
              properties:
                mediumType:
                  type: string
                  description: 'Type of the contact medium, such as: email address, telephone number, postal address'
                preferred:
                  type: boolean
                  description: If true, indicates that is the preferred contact medium
                characteristic:
                  type: object
                  description: Any additional characteristic(s) of this contact medium
                  properties:
                    city:
                      type: string
                      description: The city
                    contactType:
                      type: string
                      description: 'The type of contact, for example: phone number such as mobile, fixed home, fixed office. postal address such as shipping instalation…'
                    country:
                      type: string
                      description: The country
                    emailAddress:
                      type: string
                      description: Full email address in standard format
                    faxNumber:
                      type: string
                      description: The fax number of the contact
                    phoneNumber:
                      type: string
                      description: The primary phone number of the contact
                    postCode:
                      type: string
                      description: Postcode
                    socialNetworkId:
                      type: string
                      description: Identifier as a member of a social network
                    stateOrProvince:
                      type: string
                      description: State or province
                    street1:
                      type: string
                      description: Describes the street
                    street2:
                      type: string
                      description: Complementary street description
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                      format: uri
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
                validFor:
                  type: object
                  description: The time period that the contact medium is valid for
                  properties:
                    endDateTime:
                      type: string
                      format: date-time
                      description: End of the time period, using IETC-RFC-3339 format
                    startDateTime:
                      type: string
                      format: date-time
                      description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  format: uri
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
          creditProfile:
            type: array
            items:
              type: object
              description: Credit profile for the party (containing credit scoring, ...). By default only the current credit profile is retrieved. It can be used as a list to give the party credit profiles history, the first one in the list will be the current one.
              properties:
                creditProfileDate:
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
                  description: The period for which the profile is valid
                  properties:
                    endDateTime:
                      type: string
                      format: date-time
                      description: End of the time period, using IETC-RFC-3339 format
                    startDateTime:
                      type: string
                      format: date-time
                      description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  format: uri
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
          engagedParty:
            type: object
            description: The reference to the party engaged in this partnership.
            required:
            - '@referredType'
            - id
            properties:
              id:
                type: string
                description: Unique identifier of a related entity.
              href:
                type: string
                description: Reference of the related entity.
              name:
                type: string
                description: Name of the related entity.
              role:
                type: string
                description: Role played by the related party
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
                format: uri
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class entity name
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
          paymentMethod:
            type: array
            items:
              type: object
              description: PaymentMethod reference. A payment method defines a specific mean of payment (e.g direct debit).
              properties:
                id:
                  type: string
                  description: Unique identifier of the payment mean
                href:
                  type: string
                  description: Reference of the payment mean
                name:
                  type: string
                  description: Name of the payment mean
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  format: uri
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
              required:
              - id
          relatedParty:
            type: array
            items:
              type: object
              description: Related Entity reference. A related party defines party or party role linked to a specific entity.
              required:
              - '@referredType'
              - id
              properties:
                id:
                  type: string
                  description: Unique identifier of a related entity.
                href:
                  type: string
                  description: Reference of the related entity.
                name:
                  type: string
                  description: Name of the related entity.
                role:
                  type: string
                  description: Role played by the related party
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  format: uri
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
          validFor:
            type: object
            description: The time period that the Partner is valid for.
            properties:
              endDateTime:
                type: string
                format: date-time
                description: End of the time period, using IETC-RFC-3339 format
              startDateTime:
                type: string
                format: date-time
                description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
            format: uri
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: The list of partners of the partnership, where a partner represents a party playing a given role. Hence a partner structure includes primarily a reference to the engaged party and a role name matching necessarily the name of one of the role specifications defined in the specification of the partnership.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/partner
    specification:
      type: string
      format: uri
      description: The specification of this partnership. In TMF this is a PartnershipSpecificationRef object; here the NGSI-LD id of the referenced PartnershipSpecification entity (urn:ngsi-ld:PartnershipSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/specification
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Partnership'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/Partnership/properties/@type
  type: object
  description: A partnership represents a formalized collaboration between various parties, each party playing a role in the partnership. The parties playing a role in the partnership represented by the Partner entity. The structure of a partnership is specified by a PartnershipSpecification which contain all the information for the setup of the partnership, including the list of identified roles and the agreement that should apply. (TM Forum TMF668 Partnership Management 4.0, Swagger definition Partnership; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - name
  - specification
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Partnership/schema.json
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

#### Partnership NGSI-v2 key-values Example

Here is an example of a Partnership in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Partnership:5e4c2b30-0000-4000-8000-e54de67b17ff",
  "type": "Partnership",
  "tmfId": "5e4c2b30-0000-4000-8000-e54de67b17ff",
  "tmfType": "Partnership",
  "description": "Illustrative Partnership (synthetic example generated from the TMF668 schema).",
  "name": "Example Partnership",
  "specification": "urn:ngsi-ld:PartnershipSpecification:d110ae6c-0000-4000-8000-20f111aa92ab",
  "source": "Synthetic example generated from the TMF668 Partnership Management 4.0 Swagger schema (the specification has no example payload for Partnership); values are placeholders, not real data."
}
```

</details>

#### Partnership NGSI-v2 normalized Example

Here is an example of a Partnership in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Partnership:5e4c2b30-0000-4000-8000-e54de67b17ff",
  "type": "Partnership",
  "tmfId": {
    "type": "Text",
    "value": "5e4c2b30-0000-4000-8000-e54de67b17ff"
  },
  "tmfType": {
    "type": "Text",
    "value": "Partnership"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative Partnership (synthetic example generated from the TMF668 schema)."
  },
  "name": {
    "type": "Text",
    "value": "Example Partnership"
  },
  "specification": {
    "type": "URL",
    "value": "urn:ngsi-ld:PartnershipSpecification:d110ae6c-0000-4000-8000-20f111aa92ab"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF668 Partnership Management 4.0 Swagger schema (the specification has no example payload for Partnership); values are placeholders, not real data."
  }
}
```

</details>

#### Partnership NGSI-LD key-values Example

Here is an example of a Partnership in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Partnership:5e4c2b30-0000-4000-8000-e54de67b17ff",
  "type": "Partnership",
  "tmfId": "5e4c2b30-0000-4000-8000-e54de67b17ff",
  "tmfType": "Partnership",
  "description": "Illustrative Partnership (synthetic example generated from the TMF668 schema).",
  "name": "Example Partnership",
  "specification": "urn:ngsi-ld:PartnershipSpecification:d110ae6c-0000-4000-8000-20f111aa92ab",
  "source": "Synthetic example generated from the TMF668 Partnership Management 4.0 Swagger schema (the specification has no example payload for Partnership); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Partnership/context.jsonld"
  ]
}
```

</details>

#### Partnership NGSI-LD normalized Example

Here is an example of a Partnership in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Partnership:5e4c2b30-0000-4000-8000-e54de67b17ff",
  "type": "Partnership",
  "tmfId": {
    "type": "Property",
    "value": "5e4c2b30-0000-4000-8000-e54de67b17ff"
  },
  "tmfType": {
    "type": "Property",
    "value": "Partnership"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative Partnership (synthetic example generated from the TMF668 schema)."
  },
  "name": {
    "type": "Property",
    "value": "Example Partnership"
  },
  "specification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PartnershipSpecification:d110ae6c-0000-4000-8000-20f111aa92ab"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF668 Partnership Management 4.0 Swagger schema (the specification has no example payload for Partnership); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Partnership/context.jsonld"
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

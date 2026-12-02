<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Organization
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A party (organization) (Open Contracting Data Standard 1.1.5, Organization: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization. Field names are kept verbatim except 'id' -&gt; 'ocdsId' and 'value' -&gt; 'ocdsValue'.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity (NGSI-LD). Built from the OCDS identifiers, see the model notes.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Organization'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: Common name. A common name for this organization or other participant in the contracting process. The identifier object provides a space for the formal legal name, and so this may either repeat that value, or may provide the common name by which this organization or entity is known. This field may also include details of the department or sub-unit involved in this contracting process. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/name](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/name)
- `ocdsId[string]`: Entity ID. The ID used for cross-referencing to this party from other sections of the release. This field may be built with the following structure {identifier.scheme}-{identifier.id}(-{department-identifier}). OCDS field 'id', renamed because 'id' is reserved in NGSI-LD. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/id](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/id)
- `identifier[object]`: Primary identifier. The primary identifier for this organization or participant. Identifiers that uniquely pick out a legal entity should be preferred. Consult the [organization identifier guidance](https://standard.open-contracting.org/1.1/en/schema/identifiers/) for the preferred scheme and identifier to use. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/identifier](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/identifier)
  - `scheme[string]`: Organization identifiers should be taken from an existing organization identifier list. The scheme field is used to indicate the list or register from which the identifier is taken. This value should be taken from the [Organization Identifier Scheme](https://standard.open-contracting.org/1.1/en/schema/codelists/#organization-identifier-scheme) codelist.
  - `id[*]`: The identifier of the organization in the selected scheme.
  - `legalName[string]`: The legally registered name of the organization.
  - `uri[uri]`: A URI to identify the organization, such as those provided by [Open Corporates](http://www.opencorporates.com) or some other relevant URI provider. This is not for listing the website of the organization: that can be done through the URL field of the Organization contact point.
- `additionalIdentifiers[array]`: Additional identifiers. A list of additional / supplemental identifiers for the organization or participant, using the [organization identifier guidance](https://standard.open-contracting.org/1.1/en/schema/identifiers/). This can be used to provide an internally used identifier for this organization in addition to the primary legal entity identifier. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/additionalIdentifiers](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/additionalIdentifiers)
- `address[object]`: Address. An address. This may be the legally registered address of the organization, or may be a correspondence address for this particular contracting process. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/address](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/address)
  - `streetAddress[string]`: The street address. For example, 1600 Amphitheatre Pkwy.
  - `locality[string]`: The locality. For example, Mountain View.
  - `region[string]`: The region. For example, CA.
  - `postalCode[string]`: The postal code. For example, 94043.
  - `countryName[string]`: The country name. For example, United States.
- `contactPoint[object]`: Contact point. Contact details that can be used for this party. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/contactPoint](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/contactPoint)
  - `name[string]`: The name of the contact person, department, or contact point, for correspondence relating to this contracting process.
  - `email[string]`: The e-mail address of the contact point/person.
  - `telephone[string]`: The telephone number of the contact point/person. This should include the international dialing code.
  - `faxNumber[string]`: The fax number of the contact point/person. This should include the international dialing code.
  - `url[uri]`: A web address for the contact point/person.
- `roles[array]`: Party roles. The party's role(s) in the contracting process, using the open [partyRole](https://standard.open-contracting.org/1.1/en/schema/codelists/#party-role) codelist. (OCDS open codelist partyRole.csv.). Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/roles](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/roles)
- `details[object]`: Details. Additional classification information about parties can be provided using partyDetail extensions that define particular fields and classification schemes. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/details](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/details)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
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
Organization:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity (NGSI-LD). Built from the OCDS identifiers, see the model notes.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Organization
      description: NGSI-LD Entity type. It must be equal to 'Organization'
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
    name:
      description: Common name. A common name for this organization or other participant in the contracting process. The identifier object provides a space for the formal legal name, and so this may either repeat that value, or may provide the common name by which this organization or entity is known. This field may also include details of the department or sub-unit involved in this contracting process.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/name
      type: string
    ocdsId:
      type: string
      description: Entity ID. The ID used for cross-referencing to this party from other sections of the release. This field may be built with the following structure {identifier.scheme}-{identifier.id}(-{department-identifier}). OCDS field 'id', renamed because 'id' is reserved in NGSI-LD.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/id
    identifier:
      description: Primary identifier. The primary identifier for this organization or participant. Identifiers that uniquely pick out a legal entity should be preferred. Consult the [organization identifier guidance](https://standard.open-contracting.org/1.1/en/schema/identifiers/) for the preferred scheme and identifier to use.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/identifier
      type: object
      properties:
        scheme:
          title: Scheme
          description: Organization identifiers should be taken from an existing organization identifier list. The scheme field is used to indicate the list or register from which the identifier is taken. This value should be taken from the [Organization Identifier Scheme](https://standard.open-contracting.org/1.1/en/schema/codelists/#organization-identifier-scheme) codelist.
          type: string
        id:
          title: ID
          description: The identifier of the organization in the selected scheme.
          type:
          - string
          - integer
        legalName:
          title: Legal Name
          description: The legally registered name of the organization.
          type: string
        uri:
          title: URI
          description: 'A URI to identify the organization, such as those provided by [Open Corporates](http://www.opencorporates.com) or some other relevant URI provider. This is not for listing the website of the organization: that can be done through the URL field of the Organization contact point.'
          type: string
          format: uri
    additionalIdentifiers:
      description: Additional identifiers. A list of additional / supplemental identifiers for the organization or participant, using the [organization identifier guidance](https://standard.open-contracting.org/1.1/en/schema/identifiers/). This can be used to provide an internally used identifier for this organization in addition to the primary legal entity identifier.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/additionalIdentifiers
      type: array
      items:
        title: Identifier
        description: A unique identifier for a party (organization).
        type: object
        properties:
          scheme:
            title: Scheme
            description: Organization identifiers should be taken from an existing organization identifier list. The scheme field is used to indicate the list or register from which the identifier is taken. This value should be taken from the [Organization Identifier Scheme](https://standard.open-contracting.org/1.1/en/schema/codelists/#organization-identifier-scheme) codelist.
            type: string
          id:
            title: ID
            description: The identifier of the organization in the selected scheme.
            type:
            - string
            - integer
          legalName:
            title: Legal Name
            description: The legally registered name of the organization.
            type: string
          uri:
            title: URI
            description: 'A URI to identify the organization, such as those provided by [Open Corporates](http://www.opencorporates.com) or some other relevant URI provider. This is not for listing the website of the organization: that can be done through the URL field of the Organization contact point.'
            type: string
            format: uri
      uniqueItems: true
    address:
      description: Address. An address. This may be the legally registered address of the organization, or may be a correspondence address for this particular contracting process.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/address
      type: object
      properties:
        streetAddress:
          title: Street address
          type: string
          description: The street address. For example, 1600 Amphitheatre Pkwy.
        locality:
          title: Locality
          type: string
          description: The locality. For example, Mountain View.
        region:
          title: Region
          type: string
          description: The region. For example, CA.
        postalCode:
          title: Postal code
          type: string
          description: The postal code. For example, 94043.
        countryName:
          title: Country name
          type: string
          description: The country name. For example, United States.
    contactPoint:
      type: object
      description: Contact point. Contact details that can be used for this party.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/contactPoint
      properties:
        name:
          title: Name
          type: string
          description: The name of the contact person, department, or contact point, for correspondence relating to this contracting process.
        email:
          title: Email
          type: string
          description: The e-mail address of the contact point/person.
        telephone:
          title: Telephone
          type: string
          description: The telephone number of the contact point/person. This should include the international dialing code.
        faxNumber:
          title: Fax number
          type: string
          description: The fax number of the contact point/person. This should include the international dialing code.
        url:
          title: URL
          type: string
          description: A web address for the contact point/person.
          format: uri
    roles:
      description: Party roles. The party's role(s) in the contracting process, using the open [partyRole](https://standard.open-contracting.org/1.1/en/schema/codelists/#party-role) codelist. (OCDS open codelist partyRole.csv.)
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/roles
      type: array
      items:
        type: string
    details:
      type: object
      description: Details. Additional classification information about parties can be provided using partyDetail extensions that define particular fields and classification schemes.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization/properties/details
  type: object
  description: 'A party (organization) (Open Contracting Data Standard 1.1.5, Organization: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Organization. Field names are kept verbatim except ''id'' -> ''ocdsId'' and ''value'' -> ''ocdsValue''.)'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: OCDS,OpenContracting,PublicProcurement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/ocds/models/Organization/schema.json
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

#### Organization NGSI-v2 key-values Example

Here is an example of a Organization in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:GB-COH-RS008181",
  "type": "Organization",
  "ocdsId": "GB-COH-RS008181",
  "name": "Citizen Housing Group Ltd",
  "identifier": {
    "legalName": "Citizen Housing Group Ltd",
    "id": "RS008181",
    "scheme": "GB-COH"
  },
  "address": {
    "streetAddress": "4040 Lakeside",
    "locality": "Birmingham",
    "region": "UKG32",
    "postalCode": "B377YN",
    "countryName": "United Kingdom"
  },
  "roles": [
    "buyer"
  ],
  "details": {
    "url": "http://www.citizenhousing.org.uk",
    "classifications": [
      {
        "scheme": "TED_CA_TYPE",
        "id": "BODY_PUBLIC",
        "description": "Body governed by public law"
      },
      {
        "scheme": "COFOG",
        "id": "06",
        "description": "Housing and community amenities"
      }
    ]
  },
  "source": "UK Find a Tender Service, OCDS release 108186-2026 of ocds-h6vhtk-07bc1b (https://www.find-tender.service.gov.uk/Notice/108186-2026), Open Government Licence v3.0. Only OCDS 1.1.5 core fields are kept; extension fields are left out. The contact person's name and e-mail are left out."
}
```

</details>

#### Organization NGSI-v2 normalized Example

Here is an example of a Organization in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:GB-COH-RS008181",
  "type": "Organization",
  "ocdsId": {
    "type": "Text",
    "value": "GB-COH-RS008181"
  },
  "name": {
    "type": "Text",
    "value": "Citizen Housing Group Ltd"
  },
  "identifier": {
    "type": "StructuredValue",
    "value": {
      "legalName": "Citizen Housing Group Ltd",
      "id": "RS008181",
      "scheme": "GB-COH"
    }
  },
  "address": {
    "type": "StructuredValue",
    "value": {
      "streetAddress": "4040 Lakeside",
      "locality": "Birmingham",
      "region": "UKG32",
      "postalCode": "B377YN",
      "countryName": "United Kingdom"
    }
  },
  "roles": {
    "type": "StructuredValue",
    "value": [
      "buyer"
    ]
  },
  "details": {
    "type": "StructuredValue",
    "value": {
      "url": "http://www.citizenhousing.org.uk",
      "classifications": [
        {
          "scheme": "TED_CA_TYPE",
          "id": "BODY_PUBLIC",
          "description": "Body governed by public law"
        },
        {
          "scheme": "COFOG",
          "id": "06",
          "description": "Housing and community amenities"
        }
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "UK Find a Tender Service, OCDS release 108186-2026 of ocds-h6vhtk-07bc1b (https://www.find-tender.service.gov.uk/Notice/108186-2026), Open Government Licence v3.0. Only OCDS 1.1.5 core fields are kept; extension fields are left out. The contact person's name and e-mail are left out."
  }
}
```

</details>

#### Organization NGSI-LD key-values Example

Here is an example of a Organization in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:GB-COH-RS008181",
  "type": "Organization",
  "ocdsId": "GB-COH-RS008181",
  "name": "Citizen Housing Group Ltd",
  "identifier": {
    "legalName": "Citizen Housing Group Ltd",
    "id": "RS008181",
    "scheme": "GB-COH"
  },
  "address": {
    "streetAddress": "4040 Lakeside",
    "locality": "Birmingham",
    "region": "UKG32",
    "postalCode": "B377YN",
    "countryName": "United Kingdom"
  },
  "roles": [
    "buyer"
  ],
  "details": {
    "url": "http://www.citizenhousing.org.uk",
    "classifications": [
      {
        "scheme": "TED_CA_TYPE",
        "id": "BODY_PUBLIC",
        "description": "Body governed by public law"
      },
      {
        "scheme": "COFOG",
        "id": "06",
        "description": "Housing and community amenities"
      }
    ]
  },
  "source": "UK Find a Tender Service, OCDS release 108186-2026 of ocds-h6vhtk-07bc1b (https://www.find-tender.service.gov.uk/Notice/108186-2026), Open Government Licence v3.0. Only OCDS 1.1.5 core fields are kept; extension fields are left out. The contact person's name and e-mail are left out.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/ocds/models/Organization/context.jsonld"
  ]
}
```

</details>

#### Organization NGSI-LD normalized Example

Here is an example of a Organization in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:GB-COH-RS008181",
  "type": "Organization",
  "ocdsId": {
    "type": "Property",
    "value": "GB-COH-RS008181"
  },
  "name": {
    "type": "Property",
    "value": "Citizen Housing Group Ltd"
  },
  "identifier": {
    "type": "Property",
    "value": {
      "legalName": "Citizen Housing Group Ltd",
      "id": "RS008181",
      "scheme": "GB-COH"
    }
  },
  "address": {
    "type": "Property",
    "value": {
      "streetAddress": "4040 Lakeside",
      "locality": "Birmingham",
      "region": "UKG32",
      "postalCode": "B377YN",
      "countryName": "United Kingdom"
    }
  },
  "roles": {
    "type": "Property",
    "value": [
      "buyer"
    ]
  },
  "details": {
    "type": "Property",
    "value": {
      "url": "http://www.citizenhousing.org.uk",
      "classifications": [
        {
          "scheme": "TED_CA_TYPE",
          "id": "BODY_PUBLIC",
          "description": "Body governed by public law"
        },
        {
          "scheme": "COFOG",
          "id": "06",
          "description": "Housing and community amenities"
        }
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "UK Find a Tender Service, OCDS release 108186-2026 of ocds-h6vhtk-07bc1b (https://www.find-tender.service.gov.uk/Notice/108186-2026), Open Government Licence v3.0. Only OCDS 1.1.5 core fields are kept; extension fields are left out. The contact person's name and e-mail are left out."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/ocds/models/Organization/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DigitalProductPassport
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/untp-v0.8.0)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://vocabulary.uncefact.org/untp/DigitalProductPassport . A digital Product Passport (DPP) credential. A W3C Verifiable Credential (VCDM 2.0) envelope whose credentialSubject is a Product (https://untp.unece.org/docs/specification/DigitalProductPassport/). In this candidate, the envelope (issuer, validity, credential status, render/issuing-software metadata) is kept as its own entity with a `product` Relationship to a separately-addressable Product entity, rather than inlining the full Product schema -- see standard-metadata.yaml.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: A unique identifier (URI) assigned to this verifiable credential. Example: https://example-company.com/credentials/2a423366-a0d6-4855-ba65-2e0c926d09b0.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DigitalProductPassport'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `vcContext[array]`: The W3C Verifiable Credential JSON-LD context array for this credential (e.g. [https://www.w3.org/ns/credentials/v2, https://vocabulary.uncefact.org/untp/0.8.0/context/]). Named `vcContext` here (instead of the source's own `@context`) to avoid colliding with NGSI-LD's own reserved top-level `@context` mechanism -- this property holds the W3C VC context array as plain data, it is not this NGSI-LD entity's own linked-data context. Example: [https://www.w3.org/ns/credentials/v2, https://vocabulary.uncefact.org/untp/0.8.0/context/].
- `issuer[object]`: The organisation that is the issuer of this VC. Note that the id property MUST be a W3C DID. Other identifiers such as tax registration numbers can be listed in the otherIdentifiers property.
  - `id[uri]`: The W3C DID of the issuer - should be a did:web or did:webvh. Example: did:web:identifiers.example-company.com:12345.
  - `name[string]`: The name of the issuer person or organisation. Example: Example Company Pty Ltd.
  - `issuerAlsoKnownAs[array]`: An optional list of other registered identifiers for this credential issuer
- `validFrom[date-time]`: The date and time from which the credential is valid. Example: 2024-03-15T12:00:00Z.
- `validUntil[date-time]`: The expiry date (if applicable) of this verifiable credential. Example: 2034-03-15T12:00:00Z.
- `name[string]`: Name of this verifiable credential instance (eg the title of a digital product passport, facility record, lifecycle event, or conformity credential). Example: Some name.
- `credentialStatus[object]`: A W3C VCDM2.0 compliant object containing credential status information.
  - `type[string]`: The type of status list - must be set to The type property MUST be BitstringStatusListEntry.. Example: BitstringStatusListEntry.
  - `id[uri]`: optional identifier of this status list entry. Example: https://example-cab.com/credentials/status/3#94567.
  - `statusPurpose[string]`: Status purpose drawn from a standard list but extensible as per w3c bitstring status list specification. Example: refresh.
  - `statusListIndex[integer]`: The statusListIndex property MUST be an arbitrary size integer greater than or equal to 0, expressed as a string in base 10. The value identifies the position of the status of the verifiable credential. Example: 94567.
  - `statusListCredential[uri]`: The statusListCredential property MUST be a URL to a verifiable credential. When the URL is dereferenced, the resulting verifiable credential MUST have type property that includes the BitstringStatusListCredential value. Example: https://example-cab.com/credentials/status/4.
- `renderMethod[array]`: Human rendering information for this credential. An array of render methods (eg RenderTemplate2024) that may be used to display the credential.
- `issuingSoftware[object]`: Optional metadata identifying the software product (and its vendor) that issued this credential. Useful for vendor traceability and conformity testing. Issuers MAY omit this property.
  - `id[uri]`: A resolvable identifier for the specific version of the software product that issued this credential. Example: https://example.com/.well-known/untp/software/yourproduct/2026.04.1.
  - `name[string]`: The name of the software product that issued this credential. Example: Your Product Name.
  - `version[string]`: The version of the software product that issued this credential. Example: 2026.04.1.
  - `vendor[object]`: The vendor of the software product that issued this credential.
- `product[uri]`: The product that is the subject of this digital product passport. Links to a Product entity. Replaces the source schema's inline `credentialSubject` ($ref to the Product definition) with a Relationship to a separately-addressable Product entity, per this candidate's two-entity architecture -- see standard-metadata.yaml.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `issuer`
- `name`
- `product`
- `type`
- `validFrom`
- `vcContext`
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
DigitalProductPassport:
  properties:
    id:
      type: string
      format: uri
      description: 'A unique identifier (URI) assigned to this verifiable credential. Example: https://example-company.com/credentials/2a423366-a0d6-4855-ba65-2e0c926d09b0.'
    type:
      type: string
      enum:
      - DigitalProductPassport
      description: NGSI-LD Entity type. It must be equal to 'DigitalProductPassport'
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
      description: A sequence of characters giving the source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    vcContext:
      type: array
      items:
        type: string
      description: 'The W3C Verifiable Credential JSON-LD context array for this credential (e.g. [https://www.w3.org/ns/credentials/v2, https://vocabulary.uncefact.org/untp/0.8.0/context/]). Named `vcContext` here (instead of the source''s own `@context`) to avoid colliding with NGSI-LD''s own reserved top-level `@context` mechanism -- this property holds the W3C VC context array as plain data, it is not this NGSI-LD entity''s own linked-data context. Example: [https://www.w3.org/ns/credentials/v2, https://vocabulary.uncefact.org/untp/0.8.0/context/].'
      x-ngsi:
        type: Property
      readOnly: true
      prefixItems:
      - const: https://www.w3.org/ns/credentials/v2
        type: string
      - const: https://vocabulary.uncefact.org/untp/0.8.0/context/
        type: string
      default:
      - https://www.w3.org/ns/credentials/v2
      - https://vocabulary.uncefact.org/untp/0.8.0/context/
      minItems: 2
      uniqueItems: true
    issuer:
      type: object
      description: The organisation that is the issuer of this VC. Note that the id property MUST be a W3C DID.  Other identifiers such as tax registration numbers can be listed in the otherIdentifiers property.
      x-ngsi:
        type: Property
      required:
      - id
      - name
      properties:
        id:
          type: string
          format: uri
          description: 'The W3C DID of the issuer - should be a did:web or did:webvh. Example: did:web:identifiers.example-company.com:12345.'
        name:
          type: string
          description: 'The name of the issuer person or organisation. Example: Example Company Pty Ltd.'
        issuerAlsoKnownAs:
          type: array
          items:
            type: object
            required:
            - id
            - name
            properties:
              id:
                type: string
                format: uri
                description: 'Globally unique identifier of this party. Typically represented as a URI identifierScheme/Identifier URI. Example: https://sample-business-register.gov/123456789.'
              name:
                type: string
                description: 'Legal registered name of this party. Example: Sample Company Ltd.'
              registeredId:
                type: string
                description: 'The registration number (alphanumeric) of the Party within the register. Unique within the register. Example: 90664869327.'
          description: 'An optional list of other registered identifiers for this credential issuer '
    validFrom:
      type: string
      format: date-time
      description: 'The date and time from which the credential is valid. Example: 2024-03-15T12:00:00Z.'
      x-ngsi:
        type: Property
    validUntil:
      type: string
      format: date-time
      description: 'The expiry date (if applicable) of this verifiable credential. Example: 2034-03-15T12:00:00Z.'
      x-ngsi:
        type: Property
    name:
      type: string
      description: 'Name of this verifiable credential instance (eg the title of a digital product passport, facility record, lifecycle event, or conformity credential). Example: Some name.'
      x-ngsi:
        type: Property
    credentialStatus:
      type: object
      description: A W3C VCDM2.0 compliant object containing credential status information.
      x-ngsi:
        type: Property
      required:
      - type
      - statusPurpose
      - statusListIndex
      - statusListCredential
      properties:
        type:
          type: string
          enum:
          - BitstringStatusListEntry
          description: 'The type of status list - must be set to The type property MUST be BitstringStatusListEntry.. Example: BitstringStatusListEntry.'
        id:
          type: string
          format: uri
          description: 'optional identifier of this status list entry. Example: https://example-cab.com/credentials/status/3#94567.'
        statusPurpose:
          type: string
          enum:
          - refresh
          - revocation
          - suspension
          - message
          description: 'Status purpose drawn from a standard list but extensible as per w3c bitstring status list specification. Example: refresh.'
        statusListIndex:
          minimum: 0
          type: integer
          description: "\tThe statusListIndex property MUST be an arbitrary size integer greater than or equal to 0, expressed as a string in base 10. The value identifies the position of the status of the verifiable credential. Example: 94567."
        statusListCredential:
          type: string
          format: uri
          description: 'The statusListCredential property MUST be a URL to a verifiable credential. When the URL is dereferenced, the resulting verifiable credential MUST have type property that includes the BitstringStatusListCredential value. Example: https://example-cab.com/credentials/status/4.'
    renderMethod:
      type: array
      items:
        type: object
        description: A single template format focused render method where the content/media type decision becomes secondary (and is expressed separately).See https://github.com/w3c-ccg/vc-render-method/issues/9
        properties:
          name:
            type: string
            description: Human facing display name for selection
          mediaQuery:
            type: string
            description: Media query as defined in https://www.w3.org/TR/mediaqueries-4/
          template:
            type: string
            description: An inline template field for use cases where remote retrieval of a render method is suboptimal
          url:
            type: string
            format: uri
            description: URL for remotely hosted template
          mediaType:
            type: string
            description: media type of the rendered output (eg text/html)
          digestMultibase:
            type: string
            description: Used for resource integrity and/or validation of the inline `template`
      description: Human rendering information for this credential. An array of render methods (eg RenderTemplate2024) that may be used to display the credential.
      x-ngsi:
        type: Property
    issuingSoftware:
      type: object
      required:
      - id
      - name
      - version
      - vendor
      description: Optional metadata identifying the software product (and its vendor) that issued this credential. Useful for vendor traceability and conformity testing. Issuers MAY omit this property.
      x-ngsi:
        type: Property
      properties:
        id:
          type: string
          format: uri
          description: 'A resolvable identifier for the specific version of the software product that issued this credential. Example: https://example.com/.well-known/untp/software/yourproduct/2026.04.1.'
        name:
          type: string
          description: 'The name of the software product that issued this credential. Example: Your Product Name.'
        version:
          type: string
          description: 'The version of the software product that issued this credential. Example: 2026.04.1.'
        vendor:
          type: object
          required:
          - id
          - name
          description: The vendor of the software product that issued this credential.
          properties:
            id:
              type: string
              format: uri
              description: 'The decentralised identifier (DID) or other resolvable identifier of the software vendor. Example: did:web:example.com.'
            name:
              type: string
              description: 'The name of the software vendor. Example: Your Vendor Name.'
    product:
      type: string
      format: uri
      description: The product that is the subject of this digital product passport. Links to a Product entity. Replaces the source schema's inline `credentialSubject` ($ref to the Product definition) with a Relationship to a separately-addressable Product entity, per this candidate's two-entity architecture -- see standard-metadata.yaml.
      x-ngsi:
        type: Relationship
  type: object
  description: https://vocabulary.uncefact.org/untp/DigitalProductPassport . A digital Product Passport (DPP) credential. A W3C Verifiable Credential (VCDM 2.0) envelope whose credentialSubject is a Product (https://untp.unece.org/docs/specification/DigitalProductPassport/). In this candidate, the envelope (issuer, validity, credential status, render/issuing-software metadata) is kept as its own entity with a `product` Relationship to a separately-addressable Product entity, rather than inlining the full Product schema -- see standard-metadata.yaml.
  required:
  - id
  - type
  - vcContext
  - issuer
  - validFrom
  - name
  - product
  x-version: 0.0.1
  x-model-tags: UNTP,DigitalProductPassport,VerifiableCredential
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/untp-v0.8.0/models/DigitalProductPassport/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/untp-v0.8.0
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### DigitalProductPassport NGSI-v2 key-values Example

Here is an example of a DigitalProductPassport in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "https://credentials.sample-battery.example.com/dpp/bat-75kwh-2025",
  "type": "DigitalProductPassport",
  "dateCreated": "2025-03-01T00:00:00Z",
  "dateModified": "2025-03-01T00:00:00Z",
  "source": "https://opensource.unicc.org/un/unece/uncefact/spec-untp (artefacts/samples/v0.8.0/dpp/DigitalProductPassport_battery_instance.json)",
  "dataProvider": "UNTP sample data (illustrative)",
  "vcContext": [
    "https://www.w3.org/ns/credentials/v2",
    "https://vocabulary.uncefact.org/untp/0.8.0/context/"
  ],
  "issuer": {
    "id": "did:web:sample-battery.example.com",
    "name": "Sample Battery Mfg GmbH",
    "issuerAlsoKnownAs": [
      {
        "id": "https://sample-register.example.com/companies/BAT-001",
        "name": "Sample Battery Mfg GmbH",
        "registeredId": "BAT-001",
        "idScheme": {
          "id": "https://sample-register.example.com",
          "name": "Sample Commercial Register"
        }
      }
    ]
  },
  "validFrom": "2025-03-01T00:00:00Z",
  "validUntil": "2035-03-01T00:00:00Z",
  "name": "Digital Product Passport \u2014 75 kWh Li-ion Battery Pack",
  "issuingSoftware": {
    "id": "https://sample-software-vendor.example.com/.well-known/untp/software/passport-builder/2026.04.1",
    "name": "Sample Passport Builder",
    "version": "2026.04.1",
    "vendor": {
      "id": "did:web:sample-software-vendor.example.com",
      "name": "Sample Software Vendor Inc"
    }
  },
  "product": "https://id.sample-battery.example.com/product/bat-75kwh-2025"
}
```

</details>

#### DigitalProductPassport NGSI-v2 normalized Example

Here is an example of a DigitalProductPassport in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "https://credentials.sample-battery.example.com/dpp/bat-75kwh-2025",
  "type": "DigitalProductPassport",
  "dateCreated": {
    "type": "DateTime",
    "value": "2025-03-01T00:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2025-03-01T00:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://opensource.unicc.org/un/unece/uncefact/spec-untp (artefacts/samples/v0.8.0/dpp/DigitalProductPassport_battery_instance.json)"
  },
  "dataProvider": {
    "type": "Text",
    "value": "UNTP sample data (illustrative)"
  },
  "vcContext": {
    "type": "URL",
    "value": [
      "https://www.w3.org/ns/credentials/v2",
      "https://vocabulary.uncefact.org/untp/0.8.0/context/"
    ]
  },
  "issuer": {
    "type": "StructuredValue",
    "value": {
      "id": "did:web:sample-battery.example.com",
      "name": "Sample Battery Mfg GmbH",
      "issuerAlsoKnownAs": [
        {
          "id": "https://sample-register.example.com/companies/BAT-001",
          "name": "Sample Battery Mfg GmbH",
          "registeredId": "BAT-001",
          "idScheme": {
            "id": "https://sample-register.example.com",
            "name": "Sample Commercial Register"
          }
        }
      ]
    }
  },
  "validFrom": {
    "type": "DateTime",
    "value": "2025-03-01T00:00:00Z"
  },
  "validUntil": {
    "type": "DateTime",
    "value": "2035-03-01T00:00:00Z"
  },
  "name": {
    "type": "Text",
    "value": "Digital Product Passport — 75 kWh Li-ion Battery Pack"
  },
  "issuingSoftware": {
    "type": "StructuredValue",
    "value": {
      "id": "https://sample-software-vendor.example.com/.well-known/untp/software/passport-builder/2026.04.1",
      "name": "Sample Passport Builder",
      "version": "2026.04.1",
      "vendor": {
        "id": "did:web:sample-software-vendor.example.com",
        "name": "Sample Software Vendor Inc"
      }
    }
  },
  "product": {
    "type": "URL",
    "value": "https://id.sample-battery.example.com/product/bat-75kwh-2025"
  }
}
```

</details>

#### DigitalProductPassport NGSI-LD key-values Example

Here is an example of a DigitalProductPassport in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "https://credentials.sample-battery.example.com/dpp/bat-75kwh-2025",
  "type": "DigitalProductPassport",
  "dateCreated": "2025-03-01T00:00:00Z",
  "dateModified": "2025-03-01T00:00:00Z",
  "source": "https://opensource.unicc.org/un/unece/uncefact/spec-untp (artefacts/samples/v0.8.0/dpp/DigitalProductPassport_battery_instance.json)",
  "dataProvider": "UNTP sample data (illustrative)",
  "vcContext": [
    "https://www.w3.org/ns/credentials/v2",
    "https://vocabulary.uncefact.org/untp/0.8.0/context/"
  ],
  "issuer": {
    "id": "did:web:sample-battery.example.com",
    "name": "Sample Battery Mfg GmbH",
    "issuerAlsoKnownAs": [
      {
        "id": "https://sample-register.example.com/companies/BAT-001",
        "name": "Sample Battery Mfg GmbH",
        "registeredId": "BAT-001",
        "idScheme": {
          "id": "https://sample-register.example.com",
          "name": "Sample Commercial Register"
        }
      }
    ]
  },
  "validFrom": "2025-03-01T00:00:00Z",
  "validUntil": "2035-03-01T00:00:00Z",
  "name": "Digital Product Passport — 75 kWh Li-ion Battery Pack",
  "issuingSoftware": {
    "id": "https://sample-software-vendor.example.com/.well-known/untp/software/passport-builder/2026.04.1",
    "name": "Sample Passport Builder",
    "version": "2026.04.1",
    "vendor": {
      "id": "did:web:sample-software-vendor.example.com",
      "name": "Sample Software Vendor Inc"
    }
  },
  "product": "https://id.sample-battery.example.com/product/bat-75kwh-2025",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/untp-v0.8.0/models/DigitalProductPassport/context.jsonld"
  ]
}
```

</details>

#### DigitalProductPassport NGSI-LD normalized Example

Here is an example of a DigitalProductPassport in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "https://credentials.sample-battery.example.com/dpp/bat-75kwh-2025",
  "type": "DigitalProductPassport",
  "dateCreated": {
    "type": "Property",
    "value": "2025-03-01T00:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2025-03-01T00:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://opensource.unicc.org/un/unece/uncefact/spec-untp (artefacts/samples/v0.8.0/dpp/DigitalProductPassport_battery_instance.json)"
  },
  "dataProvider": {
    "type": "Property",
    "value": "UNTP sample data (illustrative)"
  },
  "vcContext": {
    "type": "Relationship",
    "object": [
      "https://www.w3.org/ns/credentials/v2",
      "https://vocabulary.uncefact.org/untp/0.8.0/context/"
    ]
  },
  "issuer": {
    "type": "Property",
    "value": {
      "id": "did:web:sample-battery.example.com",
      "name": "Sample Battery Mfg GmbH",
      "issuerAlsoKnownAs": [
        {
          "id": "https://sample-register.example.com/companies/BAT-001",
          "name": "Sample Battery Mfg GmbH",
          "registeredId": "BAT-001",
          "idScheme": {
            "id": "https://sample-register.example.com",
            "name": "Sample Commercial Register"
          }
        }
      ]
    }
  },
  "validFrom": {
    "type": "Property",
    "value": "2025-03-01T00:00:00Z"
  },
  "validUntil": {
    "type": "Property",
    "value": "2035-03-01T00:00:00Z"
  },
  "name": {
    "type": "Property",
    "value": "Digital Product Passport — 75 kWh Li-ion Battery Pack"
  },
  "issuingSoftware": {
    "type": "Property",
    "value": {
      "id": "https://sample-software-vendor.example.com/.well-known/untp/software/passport-builder/2026.04.1",
      "name": "Sample Passport Builder",
      "version": "2026.04.1",
      "vendor": {
        "id": "did:web:sample-software-vendor.example.com",
        "name": "Sample Software Vendor Inc"
      }
    }
  },
  "product": {
    "type": "Relationship",
    "object": "https://id.sample-battery.example.com/product/bat-75kwh-2025"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/untp-v0.8.0/models/DigitalProductPassport/context.jsonld"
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

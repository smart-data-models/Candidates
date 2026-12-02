<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DigitalServiceOffering
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/DigitalServiceOffering. The virtual base class for any kind of digital service (for inheritance, not for instantiation). Subclass of GaiaXEntity per the Gaia-X ontology; inherited properties are documented on the GaiaXEntity model and not repeated here. Included here per the full-ontology translation scope even though the source ontology marks it as a base class not meant for direct instantiation.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DigitalServiceOffering'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `digitalServiceOfferingName[string]`: A human readable name of the service offering.
- `digitalServiceOfferingShortDescription[string]`: A short textual description (not contractual).
- `digitalServiceOfferingProvider[uri]`: A resolvable link to the Gaia-X Credential of the participant providing the service. Links to a LegalPerson entity.
- `digitalServiceOfferingIdentifier[string]`: A unique UUID identifier for the service offering.
- `keyword[array]`: Keywords that describe/tag the service.
- `digitalServiceOfferingLaunchDate[string]`: Date and time when the service offering can be instantiated (xsd:string in the source ontology).
- `digitalServiceOfferingEndDate[string]`: Date and time when the service instances will be stopped (xsd:string in the source ontology).
- `digitalServiceOfferingTermsAndConditions[uri]`: The terms and conditions that apply to the provider (SLA, ...). Links to a ServiceTermsAndConditions entity.
- `digitalServiceUsageTermsAndConditions[uri]`: The terms and conditions that apply to the consumer. Links to a UsageTermsAndConditions entity.
- `digitalServiceUsageDataPolicy[uri]`: Defines how the supplier can use the data related to customer usage. Links to a TermsAndConditions entity.
- `digitalServiceLegalDocuments[array]`: A list of legal documents governing the service offering delivery. Links to one or more LegalDocument entities.
- `digitalServiceOfferingContactInformation[uri]`: The contact information where prospects/customers can reach the provider. Links to a ContactInformation entity.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `digitalServiceLegalDocuments`
- `digitalServiceOfferingIdentifier`
- `digitalServiceOfferingLaunchDate`
- `digitalServiceOfferingName`
- `digitalServiceOfferingProvider`
- `digitalServiceOfferingShortDescription`
- `digitalServiceOfferingTermsAndConditions`
- `digitalServiceUsageDataPolicy`
- `digitalServiceUsageTermsAndConditions`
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
DigitalServiceOffering:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - DigitalServiceOffering
      description: NGSI-LD Entity type. It must be equal to 'DigitalServiceOffering'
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
    digitalServiceOfferingName:
      type: string
      description: A human readable name of the service offering.
      x-ngsi:
        type: Property
    digitalServiceOfferingShortDescription:
      type: string
      description: A short textual description (not contractual).
      x-ngsi:
        type: Property
    digitalServiceOfferingProvider:
      type: string
      format: uri
      description: A resolvable link to the Gaia-X Credential of the participant providing the service. Links to a LegalPerson entity.
      x-ngsi:
        type: Relationship
    digitalServiceOfferingIdentifier:
      type: string
      description: A unique UUID identifier for the service offering.
      x-ngsi:
        type: Property
    keyword:
      type: array
      items:
        type: string
      description: Keywords that describe/tag the service.
      x-ngsi:
        type: Property
    digitalServiceOfferingLaunchDate:
      type: string
      description: Date and time when the service offering can be instantiated (xsd:string in the source ontology).
      x-ngsi:
        type: Property
    digitalServiceOfferingEndDate:
      type: string
      description: Date and time when the service instances will be stopped (xsd:string in the source ontology).
      x-ngsi:
        type: Property
    digitalServiceOfferingTermsAndConditions:
      type: string
      format: uri
      description: The terms and conditions that apply to the provider (SLA, ...). Links to a ServiceTermsAndConditions entity.
      x-ngsi:
        type: Relationship
    digitalServiceUsageTermsAndConditions:
      type: string
      format: uri
      description: The terms and conditions that apply to the consumer. Links to a UsageTermsAndConditions entity.
      x-ngsi:
        type: Relationship
    digitalServiceUsageDataPolicy:
      type: string
      format: uri
      description: Defines how the supplier can use the data related to customer usage. Links to a TermsAndConditions entity.
      x-ngsi:
        type: Relationship
    digitalServiceLegalDocuments:
      type: array
      items:
        type: string
        format: uri
      description: A list of legal documents governing the service offering delivery. Links to one or more LegalDocument entities.
      x-ngsi:
        type: Relationship
    digitalServiceOfferingContactInformation:
      type: string
      format: uri
      description: The contact information where prospects/customers can reach the provider. Links to a ContactInformation entity.
      x-ngsi:
        type: Relationship
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/DigitalServiceOffering. The virtual base class for any kind of digital service (for inheritance, not for instantiation). Subclass of GaiaXEntity per the Gaia-X ontology; inherited properties are documented on the GaiaXEntity model and not repeated here. Included here per the full-ontology translation scope even though the source ontology marks it as a base class not meant for direct instantiation.
  required:
  - id
  - type
  - digitalServiceOfferingName
  - digitalServiceOfferingShortDescription
  - digitalServiceOfferingProvider
  - digitalServiceOfferingIdentifier
  - digitalServiceOfferingLaunchDate
  - digitalServiceOfferingTermsAndConditions
  - digitalServiceUsageTermsAndConditions
  - digitalServiceUsageDataPolicy
  - digitalServiceLegalDocuments
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,ServiceOffering
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DigitalServiceOffering/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### DigitalServiceOffering NGSI-v2 key-values Example

Here is an example of a DigitalServiceOffering in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DigitalServiceOffering:001",
  "type": "DigitalServiceOffering",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/DigitalServiceOffering/",
  "dataProvider": "Gaia-X AISBL",
  "digitalServiceOfferingName": "Elastic Object Storage",
  "digitalServiceOfferingShortDescription": "S3-compatible object storage service with configurable redundancy.",
  "digitalServiceOfferingProvider": "urn:ngsi-ld:LegalPerson:001",
  "digitalServiceOfferingIdentifier": "8f14e45f-ceea-467e-9b1a-1b3e8c4a2f10",
  "keyword": [
    "storage",
    "object-storage",
    "s3"
  ],
  "digitalServiceOfferingLaunchDate": "2026-01-15T00:00:00Z",
  "digitalServiceOfferingEndDate": "2030-01-15T00:00:00Z",
  "digitalServiceOfferingTermsAndConditions": "urn:ngsi-ld:ServiceTermsAndConditions:001",
  "digitalServiceUsageTermsAndConditions": "urn:ngsi-ld:UsageTermsAndConditions:001",
  "digitalServiceUsageDataPolicy": "urn:ngsi-ld:TermsAndConditions:001",
  "digitalServiceLegalDocuments": [
    "urn:ngsi-ld:LegalDocument:001"
  ],
  "digitalServiceOfferingContactInformation": "urn:ngsi-ld:ContactInformation:001"
}
```

</details>

#### DigitalServiceOffering NGSI-v2 normalized Example

Here is an example of a DigitalServiceOffering in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DigitalServiceOffering:001",
  "type": "DigitalServiceOffering",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-08-20T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-08-20T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/DigitalServiceOffering/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "digitalServiceOfferingName": {
    "type": "Text",
    "value": "Elastic Object Storage"
  },
  "digitalServiceOfferingShortDescription": {
    "type": "Text",
    "value": "S3-compatible object storage service with configurable redundancy."
  },
  "digitalServiceOfferingProvider": {
    "type": "URL",
    "value": "urn:ngsi-ld:LegalPerson:001"
  },
  "digitalServiceOfferingIdentifier": {
    "type": "Text",
    "value": "8f14e45f-ceea-467e-9b1a-1b3e8c4a2f10"
  },
  "keyword": {
    "type": "StructuredValue",
    "value": [
      "storage",
      "object-storage",
      "s3"
    ]
  },
  "digitalServiceOfferingLaunchDate": {
    "type": "Text",
    "value": "2026-01-15T00:00:00Z"
  },
  "digitalServiceOfferingEndDate": {
    "type": "Text",
    "value": "2030-01-15T00:00:00Z"
  },
  "digitalServiceOfferingTermsAndConditions": {
    "type": "URL",
    "value": "urn:ngsi-ld:ServiceTermsAndConditions:001"
  },
  "digitalServiceUsageTermsAndConditions": {
    "type": "URL",
    "value": "urn:ngsi-ld:UsageTermsAndConditions:001"
  },
  "digitalServiceUsageDataPolicy": {
    "type": "URL",
    "value": "urn:ngsi-ld:TermsAndConditions:001"
  },
  "digitalServiceLegalDocuments": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:LegalDocument:001"
    ]
  },
  "digitalServiceOfferingContactInformation": {
    "type": "URL",
    "value": "urn:ngsi-ld:ContactInformation:001"
  }
}
```

</details>

#### DigitalServiceOffering NGSI-LD key-values Example

Here is an example of a DigitalServiceOffering in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DigitalServiceOffering:001",
  "type": "DigitalServiceOffering",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/DigitalServiceOffering/",
  "dataProvider": "Gaia-X AISBL",
  "digitalServiceOfferingName": "Elastic Object Storage",
  "digitalServiceOfferingShortDescription": "S3-compatible object storage service with configurable redundancy.",
  "digitalServiceOfferingProvider": "urn:ngsi-ld:LegalPerson:001",
  "digitalServiceOfferingIdentifier": "8f14e45f-ceea-467e-9b1a-1b3e8c4a2f10",
  "keyword": [
    "storage",
    "object-storage",
    "s3"
  ],
  "digitalServiceOfferingLaunchDate": "2026-01-15T00:00:00Z",
  "digitalServiceOfferingEndDate": "2030-01-15T00:00:00Z",
  "digitalServiceOfferingTermsAndConditions": "urn:ngsi-ld:ServiceTermsAndConditions:001",
  "digitalServiceUsageTermsAndConditions": "urn:ngsi-ld:UsageTermsAndConditions:001",
  "digitalServiceUsageDataPolicy": "urn:ngsi-ld:TermsAndConditions:001",
  "digitalServiceLegalDocuments": [
    "urn:ngsi-ld:LegalDocument:001"
  ],
  "digitalServiceOfferingContactInformation": "urn:ngsi-ld:ContactInformation:001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DigitalServiceOffering/context.jsonld"
  ]
}
```

</details>

#### DigitalServiceOffering NGSI-LD normalized Example

Here is an example of a DigitalServiceOffering in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DigitalServiceOffering:001",
  "type": "DigitalServiceOffering",
  "dateCreated": {
    "type": "Property",
    "value": "2026-08-20T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-08-20T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/DigitalServiceOffering/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "digitalServiceOfferingName": {
    "type": "Property",
    "value": "Elastic Object Storage"
  },
  "digitalServiceOfferingShortDescription": {
    "type": "Property",
    "value": "S3-compatible object storage service with configurable redundancy."
  },
  "digitalServiceOfferingProvider": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LegalPerson:001"
  },
  "digitalServiceOfferingIdentifier": {
    "type": "Property",
    "value": "8f14e45f-ceea-467e-9b1a-1b3e8c4a2f10"
  },
  "keyword": {
    "type": "Property",
    "value": [
      "storage",
      "object-storage",
      "s3"
    ]
  },
  "digitalServiceOfferingLaunchDate": {
    "type": "Property",
    "value": "2026-01-15T00:00:00Z"
  },
  "digitalServiceOfferingEndDate": {
    "type": "Property",
    "value": "2030-01-15T00:00:00Z"
  },
  "digitalServiceOfferingTermsAndConditions": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ServiceTermsAndConditions:001"
  },
  "digitalServiceUsageTermsAndConditions": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:UsageTermsAndConditions:001"
  },
  "digitalServiceUsageDataPolicy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TermsAndConditions:001"
  },
  "digitalServiceLegalDocuments": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:LegalDocument:001"
    ]
  },
  "digitalServiceOfferingContactInformation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ContactInformation:001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/DigitalServiceOffering/context.jsonld"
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

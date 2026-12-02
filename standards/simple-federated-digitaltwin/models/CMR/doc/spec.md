<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CMR
===========
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-digitaltwin)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The CMR consignment note ('carta de porte'), a document used for the regulation of road freight transport and adopted by most European states as an international agreement regulating legal issues in road freight transportation (simple-dt:CMR, SIMPLE extension to the FEDeRATED DigitalTwin ontology, subclass of Document).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CMR'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: DigitalTwin:name (inherited from LogisticsObject). Human-readable label for this document.
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `UUID[string]`: DigitalTwin:UUID (inherited from LogisticsObject). Unique identifier of this document as a logistics object, distinct from the NGSI-LD entity id.
- `country[string]`: DigitalTwin:country (inherited from LogisticsObject). Country associated with this document (e.g. country of issuance).
- `documentID[string]`: DigitalTwin:documentID (inherited from Document). Identifier of this CMR document.
- `documentVersion[string]`: DigitalTwin:documentVersion (inherited from Document). Version of this CMR document.
- `hasDocumentType[string]`: DigitalTwin:hasDocumentType (inherited from Document). The type of this document.
- `hasMRN_Number[string]`: DigitalTwin:hasMRN_Number (inherited from Document). Movement Reference Number associated with this document.
- `hasExternalIdentifier[array]`: DigitalTwin:hasExternalIdentifier (inherited from LogisticsObject). External identifier(s) of this document in other systems. Range: DigitalTwin:ExternalIdentifier (out of scope of this candidate).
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
CMR:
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
      - CMR
      description: NGSI-LD Entity type. It must be equal to 'CMR'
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
    name:
      type: string
      description: DigitalTwin:name (inherited from LogisticsObject). Human-readable label for this document.
      x-ngsi:
        type: Property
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
    UUID:
      type: string
      description: DigitalTwin:UUID (inherited from LogisticsObject). Unique identifier of this document as a logistics object, distinct from the NGSI-LD entity id.
      x-ngsi:
        type: Property
    country:
      type: string
      description: DigitalTwin:country (inherited from LogisticsObject). Country associated with this document (e.g. country of issuance).
      x-ngsi:
        type: Property
    documentID:
      type: string
      description: DigitalTwin:documentID (inherited from Document). Identifier of this CMR document.
      x-ngsi:
        type: Property
    documentVersion:
      type: string
      description: DigitalTwin:documentVersion (inherited from Document). Version of this CMR document.
      x-ngsi:
        type: Property
    hasDocumentType:
      type: string
      description: DigitalTwin:hasDocumentType (inherited from Document). The type of this document.
      x-ngsi:
        type: Property
    hasMRN_Number:
      type: string
      description: DigitalTwin:hasMRN_Number (inherited from Document). Movement Reference Number associated with this document.
      x-ngsi:
        type: Property
    hasExternalIdentifier:
      type: array
      items:
        type: string
        format: uri
      description: 'DigitalTwin:hasExternalIdentifier (inherited from LogisticsObject). External identifier(s) of this document in other systems. Range: DigitalTwin:ExternalIdentifier (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
  type: object
  description: The CMR consignment note ('carta de porte'), a document used for the regulation of road freight transport and adopted by most European states as an international agreement regulating legal issues in road freight transportation (simple-dt:CMR, SIMPLE extension to the FEDeRATED DigitalTwin ontology, subclass of Document).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: FEDeRATED,SIMPLE,Logistics,DigitalTwin
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-digitaltwin/models/CMR/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-digitaltwin
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### CMR NGSI-v2 key-values Example

Here is an example of a CMR in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CMR:cmr-2026-004471",
  "type": "CMR",
  "name": "CMR consignment note 2026-004471",
  "dateCreated": "2026-08-30T09:30:00Z",
  "UUID": "b7f1e2c4-9a3d-4e5f-8b6c-2d1a0f3e4c5b",
  "country": "ES",
  "documentID": "CMR-2026-004471",
  "documentVersion": "1",
  "hasDocumentType": "CMR",
  "hasMRN_Number": "26ES0012340987AB1",
  "hasExternalIdentifier": [
    "urn:ngsi-ld:ExternalIdentifier:eid-004471-01"
  ]
}
```

</details>

#### CMR NGSI-v2 normalized Example

Here is an example of a CMR in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CMR:cmr-2026-004471",
  "type": "CMR",
  "name": {
    "type": "Text",
    "value": "CMR consignment note 2026-004471"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-08-30T09:30:00Z"
  },
  "UUID": {
    "type": "Text",
    "value": "b7f1e2c4-9a3d-4e5f-8b6c-2d1a0f3e4c5b"
  },
  "country": {
    "type": "Text",
    "value": "ES"
  },
  "documentID": {
    "type": "Text",
    "value": "CMR-2026-004471"
  },
  "documentVersion": {
    "type": "Text",
    "value": "1"
  },
  "hasDocumentType": {
    "type": "Text",
    "value": "CMR"
  },
  "hasMRN_Number": {
    "type": "Text",
    "value": "26ES0012340987AB1"
  },
  "hasExternalIdentifier": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ExternalIdentifier:eid-004471-01"
    ]
  }
}
```

</details>

#### CMR NGSI-LD key-values Example

Here is an example of a CMR in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CMR:cmr-2026-004471",
  "type": "CMR",
  "name": "CMR consignment note 2026-004471",
  "dateCreated": "2026-08-30T09:30:00Z",
  "UUID": "b7f1e2c4-9a3d-4e5f-8b6c-2d1a0f3e4c5b",
  "country": "ES",
  "documentID": "CMR-2026-004471",
  "documentVersion": "1",
  "hasDocumentType": "CMR",
  "hasMRN_Number": "26ES0012340987AB1",
  "hasExternalIdentifier": [
    "urn:ngsi-ld:ExternalIdentifier:eid-004471-01"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-digitaltwin/models/CMR/context.jsonld"
  ]
}
```

</details>

#### CMR NGSI-LD normalized Example

Here is an example of a CMR in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CMR:cmr-2026-004471",
  "type": "CMR",
  "name": {
    "type": "Property",
    "value": "CMR consignment note 2026-004471"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-08-30T09:30:00Z"
  },
  "UUID": {
    "type": "Property",
    "value": "b7f1e2c4-9a3d-4e5f-8b6c-2d1a0f3e4c5b"
  },
  "country": {
    "type": "Property",
    "value": "ES"
  },
  "documentID": {
    "type": "Property",
    "value": "CMR-2026-004471"
  },
  "documentVersion": {
    "type": "Property",
    "value": "1"
  },
  "hasDocumentType": {
    "type": "Property",
    "value": "CMR"
  },
  "hasMRN_Number": {
    "type": "Property",
    "value": "26ES0012340987AB1"
  },
  "hasExternalIdentifier": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ExternalIdentifier:eid-004471-01"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-digitaltwin/models/CMR/context.jsonld"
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

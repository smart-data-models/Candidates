<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CertificationLevelDocument
==================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-eradis)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Certification Level Document (era:CertificationLevelDocument's own definition, verbatim, in the source ontology): Certification Level Document, as issued by a NoBo in the process of its certification/verification activities [RFU-STR-001]. The class can be reused as well for DeBo and AsBo certificates. Inherits attributes from era:EvidenceDocument (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CertificationLevelDocument'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `resultAnnex[string]`: Annex of the assessment/audit result
- `resultReport[string]`: Report about the assessment/audit result (either NoBo File or NoBo Conformity Assessment Report, with identifier, revision, date)
- `resultStatement[string]`: Statement about the assessment/audit result
- `sequenceStatement[string]`: Statement about the superceded CLD
- `state[uri]`: Denoting the state of the certificate/declaration. Can be in one of the following: Amended, New, Suspended, Withdrawn. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'States for Evidence Document & Permissions' SKOS concept scheme (http://data.europa.eu/949/concepts/evidence-document-states/DocStates), 15 concepts, enumerated below from era-skos.
- `validityStatement[string]`: Statement about the validity of the CLD
- `checkedCompliance[uri]`: The Compliance checks having been documented by the Appropriate Body in the EvidenceDocument. Target type (Compliance) is not published as its own SDM model yet.
- `closes[uri]`: within the accredited competencies of the issuer of the EvidenceDocument, confirms that the evidence shown in the context of the Requirement was (not, partially or fully) fulfilled, where needed in presence of a Restriction. Target type (Requirement) is not published as its own SDM model yet.
- `documentCase[uri]`: as an Evidence Document, documenting/supporting the Case specifically Target type (Case) is not published as its own SDM model yet.
- `documentRequest[uri]`: as an Evidence Document, documenting/supporting the Request as a whole Target type (Request) is not published as its own SDM model yet.
- `documentScope[uri]`: as an Evidence Document, documenting/supporting the Scope explicitly Target type (Scope) is not published as its own SDM model yet.
- `documentStatus[uri]`: the status of the Evidence Document, from a controlled Vocabulary, expressing how it evolves from being drafted to being valid and eventually possibly revoked/withdrawn. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `valid[uri]`: valid during a certain time Target type (Interval) is not published as its own SDM model yet.
- `versionNumber[integer]`: An integer representing any sequence number of a version of an EvidenceDocument. Subsequent EvidenceDocuments SHOULD use `dcterms:isReplacedBy` and `dcterms:replaces` to indicate their relation.
- `withRestriction[uri]`: when taken into account in the final act to be permitted, can be accepted if the conditions of the Restriction are fully answered to Target type (Restriction) is not published as its own SDM model yet.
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
CertificationLevelDocument:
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
      - CertificationLevelDocument
      description: NGSI-LD Entity type. It must be equal to 'CertificationLevelDocument'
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
    resultAnnex:
      type: string
      description: Annex of the assessment/audit result
      x-ngsi:
        type: Property
    resultReport:
      type: string
      description: Report about the assessment/audit result (either NoBo File or NoBo Conformity Assessment Report, with identifier, revision, date)
      x-ngsi:
        type: Property
    resultStatement:
      type: string
      description: Statement about the assessment/audit result
      x-ngsi:
        type: Property
    sequenceStatement:
      type: string
      description: Statement about the superceded CLD
      x-ngsi:
        type: Property
    state:
      type: string
      format: uri
      description: 'Denoting the state of the certificate/declaration. Can be in one of the following: Amended, New, Suspended, Withdrawn. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''States for Evidence Document & Permissions'' SKOS concept scheme (http://data.europa.eu/949/concepts/evidence-document-states/DocStates), 15 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/evidence-document-states/amended
      - http://data.europa.eu/949/concepts/evidence-document-states/draft
      - http://data.europa.eu/949/concepts/evidence-document-states/expired
      - http://data.europa.eu/949/concepts/evidence-document-states/inForce
      - http://data.europa.eu/949/concepts/evidence-document-states/invalid
      - http://data.europa.eu/949/concepts/evidence-document-states/new
      - http://data.europa.eu/949/concepts/evidence-document-states/rejected
      - http://data.europa.eu/949/concepts/evidence-document-states/renewed
      - http://data.europa.eu/949/concepts/evidence-document-states/revocationRequested
      - http://data.europa.eu/949/concepts/evidence-document-states/revoked
      - http://data.europa.eu/949/concepts/evidence-document-states/submitted
      - http://data.europa.eu/949/concepts/evidence-document-states/suspended
      - http://data.europa.eu/949/concepts/evidence-document-states/updated
      - http://data.europa.eu/949/concepts/evidence-document-states/valid
      - http://data.europa.eu/949/concepts/evidence-document-states/withdrawn
    validityStatement:
      type: string
      description: Statement about the validity of the CLD
      x-ngsi:
        type: Property
    checkedCompliance:
      type: string
      format: uri
      description: The Compliance checks having been documented by the Appropriate Body in the EvidenceDocument. Target type (Compliance) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    closes:
      type: string
      format: uri
      description: within the accredited competencies of the issuer of the EvidenceDocument, confirms that the evidence shown in the context of the Requirement was (not, partially or fully) fulfilled, where needed in presence of a Restriction. Target type (Requirement) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    documentCase:
      type: string
      format: uri
      description: as an Evidence Document, documenting/supporting the Case specifically Target type (Case) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    documentRequest:
      type: string
      format: uri
      description: as an Evidence Document, documenting/supporting the Request as a whole Target type (Request) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    documentScope:
      type: string
      format: uri
      description: as an Evidence Document, documenting/supporting the Scope explicitly Target type (Scope) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    documentStatus:
      type: string
      format: uri
      description: 'the status of the Evidence Document, from a controlled Vocabulary, expressing how it evolves from being drafted to being valid and eventually possibly revoked/withdrawn. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    valid:
      type: string
      format: uri
      description: valid during a certain time Target type (Interval) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    versionNumber:
      type: integer
      description: An integer representing any sequence number of a version of an EvidenceDocument. Subsequent EvidenceDocuments SHOULD use `dcterms:isReplacedBy` and `dcterms:replaces` to indicate their relation.
      x-ngsi:
        type: Property
    withRestriction:
      type: string
      format: uri
      description: when taken into account in the final act to be permitted, can be accepted if the conditions of the Restriction are fully answered to Target type (Restriction) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Certification Level Document (era:CertificationLevelDocument''s own definition, verbatim, in the source ontology): Certification Level Document, as issued by a NoBo in the process of its certification/verification activities [RFU-STR-001]. The class can be reused as well for DeBo and AsBo certificates. Inherits attributes from era:EvidenceDocument (inlined here rather than via schema $ref, per this repo''s convention).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,ERADIS,Railway,Certification,Compliance
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eradis/models/CertificationLevelDocument/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-eradis
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### CertificationLevelDocument NGSI-v2 key-values Example

Here is an example of a CertificationLevelDocument in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CertificationLevelDocument:cld1",
  "type": "CertificationLevelDocument",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "resultAnnex": "Annex A - Conformity Assessment Report",
  "resultReport": "NoBo File NB-1234-2026-001",
  "resultStatement": "Fully compliant with the applicable TSI requirements assessed.",
  "sequenceStatement": "Supersedes CLD NB-1234-2023-004.",
  "state": "http://data.europa.eu/949/concepts/evidence-document-states/amended",
  "validityStatement": "Valid until superseded or the underlying authorisation is withdrawn.",
  "checkedCompliance": "urn:ngsi-ld:Compliance:compliance1",
  "closes": "urn:ngsi-ld:Requirement:req-tsi-ccs",
  "documentCase": "urn:ngsi-ld:Case:case1",
  "documentRequest": "urn:ngsi-ld:Request:req1",
  "documentScope": "urn:ngsi-ld:Scope:scope1",
  "documentStatus": "http://data.europa.eu/949/concepts/document-status/1",
  "valid": "urn:ngsi-ld:Interval:interval1",
  "versionNumber": 1,
  "withRestriction": "urn:ngsi-ld:Restriction:restriction1"
}
```

</details>

#### CertificationLevelDocument NGSI-v2 normalized Example

Here is an example of a CertificationLevelDocument in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CertificationLevelDocument:cld1",
  "type": "CertificationLevelDocument",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "European Union Agency for Railways (ERA)"
  },
  "resultAnnex": {
    "type": "Text",
    "value": "Annex A - Conformity Assessment Report"
  },
  "resultReport": {
    "type": "Text",
    "value": "NoBo File NB-1234-2026-001"
  },
  "resultStatement": {
    "type": "Text",
    "value": "Fully compliant with the applicable TSI requirements assessed."
  },
  "sequenceStatement": {
    "type": "Text",
    "value": "Supersedes CLD NB-1234-2023-004."
  },
  "state": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/evidence-document-states/amended"
  },
  "validityStatement": {
    "type": "Text",
    "value": "Valid until superseded or the underlying authorisation is withdrawn."
  },
  "checkedCompliance": {
    "type": "URL",
    "value": "urn:ngsi-ld:Compliance:compliance1"
  },
  "closes": {
    "type": "URL",
    "value": "urn:ngsi-ld:Requirement:req-tsi-ccs"
  },
  "documentCase": {
    "type": "URL",
    "value": "urn:ngsi-ld:Case:case1"
  },
  "documentRequest": {
    "type": "URL",
    "value": "urn:ngsi-ld:Request:req1"
  },
  "documentScope": {
    "type": "URL",
    "value": "urn:ngsi-ld:Scope:scope1"
  },
  "documentStatus": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/document-status/1"
  },
  "valid": {
    "type": "URL",
    "value": "urn:ngsi-ld:Interval:interval1"
  },
  "versionNumber": {
    "type": "Number",
    "value": 1
  },
  "withRestriction": {
    "type": "URL",
    "value": "urn:ngsi-ld:Restriction:restriction1"
  }
}
```

</details>

#### CertificationLevelDocument NGSI-LD key-values Example

Here is an example of a CertificationLevelDocument in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CertificationLevelDocument:cld1",
  "type": "CertificationLevelDocument",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "resultAnnex": "Annex A - Conformity Assessment Report",
  "resultReport": "NoBo File NB-1234-2026-001",
  "resultStatement": "Fully compliant with the applicable TSI requirements assessed.",
  "sequenceStatement": "Supersedes CLD NB-1234-2023-004.",
  "state": "http://data.europa.eu/949/concepts/evidence-document-states/amended",
  "validityStatement": "Valid until superseded or the underlying authorisation is withdrawn.",
  "checkedCompliance": "urn:ngsi-ld:Compliance:compliance1",
  "closes": "urn:ngsi-ld:Requirement:req-tsi-ccs",
  "documentCase": "urn:ngsi-ld:Case:case1",
  "documentRequest": "urn:ngsi-ld:Request:req1",
  "documentScope": "urn:ngsi-ld:Scope:scope1",
  "documentStatus": "http://data.europa.eu/949/concepts/document-status/1",
  "valid": "urn:ngsi-ld:Interval:interval1",
  "versionNumber": 1,
  "withRestriction": "urn:ngsi-ld:Restriction:restriction1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eradis/models/CertificationLevelDocument/context.jsonld"
  ]
}
```

</details>

#### CertificationLevelDocument NGSI-LD normalized Example

Here is an example of a CertificationLevelDocument in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CertificationLevelDocument:cld1",
  "type": "CertificationLevelDocument",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "European Union Agency for Railways (ERA)"
  },
  "resultAnnex": {
    "type": "Property",
    "value": "Annex A - Conformity Assessment Report"
  },
  "resultReport": {
    "type": "Property",
    "value": "NoBo File NB-1234-2026-001"
  },
  "resultStatement": {
    "type": "Property",
    "value": "Fully compliant with the applicable TSI requirements assessed."
  },
  "sequenceStatement": {
    "type": "Property",
    "value": "Supersedes CLD NB-1234-2023-004."
  },
  "state": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/evidence-document-states/amended"
  },
  "validityStatement": {
    "type": "Property",
    "value": "Valid until superseded or the underlying authorisation is withdrawn."
  },
  "checkedCompliance": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Compliance:compliance1"
  },
  "closes": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Requirement:req-tsi-ccs"
  },
  "documentCase": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Case:case1"
  },
  "documentRequest": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Request:req1"
  },
  "documentScope": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Scope:scope1"
  },
  "documentStatus": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/document-status/1"
  },
  "valid": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Interval:interval1"
  },
  "versionNumber": {
    "type": "Property",
    "value": 1
  },
  "withRestriction": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Restriction:restriction1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eradis/models/CertificationLevelDocument/context.jsonld"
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

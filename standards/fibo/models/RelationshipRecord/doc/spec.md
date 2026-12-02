<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: RelationshipRecord
==========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/MIT.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **a record describing relationships between legal entities (FIBO Production 2026Q3 class fibo-be-le-lei:RelationshipRecord, 'relationship record'. Attributes derived from the OWL restrictions on this class and its superclasses cmns-col:Constituent; FIBO property names verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'RelationshipRecord'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `relationshipType[string]`: Not a FIBO term (Smart Data Models addition): the FIBO LEI property this record is about, as a compact IRI: fibo-be-le-lei:isDirectlyConsolidatedBy (GLEIF IS_DIRECTLY_CONSOLIDATED_BY), fibo-be-le-lei:isUltimatelyConsolidatedBy (IS_ULTIMATELY_CONSOLIDATED_BY) or fibo-be-le-lei:isInternationalBranchOf (IS_INTERNATIONAL_BRANCH_OF). Model: [https://smartdatamodels.org/dataModel.FIBO/relationshipType](https://smartdatamodels.org/dataModel.FIBO/relationshipType)
- `hasOwnedEntity[uri]`: indicates a formal organization, including potentially a sole proprietorship, that is owned by a legal person. Points to the child LegalEntity (GLEIF StartNode). Flattened from the EntityOwnership that this record records (cmns-doc:records exactly 1 fibo-be-oac-opty:EntityOwnership); FIBO restriction on fibo-be-oac-opty:EntityOwnership: some (fibo-be-le-fbo:NotForProfitOrganization or fibo-be-le-lp:BusinessEntity or cmns-org:LegalEntity). Model: [https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/hasOwnedEntity](https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/hasOwnedEntity)
- `hasOwningEntity[uri]`: indicates a party that owns a formal organization. Points to the parent LegalEntity (GLEIF EndNode). Flattened from the EntityOwnership that this record records (cmns-doc:records exactly 1 fibo-be-oac-opty:EntityOwnership); FIBO restriction on fibo-be-oac-opty:EntityOwnership: some cmns-org:LegalPerson. Model: [https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/hasOwningEntity](https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/hasOwningEntity)
- `isClassifiedBy[string]`: is systematically grouped based on characteristics by. Values: FIBO individuals of fibo-be-le-lei:RelationshipStatus as compact IRIs: fibo-be-le-lei:RelationshipStatusActive (relationship status - active); fibo-be-le-lei:RelationshipStatusInactive (relationship status - inactive). GLEIF RelationshipStatus (ACTIVE / INACTIVE). Flattened from the EntityOwnership that this record records (cmns-doc:records exactly 1 fibo-be-oac-opty:EntityOwnership); FIBO restriction on fibo-be-oac-opty:EntityOwnership: exactly 1 fibo-be-le-lei:RelationshipStatus. Model: [https://www.omg.org/spec/Commons/Classifiers/isClassifiedBy](https://www.omg.org/spec/Commons/Classifiers/isClassifiedBy)
- `holdsDuring[array]`: indicates a date period during which something is true. GLEIF RelationshipPeriods: the relationship period has no qualifier; accounting and document filing periods carry isQualifiedBy. Flattened from the EntityOwnership that this record records (cmns-doc:records exactly 1 fibo-be-oac-opty:EntityOwnership); FIBO restriction on cmns-pts:Situation: min 0 cmns-dt:DatePeriod. Model: [https://www.omg.org/spec/Commons/PartiesAndSituations/holdsDuring](https://www.omg.org/spec/Commons/PartiesAndSituations/holdsDuring)
- `hasOwnershipPercentage[number]`: the percentage ownership interest in the owned entity owned by owning entity, if known. Flattened from the EntityOwnership that this record records (cmns-doc:records exactly 1 fibo-be-oac-opty:EntityOwnership); FIBO restriction on fibo-be-oac-opty:EntityOwnership: min 0 xsd:decimal. Model: [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasOwnershipPercentage](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasOwnershipPercentage)
- `isQualifiedBy[array]`: indicates a constraint, limitation or refinement on something. Values: FIBO individuals of fibo-be-le-lei:AccountingFramework as compact IRIs: fibo-be-le-lei:GenerallyAcceptedAccountingPrinciples (Generally Accepted Accounting Principles); fibo-be-le-lei:InternationalFinancialReportingStandard (International Financial Reporting Standard); fibo-be-le-lei:OtherAccountingFramework (other accounting framework). GLEIF RelationshipQualifiers (accounting standard). FIBO restriction: fibo-be-le-lei:RelationshipRecord min 0 fibo-be-le-lei:RelationshipQualifier. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/isQualifiedBy](https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/isQualifiedBy)
- `isQuantifiedBy[number]`: indicates that something is limited to or conditional due to some rate or other statistical value. GLEIF RelationshipQuantifiers (e.g. accounting consolidation or ownership percentage). FIBO restriction: fibo-be-le-lei:RelationshipRecord min 0 xsd:decimal. Model: [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/isQuantifiedBy](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/isQuantifiedBy)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasOwnedEntity`
- `hasOwningEntity`
- `id`
- `isClassifiedBy`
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
RelationshipRecord:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - RelationshipRecord
      description: NGSI-LD Entity type. It must be equal to 'RelationshipRecord'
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
    relationshipType:
      type: string
      enum:
      - fibo-be-le-lei:isDirectlyConsolidatedBy
      - fibo-be-le-lei:isUltimatelyConsolidatedBy
      - fibo-be-le-lei:isInternationalBranchOf
      description: 'Not a FIBO term (Smart Data Models addition): the FIBO LEI property this record is about, as a compact IRI: fibo-be-le-lei:isDirectlyConsolidatedBy (GLEIF IS_DIRECTLY_CONSOLIDATED_BY), fibo-be-le-lei:isUltimatelyConsolidatedBy (IS_ULTIMATELY_CONSOLIDATED_BY) or fibo-be-le-lei:isInternationalBranchOf (IS_INTERNATIONAL_BRANCH_OF).'
      x-ngsi:
        type: Property
        model: https://smartdatamodels.org/dataModel.FIBO/relationshipType
    hasOwnedEntity:
      type: string
      format: uri
      description: 'indicates a formal organization, including potentially a sole proprietorship, that is owned by a legal person. Points to the child LegalEntity (GLEIF StartNode). Flattened from the EntityOwnership that this record records (cmns-doc:records exactly 1 fibo-be-oac-opty:EntityOwnership); FIBO restriction on fibo-be-oac-opty:EntityOwnership: some (fibo-be-le-fbo:NotForProfitOrganization or fibo-be-le-lp:BusinessEntity or cmns-org:LegalEntity).'
      x-ngsi:
        type: Relationship
        model: https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/hasOwnedEntity
    hasOwningEntity:
      type: string
      format: uri
      description: 'indicates a party that owns a formal organization. Points to the parent LegalEntity (GLEIF EndNode). Flattened from the EntityOwnership that this record records (cmns-doc:records exactly 1 fibo-be-oac-opty:EntityOwnership); FIBO restriction on fibo-be-oac-opty:EntityOwnership: some cmns-org:LegalPerson.'
      x-ngsi:
        type: Relationship
        model: https://spec.edmcouncil.org/fibo/ontology/BE/OwnershipAndControl/OwnershipParties/hasOwningEntity
    isClassifiedBy:
      type: string
      enum:
      - fibo-be-le-lei:RelationshipStatusActive
      - fibo-be-le-lei:RelationshipStatusInactive
      description: 'is systematically grouped based on characteristics by. Values: FIBO individuals of fibo-be-le-lei:RelationshipStatus as compact IRIs: fibo-be-le-lei:RelationshipStatusActive (relationship status - active); fibo-be-le-lei:RelationshipStatusInactive (relationship status - inactive). GLEIF RelationshipStatus (ACTIVE / INACTIVE). Flattened from the EntityOwnership that this record records (cmns-doc:records exactly 1 fibo-be-oac-opty:EntityOwnership); FIBO restriction on fibo-be-oac-opty:EntityOwnership: exactly 1 fibo-be-le-lei:RelationshipStatus.'
      x-ngsi:
        type: Property
        model: https://www.omg.org/spec/Commons/Classifiers/isClassifiedBy
    holdsDuring:
      type: array
      items:
        type: object
        description: 'OMG Commons cmns-dt:DatePeriod, nested: time span over one or more calendar days. Properties from its restrictions.'
        properties:
          hasStartDate:
            type: string
            format: date
            description: indicates the initial date associated with something
            x-ngsi:
              model: https://www.omg.org/spec/Commons/DatesAndTimes/hasStartDate
          hasEndDate:
            type: string
            format: date
            description: indicates the final or ending date associated with something
            x-ngsi:
              model: https://www.omg.org/spec/Commons/DatesAndTimes/hasEndDate
          isQualifiedBy:
            type: string
            enum:
            - fibo-be-le-lei:AccountingPeriod
            - fibo-be-le-lei:DocumentFilingPeriod
            description: 'indicates a constraint, limitation or refinement on something Here: the period qualifier (fibo-be-le-lei:RelationshipPeriodQualifier): fibo-be-le-lei:AccountingPeriod (accounting period); fibo-be-le-lei:DocumentFilingPeriod (document filing period). Omitted for the relationship period itself.'
            x-ngsi:
              model: https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/isQualifiedBy
      description: 'indicates a date period during which something is true. GLEIF RelationshipPeriods: the relationship period has no qualifier; accounting and document filing periods carry isQualifiedBy. Flattened from the EntityOwnership that this record records (cmns-doc:records exactly 1 fibo-be-oac-opty:EntityOwnership); FIBO restriction on cmns-pts:Situation: min 0 cmns-dt:DatePeriod.'
      x-ngsi:
        type: Property
        model: https://www.omg.org/spec/Commons/PartiesAndSituations/holdsDuring
    hasOwnershipPercentage:
      type: number
      minimum: 0
      maximum: 100
      description: 'the percentage ownership interest in the owned entity owned by owning entity, if known. Flattened from the EntityOwnership that this record records (cmns-doc:records exactly 1 fibo-be-oac-opty:EntityOwnership); FIBO restriction on fibo-be-oac-opty:EntityOwnership: min 0 xsd:decimal.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasOwnershipPercentage
        units: P1
    isQualifiedBy:
      type: array
      items:
        type: string
        enum:
        - fibo-be-le-lei:GenerallyAcceptedAccountingPrinciples
        - fibo-be-le-lei:InternationalFinancialReportingStandard
        - fibo-be-le-lei:OtherAccountingFramework
      description: 'indicates a constraint, limitation or refinement on something. Values: FIBO individuals of fibo-be-le-lei:AccountingFramework as compact IRIs: fibo-be-le-lei:GenerallyAcceptedAccountingPrinciples (Generally Accepted Accounting Principles); fibo-be-le-lei:InternationalFinancialReportingStandard (International Financial Reporting Standard); fibo-be-le-lei:OtherAccountingFramework (other accounting framework). GLEIF RelationshipQualifiers (accounting standard). FIBO restriction: fibo-be-le-lei:RelationshipRecord min 0 fibo-be-le-lei:RelationshipQualifier.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/isQualifiedBy
    isQuantifiedBy:
      type: number
      description: 'indicates that something is limited to or conditional due to some rate or other statistical value. GLEIF RelationshipQuantifiers (e.g. accounting consolidation or ownership percentage). FIBO restriction: fibo-be-le-lei:RelationshipRecord min 0 xsd:decimal.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/isQuantifiedBy
  type: object
  description: a record describing relationships between legal entities (FIBO Production 2026Q3 class fibo-be-le-lei:RelationshipRecord, 'relationship record'. Attributes derived from the OWL restrictions on this class and its superclasses cmns-col:Constituent; FIBO property names verbatim.)
  required:
  - id
  - type
  - hasOwnedEntity
  - hasOwningEntity
  - isClassifiedBy
  x-version: 0.0.1
  x-model-tags: FIBO,EDMCouncil,Finance,LEI,GLEIF,Ownership
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/RelationshipRecord/schema.json
  x-license-url: https://spdx.org/licenses/MIT.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### RelationshipRecord NGSI-v2 key-values Example

Here is an example of a RelationshipRecord in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RelationshipRecord:529900QBVWXMWANH7H45-IS_DIRECTLY_CONSOLIDATED_BY-W38RGI023J3WT1HWRP32",
  "type": "RelationshipRecord",
  "relationshipType": "fibo-be-le-lei:isDirectlyConsolidatedBy",
  "hasOwnedEntity": "urn:ngsi-ld:LegalEntity:529900QBVWXMWANH7H45",
  "hasOwningEntity": "urn:ngsi-ld:LegalEntity:W38RGI023J3WT1HWRP32",
  "isClassifiedBy": "fibo-be-le-lei:RelationshipStatusActive",
  "holdsDuring": [
    {
      "hasStartDate": "2023-10-01",
      "hasEndDate": "2024-09-30",
      "isQualifiedBy": "fibo-be-le-lei:AccountingPeriod"
    },
    {
      "hasStartDate": "2024-01-05"
    },
    {
      "hasStartDate": "2024-12-02",
      "isQualifiedBy": "fibo-be-le-lei:DocumentFilingPeriod"
    }
  ],
  "dateModified": "2026-01-16T11:22:50Z",
  "source": "GLEIF Global LEI Index, Level 2 relationship record 529900QBVWXMWANH7H45 IS_DIRECTLY_CONSOLIDATED_BY W38RGI023J3WT1HWRP32 (Siemens Healthineers AG -> Siemens Aktiengesellschaft), https://api.gleif.org/api/v1/lei-records/529900QBVWXMWANH7H45/direct-parent-relationship, golden copy of 2026-11-13, CC0 1.0. GLEIF period dates are UTC timestamps of local midnight; the dates here are the next calendar day (CET/CEST). Relationship registration: PUBLISHED, fully corroborated (accounts filing). Mapped to FIBO Production 2026Q3 (EDM Council, MIT)."
}
```

</details>

#### RelationshipRecord NGSI-v2 normalized Example

Here is an example of a RelationshipRecord in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RelationshipRecord:529900QBVWXMWANH7H45-IS_DIRECTLY_CONSOLIDATED_BY-W38RGI023J3WT1HWRP32",
  "type": "RelationshipRecord",
  "relationshipType": {
    "type": "Text",
    "value": "fibo-be-le-lei:isDirectlyConsolidatedBy"
  },
  "hasOwnedEntity": {
    "type": "URL",
    "value": "urn:ngsi-ld:LegalEntity:529900QBVWXMWANH7H45"
  },
  "hasOwningEntity": {
    "type": "URL",
    "value": "urn:ngsi-ld:LegalEntity:W38RGI023J3WT1HWRP32"
  },
  "isClassifiedBy": {
    "type": "Text",
    "value": "fibo-be-le-lei:RelationshipStatusActive"
  },
  "holdsDuring": {
    "type": "StructuredValue",
    "value": [
      {
        "hasStartDate": "2023-10-01",
        "hasEndDate": "2024-09-30",
        "isQualifiedBy": "fibo-be-le-lei:AccountingPeriod"
      },
      {
        "hasStartDate": "2024-01-05"
      },
      {
        "hasStartDate": "2024-12-02",
        "isQualifiedBy": "fibo-be-le-lei:DocumentFilingPeriod"
      }
    ]
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-01-16T11:22:50Z"
  },
  "source": {
    "type": "Text",
    "value": "GLEIF Global LEI Index, Level 2 relationship record 529900QBVWXMWANH7H45 IS_DIRECTLY_CONSOLIDATED_BY W38RGI023J3WT1HWRP32 (Siemens Healthineers AG -> Siemens Aktiengesellschaft), https://api.gleif.org/api/v1/lei-records/529900QBVWXMWANH7H45/direct-parent-relationship, golden copy of 2026-11-13, CC0 1.0. GLEIF period dates are UTC timestamps of local midnight; the dates here are the next calendar day (CET/CEST). Relationship registration: PUBLISHED, fully corroborated (accounts filing). Mapped to FIBO Production 2026Q3 (EDM Council, MIT)."
  }
}
```

</details>

#### RelationshipRecord NGSI-LD key-values Example

Here is an example of a RelationshipRecord in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RelationshipRecord:529900QBVWXMWANH7H45-IS_DIRECTLY_CONSOLIDATED_BY-W38RGI023J3WT1HWRP32",
  "type": "RelationshipRecord",
  "relationshipType": "fibo-be-le-lei:isDirectlyConsolidatedBy",
  "hasOwnedEntity": "urn:ngsi-ld:LegalEntity:529900QBVWXMWANH7H45",
  "hasOwningEntity": "urn:ngsi-ld:LegalEntity:W38RGI023J3WT1HWRP32",
  "isClassifiedBy": "fibo-be-le-lei:RelationshipStatusActive",
  "holdsDuring": [
    {
      "hasStartDate": "2023-10-01",
      "hasEndDate": "2024-09-30",
      "isQualifiedBy": "fibo-be-le-lei:AccountingPeriod"
    },
    {
      "hasStartDate": "2024-01-05"
    },
    {
      "hasStartDate": "2024-12-02",
      "isQualifiedBy": "fibo-be-le-lei:DocumentFilingPeriod"
    }
  ],
  "dateModified": "2026-01-16T11:22:50Z",
  "source": "GLEIF Global LEI Index, Level 2 relationship record 529900QBVWXMWANH7H45 IS_DIRECTLY_CONSOLIDATED_BY W38RGI023J3WT1HWRP32 (Siemens Healthineers AG -> Siemens Aktiengesellschaft), https://api.gleif.org/api/v1/lei-records/529900QBVWXMWANH7H45/direct-parent-relationship, golden copy of 2026-11-13, CC0 1.0. GLEIF period dates are UTC timestamps of local midnight; the dates here are the next calendar day (CET/CEST). Relationship registration: PUBLISHED, fully corroborated (accounts filing). Mapped to FIBO Production 2026Q3 (EDM Council, MIT).",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/RelationshipRecord/context.jsonld"
  ]
}
```

</details>

#### RelationshipRecord NGSI-LD normalized Example

Here is an example of a RelationshipRecord in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RelationshipRecord:529900QBVWXMWANH7H45-IS_DIRECTLY_CONSOLIDATED_BY-W38RGI023J3WT1HWRP32",
  "type": "RelationshipRecord",
  "relationshipType": {
    "type": "Property",
    "value": "fibo-be-le-lei:isDirectlyConsolidatedBy"
  },
  "hasOwnedEntity": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LegalEntity:529900QBVWXMWANH7H45"
  },
  "hasOwningEntity": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LegalEntity:W38RGI023J3WT1HWRP32"
  },
  "isClassifiedBy": {
    "type": "Property",
    "value": "fibo-be-le-lei:RelationshipStatusActive"
  },
  "holdsDuring": {
    "type": "Property",
    "value": [
      {
        "hasStartDate": "2023-10-01",
        "hasEndDate": "2024-09-30",
        "isQualifiedBy": "fibo-be-le-lei:AccountingPeriod"
      },
      {
        "hasStartDate": "2024-01-05"
      },
      {
        "hasStartDate": "2024-12-02",
        "isQualifiedBy": "fibo-be-le-lei:DocumentFilingPeriod"
      }
    ]
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-01-16T11:22:50Z"
  },
  "source": {
    "type": "Property",
    "value": "GLEIF Global LEI Index, Level 2 relationship record 529900QBVWXMWANH7H45 IS_DIRECTLY_CONSOLIDATED_BY W38RGI023J3WT1HWRP32 (Siemens Healthineers AG -> Siemens Aktiengesellschaft), https://api.gleif.org/api/v1/lei-records/529900QBVWXMWANH7H45/direct-parent-relationship, golden copy of 2026-11-13, CC0 1.0. GLEIF period dates are UTC timestamps of local midnight; the dates here are the next calendar day (CET/CEST). Relationship registration: PUBLISHED, fully corroborated (accounts filing). Mapped to FIBO Production 2026Q3 (EDM Council, MIT)."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/RelationshipRecord/context.jsonld"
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

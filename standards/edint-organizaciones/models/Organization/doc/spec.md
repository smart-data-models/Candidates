<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Organization
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A public administration organization in Spain, and its place in an organization chart (edintorg:Organization, subclass of W3C org:Organization). Collapses the source ontology's two subclasses (OrganicUnit, PublicLawEntity), which declare no properties of their own, into this single entity -- the hasOrganizationType enum below already captures similar distinctions in practice.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Organization'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `hasOrganizationType[string]`: The organization's type, from the official Spanish public-sector OrganizationType taxonomy's own 2-letter codes (edintorg:hasOrganizationType) -- e.g. AY=Town Council, MN=Ministry, CA=Autonomous Community, UN=University, FN=Foundation, ZZ=Unclassified. Codes used rather than English glosses because two codes (AE, OC) share the same English label ('State Agency') in the source's own SKOS vocabulary despite being distinct concepts.
- `hasAdministrationLevel[string]`: The administration level the organization belongs to (edintorg:hasAdministrationLevel). NOTE: the source ontology's own AdministrationLevel SKOS concept scheme has a data bug -- all 5 concepts are declared under the identical URI 'edintkosadmlev:1' (copy-paste error, notation '1' through '5' never updated in the identifier itself); rebuilt as 5 distinct enum values here from each concept's own skos:notation and prefLabel rather than reproducing the broken shared URI.
- `hasOrganizationStatus[string]`: The organization's legal/functional status (edintorg:hasOrganizationStatus).
- `dependsOnRoot[uri]`: The organization at the highest level of hierarchy this organization depends on (edintorg:dependsOnRoot, self-referential to another Organization).
- `hasCompeteceRegion[uri]`: The administrative region where the organization exercises its powers (edintorg:hasCompeteceRegion) -- a Municipio, Provincia, Autonomia, Comarca or Distrito. These territorial classes are external to this ontology and not modeled as entities here; kept as an opaque Relationship, same treatment as Facility.belongsTo in edint-infraestructura. (Property name 'hasCompeteceRegion' is copied verbatim from the source, including its apparent typo for 'hasCompetenceRegion'.)
- `hierarchicalLevel[integer]`: The organization's relative hierarchical level within the entity it belongs to; 0 for the root of an administrative level (edintorg:hierarchicalLevel).
- `externalIdentifier[string]`: External code designating the organization according to the coding system of the data source it came from (edintorg:externalIdentifier).
- `legalProvision[string]`: Identification of the legal provision that regulates the organization's powers, e.g. a Royal Decree reference (edintorg:legalProvision).
- `deregistrationNote[string]`: Notes related to the organization's deregistration, if applicable (edintorg:deregistrationNote).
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
      description: Unique identifier of the entity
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
      description: Entity creation timestamp. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    name:
      type: string
      description: Name of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/name
    alternateName:
      type: string
      description: An alternative name for this item.
      x-ngsi:
        type: Property
        model: https://schema.org/alternateName
    description:
      type: string
      description: Description of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/description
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
    seeAlso:
      type: array
      items:
        type: string
        format: uri
      description: list of uri pointing to additional resources about the item.
      x-ngsi:
        type: Property
        model: https://schema.org/URL
    hasOrganizationType:
      type: string
      enum:
      - AE
      - AG
      - AI
      - AM
      - AP
      - AT
      - AY
      - BE
      - CA
      - CI
      - CM
      - CN
      - CO
      - CP
      - CS
      - DP
      - EE
      - EG
      - EM
      - EP
      - FN
      - FR
      - FS
      - FU
      - MC
      - MN
      - MU
      - OA
      - OC
      - OD
      - OV
      - SM
      - UN
      - ZZ
      description: The organization's type, from the official Spanish public-sector OrganizationType taxonomy's own 2-letter codes (edintorg:hasOrganizationType) -- e.g. AY=Town Council, MN=Ministry, CA=Autonomous Community, UN=University, FN=Foundation, ZZ=Unclassified. Codes used rather than English glosses because two codes (AE, OC) share the same English label ('State Agency') in the source's own SKOS vocabulary despite being distinct concepts.
      x-ngsi:
        type: Property
    hasAdministrationLevel:
      type: string
      enum:
      - GeneralStateAdministration
      - RegionalAdministration
      - LocalAdministration
      - Universities
      - OtherInstitutions
      description: 'The administration level the organization belongs to (edintorg:hasAdministrationLevel). NOTE: the source ontology''s own AdministrationLevel SKOS concept scheme has a data bug -- all 5 concepts are declared under the identical URI ''edintkosadmlev:1'' (copy-paste error, notation ''1'' through ''5'' never updated in the identifier itself); rebuilt as 5 distinct enum values here from each concept''s own skos:notation and prefLabel rather than reproducing the broken shared URI.'
      x-ngsi:
        type: Property
    hasOrganizationStatus:
      type: string
      enum:
      - InForce
      - Extinct
      - Cancelled
      - Transitory
      description: The organization's legal/functional status (edintorg:hasOrganizationStatus).
      x-ngsi:
        type: Property
    dependsOnRoot:
      type: string
      format: uri
      description: The organization at the highest level of hierarchy this organization depends on (edintorg:dependsOnRoot, self-referential to another Organization).
      x-ngsi:
        type: Relationship
    hasCompeteceRegion:
      type: string
      format: uri
      description: The administrative region where the organization exercises its powers (edintorg:hasCompeteceRegion) -- a Municipio, Provincia, Autonomia, Comarca or Distrito. These territorial classes are external to this ontology and not modeled as entities here; kept as an opaque Relationship, same treatment as Facility.belongsTo in edint-infraestructura. (Property name 'hasCompeteceRegion' is copied verbatim from the source, including its apparent typo for 'hasCompetenceRegion'.)
      x-ngsi:
        type: Relationship
    hierarchicalLevel:
      type: integer
      description: The organization's relative hierarchical level within the entity it belongs to; 0 for the root of an administrative level (edintorg:hierarchicalLevel).
      x-ngsi:
        type: Property
    externalIdentifier:
      type: string
      description: External code designating the organization according to the coding system of the data source it came from (edintorg:externalIdentifier).
      x-ngsi:
        type: Property
    legalProvision:
      type: string
      description: Identification of the legal provision that regulates the organization's powers, e.g. a Royal Decree reference (edintorg:legalProvision).
      x-ngsi:
        type: Property
    deregistrationNote:
      type: string
      description: Notes related to the organization's deregistration, if applicable (edintorg:deregistrationNote).
      x-ngsi:
        type: Property
  type: object
  description: A public administration organization in Spain, and its place in an organization chart (edintorg:Organization, subclass of W3C org:Organization). Collapses the source ontology's two subclasses (OrganicUnit, PublicLawEntity), which declare no properties of their own, into this single entity -- the hasOrganizationType enum below already captures similar distinctions in practice.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,SmartCities
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-organizaciones/models/Organization/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-4.0.html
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
  "id": "urn:ngsi-ld:Organization:10047540",
  "type": "Organization",
  "name": "Ayuntamiento de Madrid",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-organizaciones",
  "hasOrganizationType": "AY",
  "hasAdministrationLevel": "LocalAdministration",
  "hasOrganizationStatus": "InForce",
  "hasCompeteceRegion": "urn:ngsi-ld:Municipio:MADRID",
  "hierarchicalLevel": 0,
  "externalIdentifier": "L01280796"
}
```

</details>

#### Organization NGSI-v2 normalized Example

Here is an example of a Organization in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:10047540",
  "type": "Organization",
  "name": {
    "type": "Text",
    "value": "Ayuntamiento de Madrid"
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-organizaciones"
  },
  "hasOrganizationType": {
    "type": "Text",
    "value": "AY"
  },
  "hasAdministrationLevel": {
    "type": "Text",
    "value": "LocalAdministration"
  },
  "hasOrganizationStatus": {
    "type": "Text",
    "value": "InForce"
  },
  "hasCompeteceRegion": {
    "type": "URL",
    "value": "urn:ngsi-ld:Municipio:MADRID"
  },
  "hierarchicalLevel": {
    "type": "Number",
    "value": 0
  },
  "externalIdentifier": {
    "type": "Text",
    "value": "L01280796"
  }
}
```

</details>

#### Organization NGSI-LD key-values Example

Here is an example of a Organization in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:10047540",
  "type": "Organization",
  "name": "Ayuntamiento de Madrid",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-organizaciones",
  "hasOrganizationType": "AY",
  "hasAdministrationLevel": "LocalAdministration",
  "hasOrganizationStatus": "InForce",
  "hasCompeteceRegion": "urn:ngsi-ld:Municipio:MADRID",
  "hierarchicalLevel": 0,
  "externalIdentifier": "L01280796",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-organizaciones/models/Organization/context.jsonld"
  ]
}
```

</details>

#### Organization NGSI-LD normalized Example

Here is an example of a Organization in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:10047540",
  "type": "Organization",
  "name": {
    "type": "Property",
    "value": "Ayuntamiento de Madrid"
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-organizaciones"
  },
  "hasOrganizationType": {
    "type": "Property",
    "value": "AY"
  },
  "hasAdministrationLevel": {
    "type": "Property",
    "value": "LocalAdministration"
  },
  "hasOrganizationStatus": {
    "type": "Property",
    "value": "InForce"
  },
  "hasCompeteceRegion": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Municipio:MADRID"
  },
  "hierarchicalLevel": {
    "type": "Property",
    "value": 0
  },
  "externalIdentifier": {
    "type": "Property",
    "value": "L01280796"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-organizaciones/models/Organization/context.jsonld"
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

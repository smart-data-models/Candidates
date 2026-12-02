<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: OrganisationRole
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Organisation Role (era:OrganisationRole's own definition, verbatim, in the source ontology): Represents an n-ary relationship between a Body and a role**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'OrganisationRole'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasOrganisationRole[uri]`: Relates the Organisation role instance (the role played by an Organisation) with the specific role in the taxonomy of organisation roles. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Organisation roles' SKOS concept scheme (http://data.europa.eu/949/concepts/organisation-roles/OrgRoles), 92 concepts, enumerated below from era-skos.
- `nandoCode[string]`: 
- `roleOf[uri]`: Indicates the corresponding Body that plays a certain organisation role.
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
OrganisationRole:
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
      - OrganisationRole
      description: NGSI-LD Entity type. It must be equal to 'OrganisationRole'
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
    hasOrganisationRole:
      type: string
      format: uri
      description: 'Relates the Organisation role instance (the role played by an Organisation)  with the specific role in the taxonomy of organisation roles. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Organisation roles'' SKOS concept scheme (http://data.europa.eu/949/concepts/organisation-roles/OrgRoles), 92 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/organisation-roles/AB
      - http://data.europa.eu/949/concepts/organisation-roles/AB-CSM
      - http://data.europa.eu/949/concepts/organisation-roles/ADME
      - http://data.europa.eu/949/concepts/organisation-roles/ALBO
      - http://data.europa.eu/949/concepts/organisation-roles/ARCC
      - http://data.europa.eu/949/concepts/organisation-roles/ASBO
      - http://data.europa.eu/949/concepts/organisation-roles/Applicant
      - http://data.europa.eu/949/concepts/organisation-roles/AuthorisingEntity
      - http://data.europa.eu/949/concepts/organisation-roles/CAB
      - http://data.europa.eu/949/concepts/organisation-roles/CAB-NNTR
      - http://data.europa.eu/949/concepts/organisation-roles/CAB-TSI
      - http://data.europa.eu/949/concepts/organisation-roles/CB
      - http://data.europa.eu/949/concepts/organisation-roles/CIT
      - http://data.europa.eu/949/concepts/organisation-roles/CONS
      - http://data.europa.eu/949/concepts/organisation-roles/DEBO
      - http://data.europa.eu/949/concepts/organisation-roles/DISTR
      - http://data.europa.eu/949/concepts/organisation-roles/EC
      - http://data.europa.eu/949/concepts/organisation-roles/EC-DoV-IB
      - http://data.europa.eu/949/concepts/organisation-roles/ECM
      - http://data.europa.eu/949/concepts/organisation-roles/ECM-CB
      - http://data.europa.eu/949/concepts/organisation-roles/ECM-b
      - http://data.europa.eu/949/concepts/organisation-roles/ECM-c
      - http://data.europa.eu/949/concepts/organisation-roles/ECM-d
      - http://data.europa.eu/949/concepts/organisation-roles/ERA
      - http://data.europa.eu/949/concepts/organisation-roles/EUBody
      - http://data.europa.eu/949/concepts/organisation-roles/EUI
      - http://data.europa.eu/949/concepts/organisation-roles/Holder
      - http://data.europa.eu/949/concepts/organisation-roles/IAG
      - http://data.europa.eu/949/concepts/organisation-roles/IM
      - http://data.europa.eu/949/concepts/organisation-roles/IM-1
      - http://data.europa.eu/949/concepts/organisation-roles/IM-2
      - http://data.europa.eu/949/concepts/organisation-roles/ISS
      - http://data.europa.eu/949/concepts/organisation-roles/ITI
      - http://data.europa.eu/949/concepts/organisation-roles/ITO
      - http://data.europa.eu/949/concepts/organisation-roles/Keeper
      - http://data.europa.eu/949/concepts/organisation-roles/LIA
      - http://data.europa.eu/949/concepts/organisation-roles/LICA
      - http://data.europa.eu/949/concepts/organisation-roles/MS
      - http://data.europa.eu/949/concepts/organisation-roles/MWS
      - http://data.europa.eu/949/concepts/organisation-roles/MWS-b
      - http://data.europa.eu/949/concepts/organisation-roles/MWS-c
      - http://data.europa.eu/949/concepts/organisation-roles/MWS-d
      - http://data.europa.eu/949/concepts/organisation-roles/Manufacturer
      - http://data.europa.eu/949/concepts/organisation-roles/Manufacturer-AB
      - http://data.europa.eu/949/concepts/organisation-roles/Manufacturer-CAB
      - http://data.europa.eu/949/concepts/organisation-roles/NAB
      - http://data.europa.eu/949/concepts/organisation-roles/NAB-ASBO
      - http://data.europa.eu/949/concepts/organisation-roles/NAB-ECM
      - http://data.europa.eu/949/concepts/organisation-roles/NEA
      - http://data.europa.eu/949/concepts/organisation-roles/NEG
      - http://data.europa.eu/949/concepts/organisation-roles/NIB
      - http://data.europa.eu/949/concepts/organisation-roles/NOBO
      - http://data.europa.eu/949/concepts/organisation-roles/NRB
      - http://data.europa.eu/949/concepts/organisation-roles/NRE
      - http://data.europa.eu/949/concepts/organisation-roles/NRI
      - http://data.europa.eu/949/concepts/organisation-roles/NRIA
      - http://data.europa.eu/949/concepts/organisation-roles/NSA
      - http://data.europa.eu/949/concepts/organisation-roles/NSA-AuthorisingEntity
      - http://data.europa.eu/949/concepts/organisation-roles/NSA-ECM-CB
      - http://data.europa.eu/949/concepts/organisation-roles/NSA-RU-SCB
      - http://data.europa.eu/949/concepts/organisation-roles/OTIF
      - http://data.europa.eu/949/concepts/organisation-roles/Owner
      - http://data.europa.eu/949/concepts/organisation-roles/PM
      - http://data.europa.eu/949/concepts/organisation-roles/PRMORG
      - http://data.europa.eu/949/concepts/organisation-roles/RB
      - http://data.europa.eu/949/concepts/organisation-roles/RB-ASBO
      - http://data.europa.eu/949/concepts/organisation-roles/RB-ECM
      - http://data.europa.eu/949/concepts/organisation-roles/RC
      - http://data.europa.eu/949/concepts/organisation-roles/RCO
      - http://data.europa.eu/949/concepts/organisation-roles/REGB
      - http://data.europa.eu/949/concepts/organisation-roles/RES
      - http://data.europa.eu/949/concepts/organisation-roles/RETA
      - http://data.europa.eu/949/concepts/organisation-roles/ROSCO
      - http://data.europa.eu/949/concepts/organisation-roles/RU
      - http://data.europa.eu/949/concepts/organisation-roles/RU-1
      - http://data.europa.eu/949/concepts/organisation-roles/RU-2
      - http://data.europa.eu/949/concepts/organisation-roles/RU-3
      - http://data.europa.eu/949/concepts/organisation-roles/RU-4
      - http://data.europa.eu/949/concepts/organisation-roles/RU-5
      - http://data.europa.eu/949/concepts/organisation-roles/RU-6
      - http://data.europa.eu/949/concepts/organisation-roles/RU-7
      - http://data.europa.eu/949/concepts/organisation-roles/RU-SCB
      - http://data.europa.eu/949/concepts/organisation-roles/SB
      - http://data.europa.eu/949/concepts/organisation-roles/SFO
      - http://data.europa.eu/949/concepts/organisation-roles/SFO-1
      - http://data.europa.eu/949/concepts/organisation-roles/SFO-2
      - http://data.europa.eu/949/concepts/organisation-roles/SM
      - http://data.europa.eu/949/concepts/organisation-roles/SP
      - http://data.europa.eu/949/concepts/organisation-roles/TCO
      - http://data.europa.eu/949/concepts/organisation-roles/TDGCA
      - http://data.europa.eu/949/concepts/organisation-roles/TU
      - http://data.europa.eu/949/concepts/organisation-roles/VRE
    nandoCode:
      type: string
      description: ''
      x-ngsi:
        type: Property
    roleOf:
      type: string
      format: uri
      description: Indicates the corresponding Body that plays a certain organisation role.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Organisation Role (era:OrganisationRole''s own definition, verbatim, in the source ontology): Represents an n-ary relationship between a Body and a role'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/OrganisationRole/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### OrganisationRole NGSI-v2 key-values Example

Here is an example of a OrganisationRole in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "type": "OrganisationRole",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "hasOrganisationRole": "http://data.europa.eu/949/concepts/organisation-roles/AB",
  "nandoCode": "FR-NB-0001",
  "roleOf": "urn:ngsi-ld:Body:im-fictrail"
}
```

</details>

#### OrganisationRole NGSI-v2 normalized Example

Here is an example of a OrganisationRole in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "type": "OrganisationRole",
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
  "hasOrganisationRole": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/organisation-roles/AB"
  },
  "nandoCode": {
    "type": "Text",
    "value": "FR-NB-0001"
  },
  "roleOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:Body:im-fictrail"
  }
}
```

</details>

#### OrganisationRole NGSI-LD key-values Example

Here is an example of a OrganisationRole in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "type": "OrganisationRole",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "hasOrganisationRole": "http://data.europa.eu/949/concepts/organisation-roles/AB",
  "nandoCode": "FR-NB-0001",
  "roleOf": "urn:ngsi-ld:Body:im-fictrail",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/OrganisationRole/context.jsonld"
  ]
}
```

</details>

#### OrganisationRole NGSI-LD normalized Example

Here is an example of a OrganisationRole in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "type": "OrganisationRole",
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
  "hasOrganisationRole": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/organisation-roles/AB"
  },
  "nandoCode": {
    "type": "Property",
    "value": "FR-NB-0001"
  },
  "roleOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Body:im-fictrail"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/OrganisationRole/context.jsonld"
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

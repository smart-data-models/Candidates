<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Ban
===========
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4ehaw)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ehaw/Ban. Body Area Network (ttl rdfs:comment). Modelled as a subClassOf s4syst:Connection, with a restriction that it connectsSystem some HealthDevice. A BAN is mainly used for collecting, aggregating and relaying patient/user vital parameters (ETSI TS 103 410-8 clause 4.2.3). Ban is the range of HealthActor.usesBan.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Ban'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `consistsOf[array]`: A Body Area Network or BAN contains one or multiple health devices. Reused SAREF core property (not redeclared locally in saref4ehaw.ttl since inherited via import); ETSI TS 103 410-8 Table 3 and Figure 3 confirm domain Ban, range HealthDevice. Model: [https://saref.etsi.org/core/consistsOf](https://saref.etsi.org/core/consistsOf)
- `hasHub[uri]`: A Body Area Network or BAN elects one hub that mainly plays the role of both a data concentrator and a network gateway. ttl-confirmed, domain Ban, range BanHub (s4ehaw:hasHub). Model: [https://saref.etsi.org/saref4ehaw/hasHub](https://saref.etsi.org/saref4ehaw/hasHub)
- `hasResponsibleParty[uri]`: A BAN has a responsible party which plays the role of the legal entity responsible for this BAN (e.g. to contact in case of problem). ttl-confirmed, domain Ban, range ResponsibleParty (s4ehaw:hasResponsibleParty). Model: [https://saref.etsi.org/saref4ehaw/hasResponsibleParty](https://saref.etsi.org/saref4ehaw/hasResponsibleParty)
- `hasContact[array]`: A BAN has one or multiple contacts (e.g. the patient or user that is monitored through this BAN, the caregiver that is using this BAN for monitoring purposes). ttl-confirmed, domain Ban, range HealthActor (s4ehaw:hasContact). Model: [https://saref.etsi.org/saref4ehaw/hasContact](https://saref.etsi.org/saref4ehaw/hasContact)
- `accomplishes[array]`: Links the BAN to the application task(s) it enables. Reused SAREF core property (not redeclared locally); ETSI TS 103 410-8 clause 4.2.3 and Figure 3: 'A BAN enables the execution of tasks... modelled as the following SAREF4EHAW individuals: Healthcare, Telemedicine, AssistedLiving, SportTraining, PervasiveComputing, Safety, Emergency' (the ttl additionally has an 8th individual, Prevention, not mentioned in this TS prose list). Model: [https://saref.etsi.org/core/accomplishes](https://saref.etsi.org/core/accomplishes)
- `banTopology[string]`: The BAN topology type, i.e. Adhoc, Star or Mesh. ttl-confirmed State class (s4ehaw:BanTopology) and its 3 StateValue individuals; undomained by any explicit rdfs:domain, attached here to Ban by name ('BAN topology type'). Model: [https://saref.etsi.org/saref4ehaw/BanTopology](https://saref.etsi.org/saref4ehaw/BanTopology)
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
Ban:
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
      - Ban
      description: NGSI-LD Entity type. It must be equal to 'Ban'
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
    consistsOf:
      type: array
      items:
        type: string
        format: uri
      description: A Body Area Network or BAN contains one or multiple health devices. Reused SAREF core property (not redeclared locally in saref4ehaw.ttl since inherited via import); ETSI TS 103 410-8 Table 3 and Figure 3 confirm domain Ban, range HealthDevice.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/core/consistsOf
    hasHub:
      type: string
      format: uri
      description: A Body Area Network or BAN elects one hub that mainly plays the role of both a data concentrator and a network gateway. ttl-confirmed, domain Ban, range BanHub (s4ehaw:hasHub).
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4ehaw/hasHub
    hasResponsibleParty:
      type: string
      format: uri
      description: A BAN has a responsible party which plays the role of the legal entity responsible for this BAN (e.g. to contact in case of problem). ttl-confirmed, domain Ban, range ResponsibleParty (s4ehaw:hasResponsibleParty).
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4ehaw/hasResponsibleParty
    hasContact:
      type: array
      items:
        type: string
        format: uri
      description: A BAN has one or multiple contacts (e.g. the patient or user that is monitored through this BAN, the caregiver that is using this BAN for monitoring purposes). ttl-confirmed, domain Ban, range HealthActor (s4ehaw:hasContact).
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4ehaw/hasContact
    accomplishes:
      type: array
      items:
        type: string
        format: uri
      description: 'Links the BAN to the application task(s) it enables. Reused SAREF core property (not redeclared locally); ETSI TS 103 410-8 clause 4.2.3 and Figure 3: ''A BAN enables the execution of tasks... modelled as the following SAREF4EHAW individuals: Healthcare, Telemedicine, AssistedLiving, SportTraining, PervasiveComputing, Safety, Emergency'' (the ttl additionally has an 8th individual, Prevention, not mentioned in this TS prose list).'
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/core/accomplishes
    banTopology:
      type: string
      enum:
      - AdhocBanTopology
      - MeshBanTopology
      - StarBanTopology
      description: The BAN topology type, i.e. Adhoc, Star or Mesh. ttl-confirmed State class (s4ehaw:BanTopology) and its 3 StateValue individuals; undomained by any explicit rdfs:domain, attached here to Ban by name ('BAN topology type').
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/BanTopology
  type: object
  description: https://saref.etsi.org/saref4ehaw/Ban. Body Area Network (ttl rdfs:comment). Modelled as a subClassOf s4syst:Connection, with a restriction that it connectsSystem some HealthDevice. A BAN is mainly used for collecting, aggregating and relaying patient/user vital parameters (ETSI TS 103 410-8 clause 4.2.3). Ban is the range of HealthActor.usesBan.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4EHAW,eHealth,Ban
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/Ban/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4ehaw
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Ban NGSI-v2 key-values Example

Here is an example of a Ban in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Ban:example01",
  "type": "Ban",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "consistsOf": ["urn:ngsi-ld:HealthDevice:example01"],
  "hasHub": "urn:ngsi-ld:BanHub:example01",
  "hasResponsibleParty": "urn:ngsi-ld:ResponsibleParty:example01",
  "hasContact": ["urn:ngsi-ld:Patient:example01"],
  "accomplishes": ["urn:ngsi-ld:BanApplicationTask:Healthcare"],
  "banTopology": "StarBanTopology"
}
```

</details>

#### Ban NGSI-v2 normalized Example

Here is an example of a Ban in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Ban:example01",
  "type": "Ban",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4ehaw/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "SAREF4EHAW"
  },
  "consistsOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:HealthDevice:example01"
    ]
  },
  "hasHub": {
    "type": "URL",
    "value": "urn:ngsi-ld:BanHub:example01"
  },
  "hasResponsibleParty": {
    "type": "URL",
    "value": "urn:ngsi-ld:ResponsibleParty:example01"
  },
  "hasContact": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Patient:example01"
    ]
  },
  "accomplishes": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:BanApplicationTask:Healthcare"
    ]
  },
  "banTopology": {
    "type": "Text",
    "value": "StarBanTopology"
  }
}
```

</details>

#### Ban NGSI-LD key-values Example

Here is an example of a Ban in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Ban:example01",
  "type": "Ban",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "consistsOf": [
    "urn:ngsi-ld:HealthDevice:example01"
  ],
  "hasHub": "urn:ngsi-ld:BanHub:example01",
  "hasResponsibleParty": "urn:ngsi-ld:ResponsibleParty:example01",
  "hasContact": [
    "urn:ngsi-ld:Patient:example01"
  ],
  "accomplishes": [
    "urn:ngsi-ld:BanApplicationTask:Healthcare"
  ],
  "banTopology": "StarBanTopology",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/Ban/context.jsonld"
  ]
}
```

</details>

#### Ban NGSI-LD normalized Example

Here is an example of a Ban in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Ban:example01",
  "type": "Ban",
  "dateCreated": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4ehaw/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "SAREF4EHAW"
  },
  "consistsOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:HealthDevice:example01"
    ]
  },
  "hasHub": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:BanHub:example01"
  },
  "hasResponsibleParty": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ResponsibleParty:example01"
  },
  "hasContact": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Patient:example01"
    ]
  },
  "accomplishes": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:BanApplicationTask:Healthcare"
    ]
  },
  "banTopology": {
    "type": "Property",
    "value": "StarBanTopology"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/Ban/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Agent
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4city)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4city/Agent. An agent making an action in the context of a city; an agent could be a person, software, organization, etc. Subclass of foaf:Agent (http://xmlns.com/foaf/0.1/Agent), restricted so that cpsv:provides and cpsv:uses can only point to s4city:PublicService instances. A s4city:PublicAdministration (which is itself a subclass of org:Organization, not of Agent) is typically also typed as an Agent in instance data when it needs to provide or use public services, per the normative ETSI TS 103 410-4 worked example.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Agent'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `provides[array]`: The PublicService entities this agent provides, directly or by outsourcing; the Agent that provides the service is the one ultimately responsible for its provision. Model: [http://purl.org/vocab/cpsv#provides](http://purl.org/vocab/cpsv#provides)
- `uses[array]`: The PublicService entities this agent uses, playing the role of user (providing the input and receiving the output without a direct role in providing the service) -- typically an individual citizen or an outside organisation. Model: [http://purl.org/vocab/cpsv#uses](http://purl.org/vocab/cpsv#uses)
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
Agent:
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
      - Agent
      description: NGSI-LD Entity type. It must be equal to 'Agent'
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
    provides:
      type: array
      items:
        type: string
        format: uri
      description: The PublicService entities this agent provides, directly or by outsourcing; the Agent that provides the service is the one ultimately responsible for its provision.
      x-ngsi:
        type: Relationship
        model: http://purl.org/vocab/cpsv#provides
    uses:
      type: array
      items:
        type: string
        format: uri
      description: The PublicService entities this agent uses, playing the role of user (providing the input and receiving the output without a direct role in providing the service) -- typically an individual citizen or an outside organisation.
      x-ngsi:
        type: Relationship
        model: http://purl.org/vocab/cpsv#uses
  type: object
  description: https://saref.etsi.org/saref4city/Agent. An agent making an action in the context of a city; an agent could be a person, software, organization, etc. Subclass of foaf:Agent (http://xmlns.com/foaf/0.1/Agent), restricted so that cpsv:provides and cpsv:uses can only point to s4city:PublicService instances. A s4city:PublicAdministration (which is itself a subclass of org:Organization, not of Agent) is typically also typed as an Agent in instance data when it needs to provide or use public services, per the normative ETSI TS 103 410-4 worked example.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4CITY,SmartCity,Agent,PublicService
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/Agent/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4city
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Agent NGSI-v2 key-values Example

Here is an example of a Agent in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Agent:Citizen11111",
  "type": "Agent",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-01-10T09:00:00Z",
  "source": "https://datos.madrid.es",
  "dataProvider": "Ayuntamiento de Madrid",
  "uses": [
    "urn:ngsi-ld:PublicService:BusService33"
  ]
}
```

</details>

#### Agent NGSI-v2 normalized Example

Here is an example of a Agent in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Agent:Citizen11111",
  "type": "Agent",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://datos.madrid.es"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Ayuntamiento de Madrid"
  },
  "uses": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PublicService:BusService33"
    ]
  }
}
```

</details>

#### Agent NGSI-LD key-values Example

Here is an example of a Agent in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Agent:Citizen11111",
  "type": "Agent",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-01-10T09:00:00Z",
  "source": "https://datos.madrid.es",
  "dataProvider": "Ayuntamiento de Madrid",
  "uses": [
    "urn:ngsi-ld:PublicService:BusService33"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/Agent/context.jsonld"
  ]
}
```

</details>

#### Agent NGSI-LD normalized Example

Here is an example of a Agent in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Agent:Citizen11111",
  "type": "Agent",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://datos.madrid.es"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Ayuntamiento de Madrid"
  },
  "uses": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PublicService:BusService33"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/Agent/context.jsonld"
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

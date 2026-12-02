<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Farmer
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4agri/Farmer. A class to describe a SAREF4AGRI farmer as a subclass of foaf:Person (FOAF vocabulary, not modeled here). See the ex:J._Jansen / ex:H._Jansen example in ETSI TS 103 410-6 clause 4.3.1, Figure 6: both are Farmer instances, members (foaf:member, reused here as the generic s4agri:isMemberOf relation in the example) of the FarmHolding ex:Jansen_and_Sons, which manages the Farm ex:Farm_Jansen_and_Son_Eindhoven.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Farmer'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: foaf:name (standard FOAF property on foaf:Person, inherited, not re-declared by SAREF4AGRI). The farmer's name, e.g. 'J. Jansen'.
- `managesFarm[array]`: s4agri:managesFarm some Farm. 'A relation to represent the person or company that supervises a farm.' The farm(s) this farmer manages.
- `isMemberOf[uri]`: Reuses s4agri:isMemberOf (also used generically for foaf:member in the ETSI TS 103 410-6 clause 4.3.1 Farmer/FarmHolding example, Figure 6) to relate a Farmer to the FarmHolding they belong to.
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
Farmer:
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
      - Farmer
      description: NGSI-LD Entity type. It must be equal to 'Farmer'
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
    name:
      type: string
      description: foaf:name (standard FOAF property on foaf:Person, inherited, not re-declared by SAREF4AGRI). The farmer's name, e.g. 'J. Jansen'.
      x-ngsi:
        type: Property
    managesFarm:
      type: array
      items:
        type: string
        format: uri
      description: s4agri:managesFarm some Farm. 'A relation to represent the person or company that supervises a farm.' The farm(s) this farmer manages.
      x-ngsi:
        type: Relationship
    isMemberOf:
      type: string
      format: uri
      description: Reuses s4agri:isMemberOf (also used generically for foaf:member in the ETSI TS 103 410-6 clause 4.3.1 Farmer/FarmHolding example, Figure 6) to relate a Farmer to the FarmHolding they belong to.
      x-ngsi:
        type: Relationship
  type: object
  description: 'https://saref.etsi.org/saref4agri/Farmer. A class to describe a SAREF4AGRI farmer as a subclass of foaf:Person (FOAF vocabulary, not modeled here). See the ex:J._Jansen / ex:H._Jansen example in ETSI TS 103 410-6 clause 4.3.1, Figure 6: both are Farmer instances, members (foaf:member, reused here as the generic s4agri:isMemberOf relation in the example) of the FarmHolding ex:Jansen_and_Sons, which manages the Farm ex:Farm_Jansen_and_Son_Eindhoven.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AGRI,Agriculture,Person,Organization
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Farmer/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Farmer NGSI-v2 key-values Example

Here is an example of a Farmer in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Farmer:JJansen",
  "type": "Farmer",
  "dateCreated": "2010-01-01T00:00:00Z",
  "dateModified": "2019-01-01T00:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Jansen_and_Sons",
  "name": "J. Jansen",
  "managesFarm": [
    "urn:ngsi-ld:Farm:JansenAndSonEindhoven"
  ],
  "isMemberOf": "urn:ngsi-ld:FarmHolding:JansenAndSons"
}
```

</details>

#### Farmer NGSI-v2 normalized Example

Here is an example of a Farmer in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Farmer:JJansen",
  "type": "Farmer",
  "dateCreated": {
    "type": "DateTime",
    "value": "2010-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2019-01-01T00:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Jansen_and_Sons"
  },
  "name": {
    "type": "Text",
    "value": "J. Jansen"
  },
  "managesFarm": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Farm:JansenAndSonEindhoven"
    ]
  },
  "isMemberOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:FarmHolding:JansenAndSons"
  }
}
```

</details>

#### Farmer NGSI-LD key-values Example

Here is an example of a Farmer in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Farmer:JJansen",
  "type": "Farmer",
  "dateCreated": "2010-01-01T00:00:00Z",
  "dateModified": "2019-01-01T00:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Jansen_and_Sons",
  "name": "J. Jansen",
  "managesFarm": [
    "urn:ngsi-ld:Farm:JansenAndSonEindhoven"
  ],
  "isMemberOf": "urn:ngsi-ld:FarmHolding:JansenAndSons",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Farmer/context.jsonld"
  ]
}
```

</details>

#### Farmer NGSI-LD normalized Example

Here is an example of a Farmer in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Farmer:JJansen",
  "type": "Farmer",
  "dateCreated": {
    "type": "Property",
    "value": "2010-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2019-01-01T00:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Jansen_and_Sons"
  },
  "name": {
    "type": "Property",
    "value": "J. Jansen"
  },
  "managesFarm": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Farm:JansenAndSonEindhoven"
    ]
  },
  "isMemberOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:FarmHolding:JansenAndSons"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Farmer/context.jsonld"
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

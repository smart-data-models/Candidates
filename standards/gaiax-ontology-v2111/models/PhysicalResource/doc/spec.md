<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PhysicalResource
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/PhysicalResource. A Physical resource is, but not limited to, a datacenter, a bare-metal service, a warehouse, a plant. Those are entities that have a weight and position in physical space. Subclass of Resource per the Gaia-X ontology; inherited properties are documented on the Resource model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PhysicalResource'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `maintainedBy[array]`: Participants maintaining the resource in operational condition and thus having physical access to it. Links to one or more LegalPerson entities.
- `aggregationOfResources[array]`: Resources related to the resource that can exist independently of it. Links to one or more Resource entities.
- `ownedBy[array]`: Participant(s) owning the resource. Links to one or more LegalPerson entities.
- `manufacturedBy[array]`: Participant(s) manufacturing the resource. Links to one or more LegalPerson entities.
- `location[array]`: Physical location(s) of the resource. Links to one or more Address entities.
- `energyUsageEfficiency[uri]`: Information about energy usage efficiency including certifications and metrics. Links to an EnergyUsageEfficiency entity.
- `waterUsageEffectiveness[uri]`: Information regarding water usage effectiveness including certifications. Links to a WaterUsageEffectiveness entity.
- `energyMix[array]`: Information on the composition of the energy mix used by the resource, including percentages of renewable and carbon-free energy. Links to one or more EnergyMix entities.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `location`
- `maintainedBy`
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
PhysicalResource:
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
      - PhysicalResource
      description: NGSI-LD Entity type. It must be equal to 'PhysicalResource'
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
    maintainedBy:
      type: array
      items:
        type: string
        format: uri
      description: Participants maintaining the resource in operational condition and thus having physical access to it. Links to one or more LegalPerson entities.
      x-ngsi:
        type: Relationship
    aggregationOfResources:
      type: array
      items:
        type: string
        format: uri
      description: Resources related to the resource that can exist independently of it. Links to one or more Resource entities.
      x-ngsi:
        type: Relationship
    ownedBy:
      type: array
      items:
        type: string
        format: uri
      description: Participant(s) owning the resource. Links to one or more LegalPerson entities.
      x-ngsi:
        type: Relationship
    manufacturedBy:
      type: array
      items:
        type: string
        format: uri
      description: Participant(s) manufacturing the resource. Links to one or more LegalPerson entities.
      x-ngsi:
        type: Relationship
    location:
      type: array
      items:
        type: string
        format: uri
      description: Physical location(s) of the resource. Links to one or more Address entities.
      x-ngsi:
        type: Relationship
    energyUsageEfficiency:
      type: string
      format: uri
      description: Information about energy usage efficiency including certifications and metrics. Links to an EnergyUsageEfficiency entity.
      x-ngsi:
        type: Relationship
    waterUsageEffectiveness:
      type: string
      format: uri
      description: Information regarding water usage effectiveness including certifications. Links to a WaterUsageEffectiveness entity.
      x-ngsi:
        type: Relationship
    energyMix:
      type: array
      items:
        type: string
        format: uri
      description: Information on the composition of the energy mix used by the resource, including percentages of renewable and carbon-free energy. Links to one or more EnergyMix entities.
      x-ngsi:
        type: Relationship
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/PhysicalResource. A Physical resource is, but not limited to, a datacenter, a bare-metal service, a warehouse, a plant. Those are entities that have a weight and position in physical space. Subclass of Resource per the Gaia-X ontology; inherited properties are documented on the Resource model and not repeated here.
  required:
  - id
  - type
  - maintainedBy
  - location
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/PhysicalResource/schema.json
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

#### PhysicalResource NGSI-v2 key-values Example

Here is an example of a PhysicalResource in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PhysicalResource:001",
  "type": "PhysicalResource",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/PhysicalResource/",
  "dataProvider": "Gaia-X AISBL",
  "maintainedBy": [
    "urn:ngsi-ld:LegalPerson:001"
  ],
  "aggregationOfResources": [
    "urn:ngsi-ld:Resource:001"
  ],
  "ownedBy": [
    "urn:ngsi-ld:LegalPerson:002"
  ],
  "manufacturedBy": [
    "urn:ngsi-ld:LegalPerson:003"
  ],
  "location": [
    "urn:ngsi-ld:Address:001"
  ],
  "energyUsageEfficiency": "urn:ngsi-ld:EnergyUsageEfficiency:001",
  "waterUsageEffectiveness": "urn:ngsi-ld:WaterUsageEffectiveness:001",
  "energyMix": [
    "urn:ngsi-ld:EnergyMix:001"
  ]
}
```

</details>

#### PhysicalResource NGSI-v2 normalized Example

Here is an example of a PhysicalResource in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PhysicalResource:001",
  "type": "PhysicalResource",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/PhysicalResource/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "maintainedBy": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:LegalPerson:001"
    ]
  },
  "aggregationOfResources": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Resource:001"
    ]
  },
  "ownedBy": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:LegalPerson:002"
    ]
  },
  "manufacturedBy": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:LegalPerson:003"
    ]
  },
  "location": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Address:001"
    ]
  },
  "energyUsageEfficiency": {
    "type": "URL",
    "value": "urn:ngsi-ld:EnergyUsageEfficiency:001"
  },
  "waterUsageEffectiveness": {
    "type": "URL",
    "value": "urn:ngsi-ld:WaterUsageEffectiveness:001"
  },
  "energyMix": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:EnergyMix:001"
    ]
  }
}
```

</details>

#### PhysicalResource NGSI-LD key-values Example

Here is an example of a PhysicalResource in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PhysicalResource:001",
  "type": "PhysicalResource",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/PhysicalResource/",
  "dataProvider": "Gaia-X AISBL",
  "maintainedBy": [
    "urn:ngsi-ld:LegalPerson:001"
  ],
  "aggregationOfResources": [
    "urn:ngsi-ld:Resource:001"
  ],
  "ownedBy": [
    "urn:ngsi-ld:LegalPerson:002"
  ],
  "manufacturedBy": [
    "urn:ngsi-ld:LegalPerson:003"
  ],
  "location": [
    "urn:ngsi-ld:Address:001"
  ],
  "energyUsageEfficiency": "urn:ngsi-ld:EnergyUsageEfficiency:001",
  "waterUsageEffectiveness": "urn:ngsi-ld:WaterUsageEffectiveness:001",
  "energyMix": [
    "urn:ngsi-ld:EnergyMix:001"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/PhysicalResource/context.jsonld"
  ]
}
```

</details>

#### PhysicalResource NGSI-LD normalized Example

Here is an example of a PhysicalResource in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PhysicalResource:001",
  "type": "PhysicalResource",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/PhysicalResource/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "maintainedBy": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:LegalPerson:001"
    ]
  },
  "aggregationOfResources": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Resource:001"
    ]
  },
  "ownedBy": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:LegalPerson:002"
    ]
  },
  "manufacturedBy": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:LegalPerson:003"
    ]
  },
  "location": {
    "type": "GeoProperty",
    "value": [
      "urn:ngsi-ld:Address:001"
    ]
  },
  "energyUsageEfficiency": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:EnergyUsageEfficiency:001"
  },
  "waterUsageEffectiveness": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:WaterUsageEffectiveness:001"
  },
  "energyMix": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:EnergyMix:001"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/PhysicalResource/context.jsonld"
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

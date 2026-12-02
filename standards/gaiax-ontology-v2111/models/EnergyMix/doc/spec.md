<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: EnergyMix
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/EnergyMix. Details the composition of energy sources in a given mix.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'EnergyMix'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `attainmentDate[date]`: Date for which this energy mix has been attained (if in the past) or is forecast to be attained (if in the future).
- `renewableEnergy[number]`: Percentage of renewable energy in the energy mix.
- `hourlyCarbonFreeEnergy[number]`: Percentage of hourly carbon-free energy in the energy mix.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `attainmentDate`
- `hourlyCarbonFreeEnergy`
- `id`
- `renewableEnergy`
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
EnergyMix:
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
      - EnergyMix
      description: NGSI-LD Entity type. It must be equal to 'EnergyMix'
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
    attainmentDate:
      type: string
      format: date
      description: Date for which this energy mix has been attained (if in the past) or is forecast to be attained (if in the future).
      x-ngsi:
        type: Property
    renewableEnergy:
      type: number
      description: Percentage of renewable energy in the energy mix.
      x-ngsi:
        type: Property
    hourlyCarbonFreeEnergy:
      type: number
      description: Percentage of hourly carbon-free energy in the energy mix.
      x-ngsi:
        type: Property
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/EnergyMix. Details the composition of energy sources in a given mix.
  required:
  - id
  - type
  - attainmentDate
  - renewableEnergy
  - hourlyCarbonFreeEnergy
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Environmental
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/EnergyMix/schema.json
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

#### EnergyMix NGSI-v2 key-values Example

Here is an example of a EnergyMix in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyMix:001",
  "type": "EnergyMix",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/EnergyMix/",
  "dataProvider": "Gaia-X AISBL",
  "attainmentDate": "2026-01-01",
  "renewableEnergy": 78.5,
  "hourlyCarbonFreeEnergy": 65.2
}
```

</details>

#### EnergyMix NGSI-v2 normalized Example

Here is an example of a EnergyMix in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyMix:001",
  "type": "EnergyMix",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/EnergyMix/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "attainmentDate": {
    "type": "DateTime",
    "value": "2026-01-01"
  },
  "renewableEnergy": {
    "type": "Number",
    "value": 78.5
  },
  "hourlyCarbonFreeEnergy": {
    "type": "Number",
    "value": 65.2
  }
}
```

</details>

#### EnergyMix NGSI-LD key-values Example

Here is an example of a EnergyMix in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyMix:001",
  "type": "EnergyMix",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/EnergyMix/",
  "dataProvider": "Gaia-X AISBL",
  "attainmentDate": "2026-01-01",
  "renewableEnergy": 78.5,
  "hourlyCarbonFreeEnergy": 65.2,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/EnergyMix/context.jsonld"
  ]
}
```

</details>

#### EnergyMix NGSI-LD normalized Example

Here is an example of a EnergyMix in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyMix:001",
  "type": "EnergyMix",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/EnergyMix/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "attainmentDate": {
    "type": "Property",
    "value": "2026-01-01"
  },
  "renewableEnergy": {
    "type": "Property",
    "value": 78.5
  },
  "hourlyCarbonFreeEnergy": {
    "type": "Property",
    "value": 65.2
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/EnergyMix/context.jsonld"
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

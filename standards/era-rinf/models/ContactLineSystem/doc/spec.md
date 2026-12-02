<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ContactLineSystem
=========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Contact Line System (era:ContactLineSystem's own definition, verbatim, in the source ontology): System that is used to transmit electrical energy to road or rail vehicles.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ContactLineSystem'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `conditionalRegenerativeBrake[uri]`: Indication whether regenerative braking is permitted, not permitted, or permitted under specific conditions. (RINF register parameter index: 1.1.1.2.2.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Regenerative Braking' SKOS concept scheme (http://data.europa.eu/949/concepts/regenerative-braking/RegenerativeBraking), 5 concepts, enumerated below from era-skos.
- `conditionsAppliedRegenerativeBraking[uri]`: Name and/or reference of the document specifying the conditions applying in regards to regenerative braking. (RINF register parameter index: 1.1.1.2.2.4.1)
- `contactLineSystemType[uri]`: Indication of the type of the contact line system. (RINF register parameter index: 1.1.1.2.2.1.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Contact Line Systems' SKOS concept scheme (http://data.europa.eu/949/concepts/contact-line-systems/ContactLineSystems), 4 concepts, enumerated below from era-skos.
- `currentLimitationRequired[boolean]`: Indication of whether an on board current or power limitation function on vehicles is required. (RINF register parameter index: 1.1.1.2.5.1)
- `energySupplySystem[uri]`: Indication of the traction supply system (nominal voltage and frequency). (RINF register parameter index: 1.1.1.2.2.1.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Energy Supply Systems' SKOS concept scheme (http://data.europa.eu/949/concepts/energy-supply-systems/EnergySupplySystems), 19 concepts, enumerated below from era-skos.
- `maxCurrentStandstillPantograph[number]`: Indication of the maximum allowable train current at standstill expressed in amperes. (RINF register parameter index: 1.1.1.2.2.3, 1.2.2.0.6.1)
- `maxTrainCurrent[integer]`: Indication of the maximum allowable train current expressed in amperes. (RINF register parameter index: 1.1.1.2.2.2)
- `maximumContactWireHeight[number]`: Indication of the maximum contact wire height expressed in metres. (RINF register parameter index: 1.1.1.2.2.5)
- `minimumContactWireHeight[number]`: Indication of the minimum contact wire height expressed in metres. (RINF register parameter index: 1.1.1.2.2.6)
- `umax2[integer]`: Highest non-permanent voltage (Umax2) for France on lines not compliant with values defined in the EN50163:2004+A1:2007+A2:2020+A3:2022 (RINF register parameter index: 1.1.1.2.2.1.3)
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
ContactLineSystem:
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
      - ContactLineSystem
      description: NGSI-LD Entity type. It must be equal to 'ContactLineSystem'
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
    conditionalRegenerativeBrake:
      type: string
      format: uri
      description: 'Indication whether regenerative braking is permitted, not permitted, or permitted under specific conditions. (RINF register parameter index: 1.1.1.2.2.4) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Regenerative Braking'' SKOS concept scheme (http://data.europa.eu/949/concepts/regenerative-braking/RegenerativeBraking), 5 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/regenerative-braking/10
      - http://data.europa.eu/949/concepts/regenerative-braking/20
      - http://data.europa.eu/949/concepts/regenerative-braking/30
      - http://data.europa.eu/949/concepts/regenerative-braking/40
      - http://data.europa.eu/949/concepts/regenerative-braking/50
    conditionsAppliedRegenerativeBraking:
      type: string
      format: uri
      description: 'Name and/or reference of the document specifying the conditions applying in regards to regenerative braking. (RINF register parameter index: 1.1.1.2.2.4.1)'
      x-ngsi:
        type: Relationship
    contactLineSystemType:
      type: string
      format: uri
      description: 'Indication of the type of the contact line system. (RINF register parameter index: 1.1.1.2.2.1.1) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Contact Line Systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/contact-line-systems/ContactLineSystems), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/contact-line-systems/10
      - http://data.europa.eu/949/concepts/contact-line-systems/20
      - http://data.europa.eu/949/concepts/contact-line-systems/30
      - http://data.europa.eu/949/concepts/contact-line-systems/40
    currentLimitationRequired:
      type: boolean
      description: 'Indication of whether an on board current or power limitation function on vehicles is required. (RINF register parameter index: 1.1.1.2.5.1)'
      x-ngsi:
        type: Property
    energySupplySystem:
      type: string
      format: uri
      description: 'Indication of the traction supply system (nominal voltage and frequency). (RINF register parameter index: 1.1.1.2.2.1.2) Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Energy Supply Systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/energy-supply-systems/EnergySupplySystems), 19 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/energy-supply-systems/AC10
      - http://data.europa.eu/949/concepts/energy-supply-systems/AC20
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC30
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC40
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC60
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC70
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC80
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC90
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/1-2kv
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/1000V-ac-16-2-3hz
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/1000v-ac-50hz
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/1500v-ac-50hz
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/3x400v-50hz
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/autonomous
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/dc-1-5kv-specific-case-fr
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/hybrid
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/none-for-hauled-passenger-vehicles-and-special-vehicles
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/notFitted
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/three-phase
    maxCurrentStandstillPantograph:
      type: number
      description: 'Indication of the maximum allowable train current at standstill expressed in amperes. (RINF register parameter index: 1.1.1.2.2.3, 1.2.2.0.6.1)'
      x-ngsi:
        type: Property
    maxTrainCurrent:
      type: integer
      description: 'Indication of the maximum allowable train current expressed in amperes. (RINF register parameter index: 1.1.1.2.2.2)'
      x-ngsi:
        type: Property
    maximumContactWireHeight:
      type: number
      description: 'Indication of the maximum contact wire height expressed in metres. (RINF register parameter index: 1.1.1.2.2.5)'
      x-ngsi:
        type: Property
    minimumContactWireHeight:
      type: number
      description: 'Indication of the minimum contact wire height expressed in metres. (RINF register parameter index: 1.1.1.2.2.6)'
      x-ngsi:
        type: Property
    umax2:
      type: integer
      description: 'Highest non-permanent voltage (Umax2) for France on lines not compliant with values defined in the EN50163:2004+A1:2007+A2:2020+A3:2022 (RINF register parameter index: 1.1.1.2.2.1.3)'
      x-ngsi:
        type: Property
  type: object
  description: 'Contact Line System (era:ContactLineSystem''s own definition, verbatim, in the source ontology): System that is used to transmit electrical energy to road or rail vehicles.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/ContactLineSystem/schema.json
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

#### ContactLineSystem NGSI-v2 key-values Example

Here is an example of a ContactLineSystem in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ContactLineSystem:t1-cls",
  "type": "ContactLineSystem",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "conditionalRegenerativeBrake": "http://data.europa.eu/949/concepts/regenerative-braking/10",
  "conditionsAppliedRegenerativeBraking": "urn:ngsi-ld:Document:doc1",
  "contactLineSystemType": "http://data.europa.eu/949/concepts/contact-line-systems/10",
  "currentLimitationRequired": true,
  "energySupplySystem": "http://data.europa.eu/949/concepts/energy-supply-systems/AC10",
  "maxCurrentStandstillPantograph": 200.0,
  "maxTrainCurrent": 200,
  "maximumContactWireHeight": 760.0,
  "minimumContactWireHeight": 760.0,
  "umax2": 10
}
```

</details>

#### ContactLineSystem NGSI-v2 normalized Example

Here is an example of a ContactLineSystem in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ContactLineSystem:t1-cls",
  "type": "ContactLineSystem",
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
  "conditionalRegenerativeBrake": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/regenerative-braking/10"
  },
  "conditionsAppliedRegenerativeBraking": {
    "type": "URL",
    "value": "urn:ngsi-ld:Document:doc1"
  },
  "contactLineSystemType": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/contact-line-systems/10"
  },
  "currentLimitationRequired": {
    "type": "Boolean",
    "value": true
  },
  "energySupplySystem": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/energy-supply-systems/AC10"
  },
  "maxCurrentStandstillPantograph": {
    "type": "Number",
    "value": 200.0
  },
  "maxTrainCurrent": {
    "type": "Number",
    "value": 200
  },
  "maximumContactWireHeight": {
    "type": "Number",
    "value": 760.0
  },
  "minimumContactWireHeight": {
    "type": "Number",
    "value": 760.0
  },
  "umax2": {
    "type": "Number",
    "value": 10
  }
}
```

</details>

#### ContactLineSystem NGSI-LD key-values Example

Here is an example of a ContactLineSystem in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ContactLineSystem:t1-cls",
  "type": "ContactLineSystem",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "conditionalRegenerativeBrake": "http://data.europa.eu/949/concepts/regenerative-braking/10",
  "conditionsAppliedRegenerativeBraking": "urn:ngsi-ld:Document:doc1",
  "contactLineSystemType": "http://data.europa.eu/949/concepts/contact-line-systems/10",
  "currentLimitationRequired": true,
  "energySupplySystem": "http://data.europa.eu/949/concepts/energy-supply-systems/AC10",
  "maxCurrentStandstillPantograph": 200.0,
  "maxTrainCurrent": 200,
  "maximumContactWireHeight": 760.0,
  "minimumContactWireHeight": 760.0,
  "umax2": 10,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/ContactLineSystem/context.jsonld"
  ]
}
```

</details>

#### ContactLineSystem NGSI-LD normalized Example

Here is an example of a ContactLineSystem in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ContactLineSystem:t1-cls",
  "type": "ContactLineSystem",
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
  "conditionalRegenerativeBrake": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/regenerative-braking/10"
  },
  "conditionsAppliedRegenerativeBraking": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Document:doc1"
  },
  "contactLineSystemType": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/contact-line-systems/10"
  },
  "currentLimitationRequired": {
    "type": "Property",
    "value": true
  },
  "energySupplySystem": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/energy-supply-systems/AC10"
  },
  "maxCurrentStandstillPantograph": {
    "type": "Property",
    "value": 200.0
  },
  "maxTrainCurrent": {
    "type": "Property",
    "value": 200
  },
  "maximumContactWireHeight": {
    "type": "Property",
    "value": 760.0
  },
  "minimumContactWireHeight": {
    "type": "Property",
    "value": 760.0
  },
  "umax2": {
    "type": "Property",
    "value": 10
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/ContactLineSystem/context.jsonld"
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

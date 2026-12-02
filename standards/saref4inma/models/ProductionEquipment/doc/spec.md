<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ProductionEquipment
===========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4inma)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4inma/ProductionEquipment . A specialization of the external saref:Device and s4bldg:PhysicalObject classes that can produce items in a manufacturing process. Represents an individual production equipment machine and its specification in terms of functions, states and services. Concrete machine types (e.g. LaserCuttingMachine, MillingMachine, MouldingMachine, WeldingMachine) can be defined as needed as subclasses of this class; s4inma:WorkCenter is the one subclass already defined in SAREF4INMA itself (documented on its own model, which does not repeat the properties below).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ProductionEquipment'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `belongsToCategory[uri]`: The category (model/brand) this individual production equipment belongs to. Target model: 'ProductionEquipmentCategory'.
- `hasIdentifier[uri]`: The unique identifier of this production equipment. Target model: 'ID'.
- `hasManufacturer[string]`: The manufacturer of this production equipment (at most one). Model: [https://saref.etsi.org/core/hasManufacturer (reused from SAREF core)](https://saref.etsi.org/core/hasManufacturer (reused from SAREF core))
- `hasModel[string]`: The model of this production equipment (at most one). Model: [https://saref.etsi.org/core/hasModel (reused from SAREF core)](https://saref.etsi.org/core/hasModel (reused from SAREF core))
- `consistsOf[array]`: Other devices (e.g. sensors, actuators) this production equipment is composed of. Reused from SAREF core's saref:Device, which is outside SAREF4INMA's own 21-class scope and therefore not separately modeled here. Target model: 'Device'.
- `hasFunction[array]`: The function(s) this production equipment can perform (at least one), e.g. a joining or welding function. Target model: 'ProductionEquipmentFunction'.
- `hasState[string]`: 'running', 'idle', 'maintenance'). The current state of this production equipment. Model: [https://saref.etsi.org/core/hasState (reused from SAREF cores saref:State, simplified here to a free-text state label, e.g](https://saref.etsi.org/core/hasState (reused from SAREF cores saref:State, simplified here to a free-text state label, e.g)
- `observes[array]`: The properties (e.g. welding temperature) that this production equipment, or the devices composing it, can measure. Reused from SAREF core's saref:Property, outside SAREF4INMA's own 21-class scope. Target model: 'Property'.
- `madeExecution[array]`: The observations made by this production equipment or the devices composing it. Reused from SAREF core's saref:Observation, outside SAREF4INMA's own 21-class scope. Target model: 'Observation'.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasFunction`
- `id`
- `madeExecution`
- `observes`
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
ProductionEquipment:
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
      - ProductionEquipment
      description: NGSI-LD Entity type. It must be equal to 'ProductionEquipment'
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
    belongsToCategory:
      type: string
      format: uri
      description: 'The category (model/brand) this individual production equipment belongs to. Target model: ''ProductionEquipmentCategory''.'
      x-ngsi:
        type: Relationship
    hasIdentifier:
      type: string
      format: uri
      description: 'The unique identifier of this production equipment. Target model: ''ID''.'
      x-ngsi:
        type: Relationship
    hasManufacturer:
      type: string
      description: The manufacturer of this production equipment (at most one).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/core/hasManufacturer (reused from SAREF core)
    hasModel:
      type: string
      description: The model of this production equipment (at most one).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/core/hasModel (reused from SAREF core)
    consistsOf:
      type: array
      items:
        type: string
        format: uri
      description: 'Other devices (e.g. sensors, actuators) this production equipment is composed of. Reused from SAREF core''s saref:Device, which is outside SAREF4INMA''s own 21-class scope and therefore not separately modeled here. Target model: ''Device''.'
      x-ngsi:
        type: Relationship
    hasFunction:
      type: array
      items:
        type: string
        format: uri
      description: 'The function(s) this production equipment can perform (at least one), e.g. a joining or welding function. Target model: ''ProductionEquipmentFunction''.'
      x-ngsi:
        type: Relationship
    hasState:
      type: string
      description: '''running'', ''idle'', ''maintenance''). The current state of this production equipment.'
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/core/hasState (reused from SAREF cores saref:State, simplified here to a free-text state label, e.g
    observes:
      type: array
      items:
        type: string
        format: uri
      description: 'The properties (e.g. welding temperature) that this production equipment, or the devices composing it, can measure. Reused from SAREF core''s saref:Property, outside SAREF4INMA''s own 21-class scope. Target model: ''Property''.'
      x-ngsi:
        type: Relationship
    madeExecution:
      type: array
      items:
        type: string
        format: uri
      description: 'The observations made by this production equipment or the devices composing it. Reused from SAREF core''s saref:Observation, outside SAREF4INMA''s own 21-class scope. Target model: ''Observation''.'
      x-ngsi:
        type: Relationship
  type: object
  description: https://saref.etsi.org/saref4inma/ProductionEquipment . A specialization of the external saref:Device and s4bldg:PhysicalObject classes that can produce items in a manufacturing process. Represents an individual production equipment machine and its specification in terms of functions, states and services. Concrete machine types (e.g. LaserCuttingMachine, MillingMachine, MouldingMachine, WeldingMachine) can be defined as needed as subclasses of this class; s4inma:WorkCenter is the one subclass already defined in SAREF4INMA itself (documented on its own model, which does not repeat the properties below).
  required:
  - id
  - type
  - hasFunction
  - observes
  - madeExecution
  x-version: 0.0.1
  x-model-tags: SAREF4INMA,Manufacturing,ProductionEquipment
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/ProductionEquipment/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4inma
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### ProductionEquipment NGSI-v2 key-values Example

Here is an example of a ProductionEquipment in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductionEquipment:Welding_Machine_2",
  "type": "ProductionEquipment",
  "dateCreated": "2024-09-02T08:00:00Z",
  "dateModified": "2024-09-02T08:00:00Z",
  "source": "https://saref.etsi.org/saref4inma/v2.1.1/",
  "dataProvider": "SAREF4INMA",
  "belongsToCategory": "urn:ngsi-ld:ProductionEquipmentCategory:WandI_Welding_Series_1000_ProdEquipCategory",
  "hasIdentifier": "urn:ngsi-ld:ID:WeldingMachine2-ID",
  "hasManufacturer": "WandI Welding Systems",
  "hasModel": "WandI Welding Series 1000",
  "consistsOf": [
    "urn:ngsi-ld:Device:WeldingMachineTemperatureSensor1"
  ],
  "hasFunction": [
    "urn:ngsi-ld:ProductionEquipmentFunction:JoiningFunction"
  ],
  "hasState": "running",
  "observes": [
    "urn:ngsi-ld:Property:WeldingTemperature"
  ],
  "madeExecution": [
    "urn:ngsi-ld:Observation:Welding_Machine_2_Observation_W101520"
  ]
}
```

</details>

#### ProductionEquipment NGSI-v2 normalized Example

Here is an example of a ProductionEquipment in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductionEquipment:Welding_Machine_2",
  "type": "ProductionEquipment",
  "dateCreated": {
    "type": "DateTime",
    "value": "2024-09-02T08:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2024-09-02T08:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4inma/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "SAREF4INMA"
  },
  "belongsToCategory": {
    "type": "URL",
    "value": "urn:ngsi-ld:ProductionEquipmentCategory:WandI_Welding_Series_1000_ProdEquipCategory"
  },
  "hasIdentifier": {
    "type": "URL",
    "value": "urn:ngsi-ld:ID:WeldingMachine2-ID"
  },
  "hasManufacturer": {
    "type": "Text",
    "value": "WandI Welding Systems"
  },
  "hasModel": {
    "type": "Text",
    "value": "WandI Welding Series 1000"
  },
  "consistsOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Device:WeldingMachineTemperatureSensor1"
    ]
  },
  "hasFunction": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ProductionEquipmentFunction:JoiningFunction"
    ]
  },
  "hasState": {
    "type": "Text",
    "value": "running"
  },
  "observes": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Property:WeldingTemperature"
    ]
  },
  "madeExecution": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Observation:Welding_Machine_2_Observation_W101520"
    ]
  }
}
```

</details>

#### ProductionEquipment NGSI-LD key-values Example

Here is an example of a ProductionEquipment in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductionEquipment:Welding_Machine_2",
  "type": "ProductionEquipment",
  "dateCreated": "2024-09-02T08:00:00Z",
  "dateModified": "2024-09-02T08:00:00Z",
  "source": "https://saref.etsi.org/saref4inma/v2.1.1/",
  "dataProvider": "SAREF4INMA",
  "belongsToCategory": "urn:ngsi-ld:ProductionEquipmentCategory:WandI_Welding_Series_1000_ProdEquipCategory",
  "hasIdentifier": "urn:ngsi-ld:ID:WeldingMachine2-ID",
  "hasManufacturer": "WandI Welding Systems",
  "hasModel": "WandI Welding Series 1000",
  "consistsOf": [
    "urn:ngsi-ld:Device:WeldingMachineTemperatureSensor1"
  ],
  "hasFunction": [
    "urn:ngsi-ld:ProductionEquipmentFunction:JoiningFunction"
  ],
  "hasState": "running",
  "observes": [
    "urn:ngsi-ld:Property:WeldingTemperature"
  ],
  "madeExecution": [
    "urn:ngsi-ld:Observation:Welding_Machine_2_Observation_W101520"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/ProductionEquipment/context.jsonld"
  ]
}
```

</details>

#### ProductionEquipment NGSI-LD normalized Example

Here is an example of a ProductionEquipment in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductionEquipment:Welding_Machine_2",
  "type": "ProductionEquipment",
  "dateCreated": {
    "type": "Property",
    "value": "2024-09-02T08:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2024-09-02T08:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4inma/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "SAREF4INMA"
  },
  "belongsToCategory": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ProductionEquipmentCategory:WandI_Welding_Series_1000_ProdEquipCategory"
  },
  "hasIdentifier": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ID:WeldingMachine2-ID"
  },
  "hasManufacturer": {
    "type": "Property",
    "value": "WandI Welding Systems"
  },
  "hasModel": {
    "type": "Property",
    "value": "WandI Welding Series 1000"
  },
  "consistsOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Device:WeldingMachineTemperatureSensor1"
    ]
  },
  "hasFunction": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ProductionEquipmentFunction:JoiningFunction"
    ]
  },
  "hasState": {
    "type": "Property",
    "value": "running"
  },
  "observes": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Property:WeldingTemperature"
    ]
  },
  "madeExecution": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Observation:Welding_Machine_2_Observation_W101520"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/ProductionEquipment/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: HealthActuator
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4ehaw)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ehaw/HealthActuator. Health-related Actuator, sub-class of SAREF Actuator (ttl rdfs:comment). Modelled as a subClassOf HealthDevice AND saref:Actuator (equivalence declared with SAREF core Actuator per ETSI TS 103 410-8 clause 4.2.4: 'HealthSensor and HealthActuator classes are both equivalent to SAREF Sensor/Actuator ones. They will therefore not be described within clause 4.2.3... in order to reduce duplication with SAREF documentation, see ETSI TS 103 264 for details'). It therefore inherits every property of HealthDevice (serialNb, isAttachedTo, hasInterface, locationRelativeToBody, availableFlash, availableRam, remainingBatteryLevel, computingPower, powerSource, rechargeable, numberOfPowerSource, availablePowerLevel, dimensions, weight, sendingFrequency, precision, hasFunction -- see standards/saref4ehaw/models/HealthDevice/schema.json) plus SAREF core Actuator's own properties (out of this candidate's 21-class scope, since SAREF core itself is not part of this translation), with nothing of its own declared in the SAREF4EHAW ontology.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'HealthActuator'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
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
HealthActuator:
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
      - HealthActuator
      description: NGSI-LD Entity type. It must be equal to 'HealthActuator'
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
  type: object
  description: 'https://saref.etsi.org/saref4ehaw/HealthActuator. Health-related Actuator, sub-class of SAREF Actuator (ttl rdfs:comment). Modelled as a subClassOf HealthDevice AND saref:Actuator (equivalence declared with SAREF core Actuator per ETSI TS 103 410-8 clause 4.2.4: ''HealthSensor and HealthActuator classes are both equivalent to SAREF Sensor/Actuator ones. They will therefore not be described within clause 4.2.3... in order to reduce duplication with SAREF documentation, see ETSI TS 103 264 for details''). It therefore inherits every property of HealthDevice (serialNb, isAttachedTo, hasInterface, locationRelativeToBody, availableFlash, availableRam, remainingBatteryLevel, computingPower, powerSource, rechargeable, numberOfPowerSource, availablePowerLevel, dimensions, weight, sendingFrequency, precision, hasFunction -- see standards/saref4ehaw/models/HealthDevice/schema.json) plus SAREF core Actuator''s own properties (out of this candidate''s 21-class scope, since SAREF core itself is not part of this translation), with nothing of its own declared in the SAREF4EHAW ontology.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4EHAW,eHealth,Device
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/HealthActuator/schema.json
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

#### HealthActuator NGSI-v2 key-values Example

Here is an example of a HealthActuator in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:HealthActuator:example01",
  "type": "HealthActuator",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW"
}
```

</details>

#### HealthActuator NGSI-v2 normalized Example

Here is an example of a HealthActuator in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:HealthActuator:example01",
  "type": "HealthActuator",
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
  }
}
```

</details>

#### HealthActuator NGSI-LD key-values Example

Here is an example of a HealthActuator in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:HealthActuator:example01",
  "type": "HealthActuator",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/HealthActuator/context.jsonld"
  ]
}
```

</details>

#### HealthActuator NGSI-LD normalized Example

Here is an example of a HealthActuator in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:HealthActuator:example01",
  "type": "HealthActuator",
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
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/HealthActuator/context.jsonld"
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

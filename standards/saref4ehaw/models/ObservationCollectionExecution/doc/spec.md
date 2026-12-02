<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ObservationCollectionExecution
======================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4ehaw)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ehaw/ObservationCollectionExecution. Execution consisting in collecting observations made by Device (e.g. Sensor, Wearable, ECG Device...) (ttl rdfs:comment). subClassOf saref:ProcedureExecution. Note: ETSI TS 103 410-8 clause 4.3.2's worked ECG example additionally uses a closely related but differently-named s4ehaw:ObservationCollectionSession (not declared as a separate class in the published ttl) for a single recording session instance -- treated here as the same concept / a session instance of this class.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ObservationCollectionExecution'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `madeBy[uri]`: Links to the person (HealthActor) or the Device (HealthDevice) that made the observation collection execution -- polymorphic, whichever made the observation. Reused SAREF core property; ttl's own rdfs:comment explicitly instructs 'Use saref:madeBy to link to the person or the Device that made it.'. Model: [https://saref.etsi.org/core/madeBy](https://saref.etsi.org/core/madeBy)
- `observes[uri]`: Links to the Patient being observed. Reused SAREF core property; ttl comment: 'Use saref:observes to link to the patient.'. Model: [https://saref.etsi.org/core/observes](https://saref.etsi.org/core/observes)
- `hasResult[uri]`: Links to the result, an external/unmodeled 'ObservationCollection' concept outside this candidate's class scope. Reused SAREF core property; ttl comment: 'Use saref:hasResult to link to the result, an ObservationCollection.'. Model: [https://saref.etsi.org/core/hasResult](https://saref.etsi.org/core/hasResult)
- `hasPrecondition[string]`: Links a command or operation to the conditions that are imposed over its inputs to be successfully invoked. Given as free text here, or as a Relationship URI if pointing to a described precondition resource. ttl-confirmed, domain is a union including saref:ProcedureExecution (ObservationCollectionExecution's own declared superclass). Model: [https://saref.etsi.org/saref4ehaw/hasPrecondition](https://saref.etsi.org/saref4ehaw/hasPrecondition)
- `hasEffect[string]`: Links a command or operation to the effect of invoking it. Can be an alert, nothing, an activation of another process... Given as free text here, or as a Relationship URI. ttl-confirmed, same domain-union reasoning as hasPrecondition. Model: [https://saref.etsi.org/saref4ehaw/hasEffect](https://saref.etsi.org/saref4ehaw/hasEffect)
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
ObservationCollectionExecution:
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
      - ObservationCollectionExecution
      description: NGSI-LD Entity type. It must be equal to 'ObservationCollectionExecution'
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
    madeBy:
      type: string
      format: uri
      description: Links to the person (HealthActor) or the Device (HealthDevice) that made the observation collection execution -- polymorphic, whichever made the observation. Reused SAREF core property; ttl's own rdfs:comment explicitly instructs 'Use saref:madeBy to link to the person or the Device that made it.'
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/core/madeBy
    observes:
      type: string
      format: uri
      description: 'Links to the Patient being observed. Reused SAREF core property; ttl comment: ''Use saref:observes to link to the patient.'''
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/core/observes
    hasResult:
      type: string
      format: uri
      description: 'Links to the result, an external/unmodeled ''ObservationCollection'' concept outside this candidate''s class scope. Reused SAREF core property; ttl comment: ''Use saref:hasResult to link to the result, an ObservationCollection.'''
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/core/hasResult
    hasPrecondition:
      type: string
      description: Links a command or operation to the conditions that are imposed over its inputs to be successfully invoked. Given as free text here, or as a Relationship URI if pointing to a described precondition resource. ttl-confirmed, domain is a union including saref:ProcedureExecution (ObservationCollectionExecution's own declared superclass).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/hasPrecondition
    hasEffect:
      type: string
      description: Links a command or operation to the effect of invoking it. Can be an alert, nothing, an activation of another process... Given as free text here, or as a Relationship URI. ttl-confirmed, same domain-union reasoning as hasPrecondition.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/hasEffect
  type: object
  description: 'https://saref.etsi.org/saref4ehaw/ObservationCollectionExecution. Execution consisting in collecting observations made by Device (e.g. Sensor, Wearable, ECG Device...) (ttl rdfs:comment). subClassOf saref:ProcedureExecution. Note: ETSI TS 103 410-8 clause 4.3.2''s worked ECG example additionally uses a closely related but differently-named s4ehaw:ObservationCollectionSession (not declared as a separate class in the published ttl) for a single recording session instance -- treated here as the same concept / a session instance of this class.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4EHAW,eHealth,Observation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/ObservationCollectionExecution/schema.json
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

#### ObservationCollectionExecution NGSI-v2 key-values Example

Here is an example of a ObservationCollectionExecution in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ObservationCollectionExecution:example01",
  "type": "ObservationCollectionExecution",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "madeBy": "urn:ngsi-ld:HealthDevice:example01",
  "observes": "urn:ngsi-ld:Patient:example01",
  "hasResult": "urn:ngsi-ld:ObservationCollection:example01",
  "hasPrecondition": "Device must be attached and battery level above 10 percent",
  "hasEffect": "Generates an alert if heart rate exceeds 120 bpm"
}
```

</details>

#### ObservationCollectionExecution NGSI-v2 normalized Example

Here is an example of a ObservationCollectionExecution in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ObservationCollectionExecution:example01",
  "type": "ObservationCollectionExecution",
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
  "madeBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:HealthDevice:example01"
  },
  "observes": {
    "type": "URL",
    "value": "urn:ngsi-ld:Patient:example01"
  },
  "hasResult": {
    "type": "URL",
    "value": "urn:ngsi-ld:ObservationCollection:example01"
  },
  "hasPrecondition": {
    "type": "Text",
    "value": "Device must be attached and battery level above 10 percent"
  },
  "hasEffect": {
    "type": "Text",
    "value": "Generates an alert if heart rate exceeds 120 bpm"
  }
}
```

</details>

#### ObservationCollectionExecution NGSI-LD key-values Example

Here is an example of a ObservationCollectionExecution in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ObservationCollectionExecution:example01",
  "type": "ObservationCollectionExecution",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "madeBy": "urn:ngsi-ld:HealthDevice:example01",
  "observes": "urn:ngsi-ld:Patient:example01",
  "hasResult": "urn:ngsi-ld:ObservationCollection:example01",
  "hasPrecondition": "Device must be attached and battery level above 10 percent",
  "hasEffect": "Generates an alert if heart rate exceeds 120 bpm",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/ObservationCollectionExecution/context.jsonld"
  ]
}
```

</details>

#### ObservationCollectionExecution NGSI-LD normalized Example

Here is an example of a ObservationCollectionExecution in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ObservationCollectionExecution:example01",
  "type": "ObservationCollectionExecution",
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
  "madeBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:HealthDevice:example01"
  },
  "observes": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Patient:example01"
  },
  "hasResult": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ObservationCollection:example01"
  },
  "hasPrecondition": {
    "type": "Property",
    "value": "Device must be attached and battery level above 10 percent"
  },
  "hasEffect": {
    "type": "Property",
    "value": "Generates an alert if heart rate exceeds 120 bpm"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/ObservationCollectionExecution/context.jsonld"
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

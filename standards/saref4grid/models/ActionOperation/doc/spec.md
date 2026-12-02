<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ActionOperation
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4grid)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4grid/ActionOperation. This class is the means of an action service to communicate in a procedure-type manner over the network (i.e. transmit data to/from other devices). It is the machine-interpretable exposure of a human-understandable Command to a network. Subclass of saref:Operation (core SAREF). The specification's own worked examples (Figures 39-41) show an ActionOperation carrying a SimpleActionOperationInput or ComplexActionOperationInput, mirroring the hasInput pattern explicitly restricted (cardinality 1) on GetOperation/SetOperation; SAREF4GRID's OWL file does not carry an equivalent explicit local cardinality restriction for this particular class, but the relationship is included here for completeness since it is used identically in practice.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ActionOperation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasInput[uri]`: Relationship (saref:hasInput, core SAREF). The input parameter needed to execute the action (a SimpleActionOperationInput or ComplexActionOperationInput).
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
ActionOperation:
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
      - ActionOperation
      description: NGSI-LD Entity type. It must be equal to 'ActionOperation'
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
    hasInput:
      type: string
      format: uri
      description: Relationship (saref:hasInput, core SAREF). The input parameter needed to execute the action (a SimpleActionOperationInput or ComplexActionOperationInput).
  type: object
  description: https://saref.etsi.org/saref4grid/ActionOperation. This class is the means of an action service to communicate in a procedure-type manner over the network (i.e. transmit data to/from other devices). It is the machine-interpretable exposure of a human-understandable Command to a network. Subclass of saref:Operation (core SAREF). The specification's own worked examples (Figures 39-41) show an ActionOperation carrying a SimpleActionOperationInput or ComplexActionOperationInput, mirroring the hasInput pattern explicitly restricted (cardinality 1) on GetOperation/SetOperation; SAREF4GRID's OWL file does not carry an equivalent explicit local cardinality restriction for this particular class, but the relationship is included here for completeness since it is used identically in practice.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4GRID,SmartGrid,COSEM,RemoteControl
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/ActionOperation/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4grid
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### ActionOperation NGSI-v2 key-values Example

Here is an example of a ActionOperation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ActionOperation:001",
  "type": "ActionOperation",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "hasInput": "urn:ngsi-ld:CosemOperationInput:DisconnectActionInput"
}
```

</details>

#### ActionOperation NGSI-v2 normalized Example

Here is an example of a ActionOperation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ActionOperation:001",
  "type": "ActionOperation",
  "dateCreated": {
    "type": "DateTime",
    "value": "2024-06-05T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2025-04-25T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4grid/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "ETSI"
  },
  "hasInput": {
    "type": "URL",
    "value": "urn:ngsi-ld:CosemOperationInput:DisconnectActionInput"
  }
}
```

</details>

#### ActionOperation NGSI-LD key-values Example

Here is an example of a ActionOperation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ActionOperation:001",
  "type": "ActionOperation",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "hasInput": "urn:ngsi-ld:CosemOperationInput:DisconnectActionInput",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/ActionOperation/context.jsonld"
  ]
}
```

</details>

#### ActionOperation NGSI-LD normalized Example

Here is an example of a ActionOperation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ActionOperation:001",
  "type": "ActionOperation",
  "dateCreated": {
    "type": "Property",
    "value": "2024-06-05T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2025-04-25T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4grid/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "ETSI"
  },
  "hasInput": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CosemOperationInput:DisconnectActionInput"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/ActionOperation/context.jsonld"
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

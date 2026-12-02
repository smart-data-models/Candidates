<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: QuantityKind
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **http://qudt.org/schema/qudt/QuantityKind. A Quantity Kind is any observable property that can be measured and quantified numerically (e.g. length, mass, time, force, energy, power, electric charge). Abstract root class per the source ontology, imported from the QUDT vocabulary, with 7 documented subclasses (Frequency, MemorySize, Power, DataRate, Time, LostPackets, SLATargetPercentile); included here per the full-ontology translation scope. Note: like Frequency and Power, this class's own IRI is in the external QUDT namespace (qudt.org), not w3id.org/gaia-x.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'QuantityKind'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `applicableUnit[string]`: Unit of the physical quantity of the class, per QUDT.
- `quantityValue[number]`: Measurement of an observable property of a particular object, event, or physical system.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `applicableUnit`
- `id`
- `quantityValue`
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
QuantityKind:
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
      - QuantityKind
      description: NGSI-LD Entity type. It must be equal to 'QuantityKind'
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
    applicableUnit:
      type: string
      description: Unit of the physical quantity of the class, per QUDT.
      x-ngsi:
        type: Property
    quantityValue:
      type: number
      description: Measurement of an observable property of a particular object, event, or physical system.
      x-ngsi:
        type: Property
  type: object
  description: 'http://qudt.org/schema/qudt/QuantityKind. A Quantity Kind is any observable property that can be measured and quantified numerically (e.g. length, mass, time, force, energy, power, electric charge). Abstract root class per the source ontology, imported from the QUDT vocabulary, with 7 documented subclasses (Frequency, MemorySize, Power, DataRate, Time, LostPackets, SLATargetPercentile); included here per the full-ontology translation scope. Note: like Frequency and Power, this class''s own IRI is in the external QUDT namespace (qudt.org), not w3id.org/gaia-x.'
  required:
  - id
  - type
  - applicableUnit
  - quantityValue
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Measurement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/QuantityKind/schema.json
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

#### QuantityKind NGSI-v2 key-values Example

Here is an example of a QuantityKind in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QuantityKind:001",
  "type": "QuantityKind",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/QuantityKind/",
  "dataProvider": "Gaia-X AISBL",
  "applicableUnit": "MilliSEC",
  "quantityValue": 25.4
}
```

</details>

#### QuantityKind NGSI-v2 normalized Example

Here is an example of a QuantityKind in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QuantityKind:001",
  "type": "QuantityKind",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/QuantityKind/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "applicableUnit": {
    "type": "Text",
    "value": "MilliSEC"
  },
  "quantityValue": {
    "type": "Number",
    "value": 25.4
  }
}
```

</details>

#### QuantityKind NGSI-LD key-values Example

Here is an example of a QuantityKind in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QuantityKind:001",
  "type": "QuantityKind",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/QuantityKind/",
  "dataProvider": "Gaia-X AISBL",
  "applicableUnit": "MilliSEC",
  "quantityValue": 25.4,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/QuantityKind/context.jsonld"
  ]
}
```

</details>

#### QuantityKind NGSI-LD normalized Example

Here is an example of a QuantityKind in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QuantityKind:001",
  "type": "QuantityKind",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/QuantityKind/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "applicableUnit": {
    "type": "Property",
    "value": "MilliSEC"
  },
  "quantityValue": {
    "type": "Property",
    "value": 25.4
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/QuantityKind/context.jsonld"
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

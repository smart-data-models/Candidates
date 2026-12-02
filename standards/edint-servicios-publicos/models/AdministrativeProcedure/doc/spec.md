<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AdministrativeProcedure
===============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Formal process followed by a public administration to manage, evaluate, and resolve a request, case, or administrative action (edintserpub:AdministrativeProcedure). NOTE: same tooling artifact as PublicService -- the source ontology's own class declaration uses a malformed IRI (owlapi/turtle# namespace); this entity uses the real servicios-publicos# IRI confirmed by the property domains and the source's own real example data.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AdministrativeProcedure'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `typeProcedure[string]`: The type or category that classifies the procedure according to its processing characteristics, from the AdministrativeProcedureType controlled vocabulary (edintserpub:typeProcedure).
- `resolutionPeriod[string]`: The expected or established period of time required to resolve the procedure, as an ISO 8601 duration, e.g. 'P3M' (edintserpub:resolutionPeriod).
- `stateProcedure[string]`: The current state of the resolution process -- e.g. not started, in progress, resolved, closed (edintserpub:stateProcedure). The source ontology does not constrain this to a controlled vocabulary; kept as an open string, matching the real example's own free-text value ('Abierto').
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
AdministrativeProcedure:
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
      - AdministrativeProcedure
      description: NGSI-LD Entity type. It must be equal to 'AdministrativeProcedure'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    name:
      type: string
      description: Name of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/name
    alternateName:
      type: string
      description: An alternative name for this item.
      x-ngsi:
        type: Property
        model: https://schema.org/alternateName
    description:
      type: string
      description: Description of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/description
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
    seeAlso:
      type: array
      items:
        type: string
        format: uri
      description: list of uri pointing to additional resources about the item.
      x-ngsi:
        type: Property
        model: https://schema.org/URL
    typeProcedure:
      type: string
      enum:
      - solicitud
      - comunicacion
      - declaracionResponsable
      - autorizacionLicencia
      - inscripcionRegistro
      - pagoTributo
      - quejaReclamacion
      - recursoAlegacion
      - certificado
      description: The type or category that classifies the procedure according to its processing characteristics, from the AdministrativeProcedureType controlled vocabulary (edintserpub:typeProcedure).
      x-ngsi:
        type: Property
    resolutionPeriod:
      type: string
      description: The expected or established period of time required to resolve the procedure, as an ISO 8601 duration, e.g. 'P3M' (edintserpub:resolutionPeriod).
      x-ngsi:
        type: Property
    stateProcedure:
      type: string
      description: The current state of the resolution process -- e.g. not started, in progress, resolved, closed (edintserpub:stateProcedure). The source ontology does not constrain this to a controlled vocabulary; kept as an open string, matching the real example's own free-text value ('Abierto').
      x-ngsi:
        type: Property
  type: object
  description: 'Formal process followed by a public administration to manage, evaluate, and resolve a request, case, or administrative action (edintserpub:AdministrativeProcedure). NOTE: same tooling artifact as PublicService -- the source ontology''s own class declaration uses a malformed IRI (owlapi/turtle# namespace); this entity uses the real servicios-publicos# IRI confirmed by the property domains and the source''s own real example data.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,SmartCities
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-servicios-publicos/models/AdministrativeProcedure/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### AdministrativeProcedure NGSI-v2 key-values Example

Here is an example of a AdministrativeProcedure in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AdministrativeProcedure:ProcedimientoLicenciaObraMenor",
  "type": "AdministrativeProcedure",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-servicios-publicos",
  "typeProcedure": "autorizacionLicencia",
  "resolutionPeriod": "P3M",
  "stateProcedure": "Abierto"
}
```

</details>

#### AdministrativeProcedure NGSI-v2 normalized Example

Here is an example of a AdministrativeProcedure in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AdministrativeProcedure:ProcedimientoLicenciaObraMenor",
  "type": "AdministrativeProcedure",
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-servicios-publicos"
  },
  "typeProcedure": {
    "type": "Text",
    "value": "autorizacionLicencia"
  },
  "resolutionPeriod": {
    "type": "Text",
    "value": "P3M"
  },
  "stateProcedure": {
    "type": "Text",
    "value": "Abierto"
  }
}
```

</details>

#### AdministrativeProcedure NGSI-LD key-values Example

Here is an example of a AdministrativeProcedure in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AdministrativeProcedure:ProcedimientoLicenciaObraMenor",
  "type": "AdministrativeProcedure",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-servicios-publicos",
  "typeProcedure": "autorizacionLicencia",
  "resolutionPeriod": "P3M",
  "stateProcedure": "Abierto",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-servicios-publicos/models/AdministrativeProcedure/context.jsonld"
  ]
}
```

</details>

#### AdministrativeProcedure NGSI-LD normalized Example

Here is an example of a AdministrativeProcedure in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AdministrativeProcedure:ProcedimientoLicenciaObraMenor",
  "type": "AdministrativeProcedure",
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-servicios-publicos"
  },
  "typeProcedure": {
    "type": "Property",
    "value": "autorizacionLicencia"
  },
  "resolutionPeriod": {
    "type": "Property",
    "value": "P3M"
  },
  "stateProcedure": {
    "type": "Property",
    "value": "Abierto"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-servicios-publicos/models/AdministrativeProcedure/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Luminaria
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Lighting apparatus that houses, directs and filters the light from the lamp. A streetlight can have multiple luminaires, e.g. LED+DISCHARGE (edintalu:Luminaria).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Luminaria'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `modeloLuminaria[uri]`: Reference to the luminaire's catalog model, optional (edintalu:modeloLuminaria).
- `tieneLampara[uri]`: The Lampara housed in this luminaire -- exactly one (edintalu:tieneLampara).
- `tipoLuminaria[string]`: Type of luminaire (edintalu:tipoLuminaria).
- `flujoHemisfericoSuperior[number]`: Upper hemisphere flux (FHS/ULOR) of the luminaire, in percent -- key for REEAE compliance in zones E1-E4 (edintalu:flujoHemisfericoSuperior). The source expresses this as a qudt:QuantityValue; simplified here to a plain number in the unit stated (percent).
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
Luminaria:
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
      - Luminaria
      description: NGSI-LD Entity type. It must be equal to 'Luminaria'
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
    modeloLuminaria:
      type: string
      format: uri
      description: Reference to the luminaire's catalog model, optional (edintalu:modeloLuminaria).
      x-ngsi:
        type: Relationship
    tieneLampara:
      type: string
      format: uri
      description: The Lampara housed in this luminaire -- exactly one (edintalu:tieneLampara).
      x-ngsi:
        type: Relationship
    tipoLuminaria:
      type: string
      enum:
      - viaria
      - proyector
      - empotrado-pared
      - baliza
      - artistica
      - colgante
      - suspension
      - techo
      description: Type of luminaire (edintalu:tipoLuminaria).
      x-ngsi:
        type: Property
    flujoHemisfericoSuperior:
      type: number
      description: Upper hemisphere flux (FHS/ULOR) of the luminaire, in percent -- key for REEAE compliance in zones E1-E4 (edintalu:flujoHemisfericoSuperior). The source expresses this as a qudt:QuantityValue; simplified here to a plain number in the unit stated (percent).
      x-ngsi:
        type: Property
  type: object
  description: Lighting apparatus that houses, directs and filters the light from the lamp. A streetlight can have multiple luminaires, e.g. LED+DISCHARGE (edintalu:Luminaria).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure,Energy
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-alumbrado-publico/models/Luminaria/schema.json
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

#### Luminaria NGSI-v2 key-values Example

Here is an example of a Luminaria in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Luminaria:madrid-001",
  "type": "Luminaria",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-alumbrado-publico",
  "modeloLuminaria": "urn:ngsi-ld:ModeloLuminaria:GLED001",
  "tieneLampara": "urn:ngsi-ld:Lampara:madrid-001"
}
```

</details>

#### Luminaria NGSI-v2 normalized Example

Here is an example of a Luminaria in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Luminaria:madrid-001",
  "type": "Luminaria",
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-alumbrado-publico"
  },
  "modeloLuminaria": {
    "type": "URL",
    "value": "urn:ngsi-ld:ModeloLuminaria:GLED001"
  },
  "tieneLampara": {
    "type": "URL",
    "value": "urn:ngsi-ld:Lampara:madrid-001"
  }
}
```

</details>

#### Luminaria NGSI-LD key-values Example

Here is an example of a Luminaria in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Luminaria:madrid-001",
  "type": "Luminaria",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-alumbrado-publico",
  "modeloLuminaria": "urn:ngsi-ld:ModeloLuminaria:GLED001",
  "tieneLampara": "urn:ngsi-ld:Lampara:madrid-001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-alumbrado-publico/models/Luminaria/context.jsonld"
  ]
}
```

</details>

#### Luminaria NGSI-LD normalized Example

Here is an example of a Luminaria in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Luminaria:madrid-001",
  "type": "Luminaria",
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-alumbrado-publico"
  },
  "modeloLuminaria": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ModeloLuminaria:GLED001"
  },
  "tieneLampara": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Lampara:madrid-001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-alumbrado-publico/models/Luminaria/context.jsonld"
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

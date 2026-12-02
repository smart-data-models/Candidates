<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Lampara
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Light source: bulb, LED module or converter of electrical energy into light. Each luminaire houses exactly one lamp (edintalu:Lampara). Includes photometric properties and rated life.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Lampara'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `tipoLampara[string]`: Type of lamp (edintalu:tipoLampara).
- `potenciaNominal[number]`: Nominal power of the lamp, in watts (edintalu:potenciaNominal). The source expresses this as a qudt:QuantityValue; simplified here to a plain number.
- `flujoLuminoso[number]`: Luminous flux of the lamp, in lumens (edintalu:flujoLuminoso). Simplified from a qudt:QuantityValue, as above.
- `intensidadLuminica[number]`: Luminous intensity of the lamp, in candelas (edintalu:intensidadLuminica). Simplified from a qudt:QuantityValue, as above.
- `temperaturaColor[number]`: Correlated color temperature (CCT) of the lamp, in kelvin (edintalu:temperaturaColor). Simplified from a qudt:QuantityValue, as above.
- `vidaUtilL70[number]`: Rated life of the lamp at 70% maintained flux, in hours (edintalu:vidaUtilL70). Simplified from a qudt:QuantityValue, as above.
- `vidaUtilL80[number]`: Rated life of the lamp at 80% maintained flux, in hours (edintalu:vidaUtilL80). Simplified from a qudt:QuantityValue, as above.
- `eficaciaLuminosa[number]`: Luminous efficacy of the lamp, in lumens per watt (edintalu:eficaciaLuminosa).
- `indiceReproduccionCromatica[number]`: Color rendering index (CRI) of the lamp, 0-100 (edintalu:indiceReproduccionCromatica).
- `fechaInstalacion[date-time]`: Installation date of the lamp (edintalu:fechaInstalacion).
- `modeloBombilla[string]`: Code or model of the bulb (edintalu:modeloBombilla).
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
Lampara:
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
      - Lampara
      description: NGSI-LD Entity type. It must be equal to 'Lampara'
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
    tipoLampara:
      type: string
      enum:
      - led
      - descarga
      - vapor-sodio-alta-presion
      - vapor-sodio-baja-presion
      - vapor-mercurio
      - halogenuro-metalico
      - led-descarga
      - incandescente
      - halogen
      - fluorescente
      - induccion
      - sin-lampara
      description: Type of lamp (edintalu:tipoLampara).
      x-ngsi:
        type: Property
    potenciaNominal:
      type: number
      description: Nominal power of the lamp, in watts (edintalu:potenciaNominal). The source expresses this as a qudt:QuantityValue; simplified here to a plain number.
      x-ngsi:
        type: Property
    flujoLuminoso:
      type: number
      description: Luminous flux of the lamp, in lumens (edintalu:flujoLuminoso). Simplified from a qudt:QuantityValue, as above.
      x-ngsi:
        type: Property
    intensidadLuminica:
      type: number
      description: Luminous intensity of the lamp, in candelas (edintalu:intensidadLuminica). Simplified from a qudt:QuantityValue, as above.
      x-ngsi:
        type: Property
    temperaturaColor:
      type: number
      description: Correlated color temperature (CCT) of the lamp, in kelvin (edintalu:temperaturaColor). Simplified from a qudt:QuantityValue, as above.
      x-ngsi:
        type: Property
    vidaUtilL70:
      type: number
      description: Rated life of the lamp at 70% maintained flux, in hours (edintalu:vidaUtilL70). Simplified from a qudt:QuantityValue, as above.
      x-ngsi:
        type: Property
    vidaUtilL80:
      type: number
      description: Rated life of the lamp at 80% maintained flux, in hours (edintalu:vidaUtilL80). Simplified from a qudt:QuantityValue, as above.
      x-ngsi:
        type: Property
    eficaciaLuminosa:
      type: number
      description: Luminous efficacy of the lamp, in lumens per watt (edintalu:eficaciaLuminosa).
      x-ngsi:
        type: Property
    indiceReproduccionCromatica:
      type: number
      description: Color rendering index (CRI) of the lamp, 0-100 (edintalu:indiceReproduccionCromatica).
      x-ngsi:
        type: Property
    fechaInstalacion:
      type: string
      format: date-time
      description: Installation date of the lamp (edintalu:fechaInstalacion).
      x-ngsi:
        type: Property
    modeloBombilla:
      type: string
      description: Code or model of the bulb (edintalu:modeloBombilla).
      x-ngsi:
        type: Property
  type: object
  description: 'Light source: bulb, LED module or converter of electrical energy into light. Each luminaire houses exactly one lamp (edintalu:Lampara). Includes photometric properties and rated life.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure,Energy
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-alumbrado-publico/models/Lampara/schema.json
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

#### Lampara NGSI-v2 key-values Example

Here is an example of a Lampara in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Lampara:madrid-001",
  "type": "Lampara",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-alumbrado-publico",
  "tipoLampara": "led",
  "modeloBombilla": "GLED001"
}
```

</details>

#### Lampara NGSI-v2 normalized Example

Here is an example of a Lampara in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Lampara:madrid-001",
  "type": "Lampara",
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-alumbrado-publico"
  },
  "tipoLampara": {
    "type": "Text",
    "value": "led"
  },
  "modeloBombilla": {
    "type": "Text",
    "value": "GLED001"
  }
}
```

</details>

#### Lampara NGSI-LD key-values Example

Here is an example of a Lampara in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Lampara:madrid-001",
  "type": "Lampara",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-alumbrado-publico",
  "tipoLampara": "led",
  "modeloBombilla": "GLED001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-alumbrado-publico/models/Lampara/context.jsonld"
  ]
}
```

</details>

#### Lampara NGSI-LD normalized Example

Here is an example of a Lampara in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Lampara:madrid-001",
  "type": "Lampara",
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-alumbrado-publico"
  },
  "tipoLampara": {
    "type": "Property",
    "value": "led"
  },
  "modeloBombilla": {
    "type": "Property",
    "value": "GLED001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-alumbrado-publico/models/Lampara/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CadastralConstruction
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Building or construction registered on a cadastral property: area, use, construction characteristics, and renovations (edintcat:CadastralConstruction, subclass of geosparql:Feature). Located on exactly one cadastral property.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CadastralConstruction'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `onCadastralProperty[uri]`: The CadastralProperty this construction is located on (edintcat:onCadastralProperty).
- `hasUse[string]`: Primary use of the construction, from the Uso controlled vocabulary (edintcat:hasUse).
- `hasRenovation[array]`: Renovation event(s) this construction has undergone (edintcat:hasRenovation).
- `constructionYear[string]`: Year the building was constructed (edintcat:constructionYear), xsd:gYear, e.g. '2012'.
- `staircase[string]`: Staircase identifier for the construction unit within a building (edintcat:staircase).
- `floor[string]`: Floor level identifier, can include basement levels like '-1', '-2' (edintcat:floor).
- `door[string]`: Door or unit identifier within a floor and staircase (edintcat:door).
- `supportPercentage[number]`: Percentage of the construction area considered support area / common elements (edintcat:supportPercentage).
- `hasGeometry[uri]`: Reference to the construction's geometry, typically carrying its area (geosparql:hasGeometry); see CadastralParcel.hasGeometry for the modeling rationale.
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
CadastralConstruction:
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
      - CadastralConstruction
      description: NGSI-LD Entity type. It must be equal to 'CadastralConstruction'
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
    onCadastralProperty:
      type: string
      format: uri
      description: The CadastralProperty this construction is located on (edintcat:onCadastralProperty).
      x-ngsi:
        type: Relationship
    hasUse:
      type: string
      enum:
      - Residential
      - Industrial
      - Offices
      - Commercial
      - Sports
      - Entertainment
      - LeisureHospitality
      - Healthcare
      - Cultural
      - Religious
      - Educational
      - Singular
      - StorageParking
      - GreenSpace
      - Agricultural
      description: Primary use of the construction, from the Uso controlled vocabulary (edintcat:hasUse).
      x-ngsi:
        type: Property
    hasRenovation:
      type: array
      items:
        type: string
        format: uri
      description: Renovation event(s) this construction has undergone (edintcat:hasRenovation).
      x-ngsi:
        type: Relationship
    constructionYear:
      type: string
      description: Year the building was constructed (edintcat:constructionYear), xsd:gYear, e.g. '2012'.
      x-ngsi:
        type: Property
    staircase:
      type: string
      description: Staircase identifier for the construction unit within a building (edintcat:staircase).
      x-ngsi:
        type: Property
    floor:
      type: string
      description: Floor level identifier, can include basement levels like '-1', '-2' (edintcat:floor).
      x-ngsi:
        type: Property
    door:
      type: string
      description: Door or unit identifier within a floor and staircase (edintcat:door).
      x-ngsi:
        type: Property
    supportPercentage:
      type: number
      description: Percentage of the construction area considered support area / common elements (edintcat:supportPercentage).
      x-ngsi:
        type: Property
    hasGeometry:
      type: string
      format: uri
      description: Reference to the construction's geometry, typically carrying its area (geosparql:hasGeometry); see CadastralParcel.hasGeometry for the modeling rationale.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Building or construction registered on a cadastral property: area, use, construction characteristics, and renovations (edintcat:CadastralConstruction, subclass of geosparql:Feature). Located on exactly one cadastral property.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/CadastralConstruction/schema.json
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

#### CadastralConstruction NGSI-v2 key-values Example

Here is an example of a CadastralConstruction in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CadastralConstruction:3-n2-01",
  "type": "CadastralConstruction",
  "name": "ALMACEN 3/-2/01",
  "source": "https://www.sedecatastro.gob.es",
  "onCadastralProperty": "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO",
  "hasUse": "StorageParking",
  "constructionYear": "2012",
  "staircase": "3",
  "floor": "-2",
  "door": "01"
}
```

</details>

#### CadastralConstruction NGSI-v2 normalized Example

Here is an example of a CadastralConstruction in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CadastralConstruction:3-n2-01",
  "type": "CadastralConstruction",
  "name": {
    "type": "Text",
    "value": "ALMACEN 3/-2/01"
  },
  "source": {
    "type": "URL",
    "value": "https://www.sedecatastro.gob.es"
  },
  "onCadastralProperty": {
    "type": "URL",
    "value": "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO"
  },
  "hasUse": {
    "type": "Text",
    "value": "StorageParking"
  },
  "constructionYear": {
    "type": "Text",
    "value": "2012"
  },
  "staircase": {
    "type": "Text",
    "value": "3"
  },
  "floor": {
    "type": "Text",
    "value": "-2"
  },
  "door": {
    "type": "Text",
    "value": "01"
  }
}
```

</details>

#### CadastralConstruction NGSI-LD key-values Example

Here is an example of a CadastralConstruction in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CadastralConstruction:3-n2-01",
  "type": "CadastralConstruction",
  "name": "ALMACEN 3/-2/01",
  "source": "https://www.sedecatastro.gob.es",
  "onCadastralProperty": "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO",
  "hasUse": "StorageParking",
  "constructionYear": "2012",
  "staircase": "3",
  "floor": "-2",
  "door": "01",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/CadastralConstruction/context.jsonld"
  ]
}
```

</details>

#### CadastralConstruction NGSI-LD normalized Example

Here is an example of a CadastralConstruction in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CadastralConstruction:3-n2-01",
  "type": "CadastralConstruction",
  "name": {
    "type": "Property",
    "value": "ALMACEN 3/-2/01"
  },
  "source": {
    "type": "Relationship",
    "object": "https://www.sedecatastro.gob.es"
  },
  "onCadastralProperty": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO"
  },
  "hasUse": {
    "type": "Property",
    "value": "StorageParking"
  },
  "constructionYear": {
    "type": "Property",
    "value": "2012"
  },
  "staircase": {
    "type": "Property",
    "value": "3"
  },
  "floor": {
    "type": "Property",
    "value": "-2"
  },
  "door": {
    "type": "Property",
    "value": "01"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/CadastralConstruction/context.jsonld"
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

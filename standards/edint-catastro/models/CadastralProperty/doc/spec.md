<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CadastralProperty
=========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Real estate property registered in the Cadastre: a premises, dwelling, or any independent use unit within a parcel (edintcat:CadastralProperty, subclass of geosparql:Feature). A cadastral property may have one or more constructions associated.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CadastralProperty'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `hasPropertyReference[uri]`: This property's PropertyReference (edintcat:hasPropertyReference).
- `onCadastralParcel[uri]`: The CadastralParcel this property is located on -- exactly one (edintcat:onCadastralParcel).
- `hasCadastralConstruction[array]`: The constructive unit(s) that make up this property (edintcat:hasCadastralConstruction).
- `hasClass[string]`: Classification of the property, from the Clase controlled vocabulary (edintcat:hasClass).
- `hasUse[string]`: Primary use of the property, from the Uso controlled vocabulary (edintcat:hasUse).
- `hasAddress[uri]`: The property's address (edintcat:hasAddress), in the external callejero:Portal vocabulary (not modeled by this candidate).
- `participation[number]`: Percentage of participation in common elements of the property (edintcat:participation).
- `hasHorizontalDivision[boolean]`: Whether the property is subject to horizontal division regime (edintcat:hasHorizontalDivision).
- `hasGeometry[uri]`: Reference to the property's geometry (geosparql:hasGeometry); see CadastralParcel.hasGeometry for the modeling rationale.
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
CadastralProperty:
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
      - CadastralProperty
      description: NGSI-LD Entity type. It must be equal to 'CadastralProperty'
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
    hasPropertyReference:
      type: string
      format: uri
      description: This property's PropertyReference (edintcat:hasPropertyReference).
      x-ngsi:
        type: Relationship
    onCadastralParcel:
      type: string
      format: uri
      description: The CadastralParcel this property is located on -- exactly one (edintcat:onCadastralParcel).
      x-ngsi:
        type: Relationship
    hasCadastralConstruction:
      type: array
      items:
        type: string
        format: uri
      description: The constructive unit(s) that make up this property (edintcat:hasCadastralConstruction).
      x-ngsi:
        type: Relationship
    hasClass:
      type: string
      enum:
      - Urban
      - Rural
      - BICES
      - BICES-A
      - BICES-B
      - BICES-C
      - BICES-D
      description: Classification of the property, from the Clase controlled vocabulary (edintcat:hasClass).
      x-ngsi:
        type: Property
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
      description: Primary use of the property, from the Uso controlled vocabulary (edintcat:hasUse).
      x-ngsi:
        type: Property
    hasAddress:
      type: string
      format: uri
      description: The property's address (edintcat:hasAddress), in the external callejero:Portal vocabulary (not modeled by this candidate).
      x-ngsi:
        type: Relationship
    participation:
      type: number
      description: Percentage of participation in common elements of the property (edintcat:participation).
      x-ngsi:
        type: Property
    hasHorizontalDivision:
      type: boolean
      description: Whether the property is subject to horizontal division regime (edintcat:hasHorizontalDivision).
      x-ngsi:
        type: Property
    hasGeometry:
      type: string
      format: uri
      description: Reference to the property's geometry (geosparql:hasGeometry); see CadastralParcel.hasGeometry for the modeling rationale.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Real estate property registered in the Cadastre: a premises, dwelling, or any independent use unit within a parcel (edintcat:CadastralProperty, subclass of geosparql:Feature). A cadastral property may have one or more constructions associated.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/CadastralProperty/schema.json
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

#### CadastralProperty NGSI-v2 key-values Example

Here is an example of a CadastralProperty in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO",
  "type": "CadastralProperty",
  "name": "Inmueble 0001UO",
  "source": "https://www.sedecatastro.gob.es",
  "hasPropertyReference": "urn:ngsi-ld:PropertyReference:8942103VK2793S0001UO",
  "onCadastralParcel": "urn:ngsi-ld:CadastralParcel:8942103VK2793",
  "hasCadastralConstruction": [
    "urn:ngsi-ld:CadastralConstruction:3-n2-01",
    "urn:ngsi-ld:CadastralConstruction:3-n2-02"
  ],
  "hasClass": "Urban",
  "hasUse": "Cultural",
  "participation": 100.0
}
```

</details>

#### CadastralProperty NGSI-v2 normalized Example

Here is an example of a CadastralProperty in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO",
  "type": "CadastralProperty",
  "name": {
    "type": "Text",
    "value": "Inmueble 0001UO"
  },
  "source": {
    "type": "URL",
    "value": "https://www.sedecatastro.gob.es"
  },
  "hasPropertyReference": {
    "type": "URL",
    "value": "urn:ngsi-ld:PropertyReference:8942103VK2793S0001UO"
  },
  "onCadastralParcel": {
    "type": "URL",
    "value": "urn:ngsi-ld:CadastralParcel:8942103VK2793"
  },
  "hasCadastralConstruction": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:CadastralConstruction:3-n2-01",
      "urn:ngsi-ld:CadastralConstruction:3-n2-02"
    ]
  },
  "hasClass": {
    "type": "Text",
    "value": "Urban"
  },
  "hasUse": {
    "type": "Text",
    "value": "Cultural"
  },
  "participation": {
    "type": "Number",
    "value": 100.0
  }
}
```

</details>

#### CadastralProperty NGSI-LD key-values Example

Here is an example of a CadastralProperty in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO",
  "type": "CadastralProperty",
  "name": "Inmueble 0001UO",
  "source": "https://www.sedecatastro.gob.es",
  "hasPropertyReference": "urn:ngsi-ld:PropertyReference:8942103VK2793S0001UO",
  "onCadastralParcel": "urn:ngsi-ld:CadastralParcel:8942103VK2793",
  "hasCadastralConstruction": [
    "urn:ngsi-ld:CadastralConstruction:3-n2-01",
    "urn:ngsi-ld:CadastralConstruction:3-n2-02"
  ],
  "hasClass": "Urban",
  "hasUse": "Cultural",
  "participation": 100.0,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/CadastralProperty/context.jsonld"
  ]
}
```

</details>

#### CadastralProperty NGSI-LD normalized Example

Here is an example of a CadastralProperty in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO",
  "type": "CadastralProperty",
  "name": {
    "type": "Property",
    "value": "Inmueble 0001UO"
  },
  "source": {
    "type": "Relationship",
    "object": "https://www.sedecatastro.gob.es"
  },
  "hasPropertyReference": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PropertyReference:8942103VK2793S0001UO"
  },
  "onCadastralParcel": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CadastralParcel:8942103VK2793"
  },
  "hasCadastralConstruction": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:CadastralConstruction:3-n2-01",
      "urn:ngsi-ld:CadastralConstruction:3-n2-02"
    ]
  },
  "hasClass": {
    "type": "Property",
    "value": "Urban"
  },
  "hasUse": {
    "type": "Property",
    "value": "Cultural"
  },
  "participation": {
    "type": "Property",
    "value": 100.0
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/CadastralProperty/context.jsonld"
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

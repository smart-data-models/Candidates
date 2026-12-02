<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CadastralParcel
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Basic unit of territorial division in the Spanish Cadastre: a plot of land delimited geographically, which may contain one or more cadastral properties (edintcat:CadastralParcel, subclass of geosparql:Feature).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CadastralParcel'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `hasParcelReference[uri]`: This parcel's ParcelReference (edintcat:hasParcelReference).
- `hasCadastralProperty[array]`: The CadastralProperty/properties this parcel contains, e.g. flats in a horizontal division (edintcat:hasCadastralProperty).
- `hasClass[string]`: Classification (urban/rural/special-characteristics) of the parcel, from the Clase controlled vocabulary (edintcat:hasClass).
- `hasAddress[uri]`: The parcel's address (edintcat:hasAddress), in the external callejero:Portal vocabulary (not modeled by this candidate).
- `hasGeometry[uri]`: Reference to the parcel's geometry (geosparql:hasGeometry). The source's own real examples represent this indirectly via a separate geo:Geometry resource carrying WKT and area, mirroring how this candidate family already treats large/complex geometries (e.g. edint-zona-regulatoria's RegulatedZone.hasGeometry) rather than inlining a GeoProperty.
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
CadastralParcel:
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
      - CadastralParcel
      description: NGSI-LD Entity type. It must be equal to 'CadastralParcel'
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
    hasParcelReference:
      type: string
      format: uri
      description: This parcel's ParcelReference (edintcat:hasParcelReference).
      x-ngsi:
        type: Relationship
    hasCadastralProperty:
      type: array
      items:
        type: string
        format: uri
      description: The CadastralProperty/properties this parcel contains, e.g. flats in a horizontal division (edintcat:hasCadastralProperty).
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
      description: Classification (urban/rural/special-characteristics) of the parcel, from the Clase controlled vocabulary (edintcat:hasClass).
      x-ngsi:
        type: Property
    hasAddress:
      type: string
      format: uri
      description: The parcel's address (edintcat:hasAddress), in the external callejero:Portal vocabulary (not modeled by this candidate).
      x-ngsi:
        type: Relationship
    hasGeometry:
      type: string
      format: uri
      description: Reference to the parcel's geometry (geosparql:hasGeometry). The source's own real examples represent this indirectly via a separate geo:Geometry resource carrying WKT and area, mirroring how this candidate family already treats large/complex geometries (e.g. edint-zona-regulatoria's RegulatedZone.hasGeometry) rather than inlining a GeoProperty.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Basic unit of territorial division in the Spanish Cadastre: a plot of land delimited geographically, which may contain one or more cadastral properties (edintcat:CadastralParcel, subclass of geosparql:Feature).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/CadastralParcel/schema.json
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

#### CadastralParcel NGSI-v2 key-values Example

Here is an example of a CadastralParcel in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CadastralParcel:8942103VK2793",
  "type": "CadastralParcel",
  "name": "Parcela 8942103VK2793",
  "source": "https://www.sedecatastro.gob.es",
  "hasParcelReference": "urn:ngsi-ld:ParcelReference:8942103VK2793",
  "hasCadastralProperty": [
    "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO"
  ],
  "hasClass": "Urban"
}
```

</details>

#### CadastralParcel NGSI-v2 normalized Example

Here is an example of a CadastralParcel in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CadastralParcel:8942103VK2793",
  "type": "CadastralParcel",
  "name": {
    "type": "Text",
    "value": "Parcela 8942103VK2793"
  },
  "source": {
    "type": "URL",
    "value": "https://www.sedecatastro.gob.es"
  },
  "hasParcelReference": {
    "type": "URL",
    "value": "urn:ngsi-ld:ParcelReference:8942103VK2793"
  },
  "hasCadastralProperty": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO"
    ]
  },
  "hasClass": {
    "type": "Text",
    "value": "Urban"
  }
}
```

</details>

#### CadastralParcel NGSI-LD key-values Example

Here is an example of a CadastralParcel in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CadastralParcel:8942103VK2793",
  "type": "CadastralParcel",
  "name": "Parcela 8942103VK2793",
  "source": "https://www.sedecatastro.gob.es",
  "hasParcelReference": "urn:ngsi-ld:ParcelReference:8942103VK2793",
  "hasCadastralProperty": [
    "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO"
  ],
  "hasClass": "Urban",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/CadastralParcel/context.jsonld"
  ]
}
```

</details>

#### CadastralParcel NGSI-LD normalized Example

Here is an example of a CadastralParcel in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CadastralParcel:8942103VK2793",
  "type": "CadastralParcel",
  "name": {
    "type": "Property",
    "value": "Parcela 8942103VK2793"
  },
  "source": {
    "type": "Relationship",
    "object": "https://www.sedecatastro.gob.es"
  },
  "hasParcelReference": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ParcelReference:8942103VK2793"
  },
  "hasCadastralProperty": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO"
    ]
  },
  "hasClass": {
    "type": "Property",
    "value": "Urban"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/CadastralParcel/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SupplyGrid
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC0-1.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A supply grid is a supply system of systematically connected artificial objects that can work as a supply system (oeo:OEO_00000200 'supply grid', Open Energy Ontology v2.14.0, definition verbatim; also 'grid', 'network'). Modelled generically: the specific OEO subclass (electricity grid, transmission grid, distribution grid, gas grid, heating grid, control area) is carried in oeoClass.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SupplyGrid'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: The name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: A description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `location[object]`: Geojson reference to the item. Point, LineString or Polygon (RFC 7946). Not an OEO term: OEO has no direct geometry on artificial objects, so the NGSI-LD core location is used.
  - `type[string]`
  - `coordinates[array]`
  - `bbox[array]`
- `areaServed[string]`: The geographic area where the grid provides service. Not an OEO term. Model: [https://schema.org/areaServed](https://schema.org/areaServed)
- `oeoClass[uri]`: The specific OEO class of this entity (rdf:type), as the class IRI. OEO v2.14.0 declares 7 classes in the 'supply grid' hierarchy (this class and all its subclasses), all allowed here: control area = oeo:OEO_00360004; distribution grid = oeo:OEO_00110020; electricity grid = oeo:OEO_00000143; gas grid = oeo:OEO_00020004; heating grid = oeo:OEO_00020005; supply grid = oeo:OEO_00000200; transmission grid = oeo:OEO_00110019.
- `hasPart[array]`: GridComponent entities that are part of this supply grid (BFO 'has part').
- `hasSource[array]`: Grid nodes (GridComponent) of this grid that work as entry points to the supply system (oeo:OEO_00000528 'has source').
- `hasSink[array]`: Grid nodes (GridComponent) of this grid that work as extraction points of the supply system (oeo:OEO_00000527 'has sink').
- `ratedVoltage[array]`: Rated voltage classes this grid operates on (oeo:OEO_00410068 subclasses: low, medium, high, extra high rated voltage).
- `gridOperator[array]`: Name(s) of the grid operator(s) (TSO/DSO) responsible for this object. Not an OEO term: OEO declares 'power plant operator' but no grid operator class.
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
SupplyGrid:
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
      - SupplyGrid
      description: NGSI-LD Entity type. It must be equal to 'SupplyGrid'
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
      description: A sequence of characters giving the original source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    name:
      type: string
      description: The name of this item.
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
      description: A description of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/description
    location:
      type: object
      description: 'Geojson reference to the item. Point, LineString or Polygon (RFC 7946). Not an OEO term: OEO has no direct geometry on artificial objects, so the NGSI-LD core location is used.'
      x-ngsi:
        type: GeoProperty
      required:
      - type
      - coordinates
      properties:
        type:
          type: string
          enum:
          - Point
          - LineString
          - Polygon
          - MultiPoint
          - MultiLineString
          - MultiPolygon
        coordinates:
          type: array
        bbox:
          type: array
          items:
            type: number
          minItems: 4
    areaServed:
      type: string
      description: The geographic area where the grid provides service. Not an OEO term.
      x-ngsi:
        type: Property
        model: https://schema.org/areaServed
    oeoClass:
      type: string
      format: uri
      enum:
      - https://openenergyplatform.org/ontology/oeo/OEO_00360004
      - https://openenergyplatform.org/ontology/oeo/OEO_00110020
      - https://openenergyplatform.org/ontology/oeo/OEO_00000143
      - https://openenergyplatform.org/ontology/oeo/OEO_00020004
      - https://openenergyplatform.org/ontology/oeo/OEO_00020005
      - https://openenergyplatform.org/ontology/oeo/OEO_00000200
      - https://openenergyplatform.org/ontology/oeo/OEO_00110019
      description: 'The specific OEO class of this entity (rdf:type), as the class IRI. OEO v2.14.0 declares 7 classes in the ''supply grid'' hierarchy (this class and all its subclasses), all allowed here: control area = oeo:OEO_00360004; distribution grid = oeo:OEO_00110020; electricity grid = oeo:OEO_00000143; gas grid = oeo:OEO_00020004; heating grid = oeo:OEO_00020005; supply grid = oeo:OEO_00000200; transmission grid = oeo:OEO_00110019.'
      x-ngsi:
        type: Relationship
    hasPart:
      type: array
      items:
        type: string
        format: uri
      description: GridComponent entities that are part of this supply grid (BFO 'has part').
      x-ngsi:
        type: Relationship
    hasSource:
      type: array
      items:
        type: string
        format: uri
      description: Grid nodes (GridComponent) of this grid that work as entry points to the supply system (oeo:OEO_00000528 'has source').
      x-ngsi:
        type: Relationship
    hasSink:
      type: array
      items:
        type: string
        format: uri
      description: Grid nodes (GridComponent) of this grid that work as extraction points of the supply system (oeo:OEO_00000527 'has sink').
      x-ngsi:
        type: Relationship
    ratedVoltage:
      type: array
      items:
        type: string
        format: uri
        enum:
        - https://openenergyplatform.org/ontology/oeo/OEO_00410073
        - https://openenergyplatform.org/ontology/oeo/OEO_00410072
        - https://openenergyplatform.org/ontology/oeo/OEO_00410070
        - https://openenergyplatform.org/ontology/oeo/OEO_00410071
      description: 'Rated voltage classes this grid operates on (oeo:OEO_00410068 subclasses: low, medium, high, extra high rated voltage).'
      x-ngsi:
        type: Relationship
    gridOperator:
      type: array
      items:
        type: string
      description: 'Name(s) of the grid operator(s) (TSO/DSO) responsible for this object. Not an OEO term: OEO declares ''power plant operator'' but no grid operator class.'
      x-ngsi:
        type: Property
  type: object
  description: 'A supply grid is a supply system of systematically connected artificial objects that can work as a supply system (oeo:OEO_00000200 ''supply grid'', Open Energy Ontology v2.14.0, definition verbatim; also ''grid'', ''network''). Modelled generically: the specific OEO subclass (electricity grid, transmission grid, distribution grid, gas grid, heating grid, control area) is carried in oeoClass.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: OpenEnergyOntology,OEO,Energy,Grid
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/SupplyGrid/schema.json
  x-license-url: https://spdx.org/licenses/CC0-1.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### SupplyGrid NGSI-v2 key-values Example

Here is an example of a SupplyGrid in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SupplyGrid:DE-TenneT-TransmissionGrid",
  "type": "SupplyGrid",
  "name": "TenneT transmission grid Germany",
  "description": "Extra-high-voltage electricity transmission grid operated by TenneT TSO GmbH in Germany.",
  "source": "Open Power System Data, conventional_power_plants_DE (network_operator and voltage columns)",
  "dataProvider": "Open Power System Data",
  "areaServed": "TenneT control area, Germany",
  "oeoClass": "https://openenergyplatform.org/ontology/oeo/OEO_00110019",
  "hasPart": ["urn:ngsi-ld:GridComponent:DE-TenneT-Irsching"],
  "hasSource": ["urn:ngsi-ld:GridComponent:DE-TenneT-Irsching"],
  "ratedVoltage": ["https://openenergyplatform.org/ontology/oeo/OEO_00410073"],
  "gridOperator": ["TenneT TSO GmbH"]
}
```

</details>

#### SupplyGrid NGSI-v2 normalized Example

Here is an example of a SupplyGrid in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SupplyGrid:DE-TenneT-TransmissionGrid",
  "type": "SupplyGrid",
  "name": {
    "type": "Text",
    "value": "TenneT transmission grid Germany"
  },
  "description": {
    "type": "Text",
    "value": "Extra-high-voltage electricity transmission grid operated by TenneT TSO GmbH in Germany."
  },
  "source": {
    "type": "Text",
    "value": "Open Power System Data, conventional_power_plants_DE (network_operator and voltage columns)"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Open Power System Data"
  },
  "areaServed": {
    "type": "Text",
    "value": "TenneT control area, Germany"
  },
  "oeoClass": {
    "type": "URL",
    "value": "https://openenergyplatform.org/ontology/oeo/OEO_00110019"
  },
  "hasPart": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching"
    ]
  },
  "hasSource": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching"
    ]
  },
  "ratedVoltage": {
    "type": "URL",
    "value": [
      "https://openenergyplatform.org/ontology/oeo/OEO_00410073"
    ]
  },
  "gridOperator": {
    "type": "StructuredValue",
    "value": [
      "TenneT TSO GmbH"
    ]
  }
}
```

</details>

#### SupplyGrid NGSI-LD key-values Example

Here is an example of a SupplyGrid in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SupplyGrid:DE-TenneT-TransmissionGrid",
  "type": "SupplyGrid",
  "name": "TenneT transmission grid Germany",
  "description": "Extra-high-voltage electricity transmission grid operated by TenneT TSO GmbH in Germany.",
  "source": "Open Power System Data, conventional_power_plants_DE (network_operator and voltage columns)",
  "dataProvider": "Open Power System Data",
  "areaServed": "TenneT control area, Germany",
  "oeoClass": "https://openenergyplatform.org/ontology/oeo/OEO_00110019",
  "hasPart": [
    "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching"
  ],
  "hasSource": [
    "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching"
  ],
  "ratedVoltage": [
    "https://openenergyplatform.org/ontology/oeo/OEO_00410073"
  ],
  "gridOperator": [
    "TenneT TSO GmbH"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/SupplyGrid/context.jsonld"
  ]
}
```

</details>

#### SupplyGrid NGSI-LD normalized Example

Here is an example of a SupplyGrid in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SupplyGrid:DE-TenneT-TransmissionGrid",
  "type": "SupplyGrid",
  "name": {
    "type": "Property",
    "value": "TenneT transmission grid Germany"
  },
  "description": {
    "type": "Property",
    "value": "Extra-high-voltage electricity transmission grid operated by TenneT TSO GmbH in Germany."
  },
  "source": {
    "type": "Property",
    "value": "Open Power System Data, conventional_power_plants_DE (network_operator and voltage columns)"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Open Power System Data"
  },
  "areaServed": {
    "type": "Property",
    "value": "TenneT control area, Germany"
  },
  "oeoClass": {
    "type": "Relationship",
    "object": "https://openenergyplatform.org/ontology/oeo/OEO_00110019"
  },
  "hasPart": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching"
    ]
  },
  "hasSource": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching"
    ]
  },
  "ratedVoltage": {
    "type": "Relationship",
    "object": [
      "https://openenergyplatform.org/ontology/oeo/OEO_00410073"
    ]
  },
  "gridOperator": {
    "type": "Property",
    "value": [
      "TenneT TSO GmbH"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/SupplyGrid/context.jsonld"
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

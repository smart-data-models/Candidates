<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: GridComponent
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC0-1.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A grid component is an energy transformation unit that is a discrete part of a supply grid serving a specific purpose. A grid component is defined by having a grid component role (oeo:OEO_00020006 'grid component', Open Energy Ontology v2.14.0, definition verbatim). Modelled generically: the specific OEO subclass (grid node, switchyard, transformer, AC-line, HVDC-line, vehicle charging station, ...) is carried in oeoClass.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'GridComponent'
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
- `address[object]`: The mailing address. Model: [https://schema.org/address](https://schema.org/address)
  - `streetAddress[string]`
  - `postalCode[string]`
  - `addressLocality[string]`
  - `addressRegion[string]`
  - `addressCountry[string]`
- `oeoClass[uri]`: The specific OEO class of this entity (rdf:type), as the class IRI. OEO v2.14.0 declares 19 classes in the 'grid component' hierarchy (this class and all its subclasses), all allowed here: AC-line = oeo:OEO_00000047; HVDC-line = oeo:OEO_00000126; bidirectional vehicle charging station = oeo:OEO_00320065; compressed-air energy storage unit = oeo:OEO_00020249; electricity grid component = oeo:OEO_00000144; energy storage unit = oeo:OEO_00000399; gas grid component = oeo:OEO_00020007; grid component = oeo:OEO_00020006; grid component link = oeo:OEO_00000255; grid node = oeo:OEO_00000296; heating grid component = oeo:OEO_00020008; overhead power line = oeo:OEO_00440000; power line = oeo:OEO_00000253; power line for vehicles = oeo:OEO_00420004; submarine power line = oeo:OEO_00440001; switchyard = oeo:OEO_00020009; transformer = oeo:OEO_00000420; underground power line = oeo:OEO_00440002; vehicle charging station = oeo:OEO_00320040.
- `partOf[uri]`: The SupplyGrid this component is part of (BFO 'part of'; OEO axiom: grid component part of some supply grid).
- `isConnectedTo[array]`: Neighbouring grid nodes in the same supply grid (oeo:OEO_00000526 'is connected to', domain and range grid node). Only meaningful when oeoClass is grid node or one of its specialisations; for links use hasPart / connects patterns of the grid model in use.
- `ratedVoltage[uri]`: Rated voltage class: the intended operating voltage level (oeo:OEO_00410068 subclasses): extra high rated voltage = oeo:OEO_00410073; high rated voltage = oeo:OEO_00410072; low rated voltage = oeo:OEO_00410070; medium rated voltage = oeo:OEO_00410071.
- `powerRating[number]`: Power rating: the maximum power the object can convert (charge/discharge power for storage). OEO models this as a quantity value class (oeo:OEO_00230001) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
- `gridOperator[array]`: Name(s) of the grid operator(s) (TSO/DSO) responsible for this object. Not an OEO term: OEO declares 'power plant operator' but no grid operator class.
- `commissioningEnd[date]`: Commissioning end: the date on which commissioning finished, i.e. the start of commercial operation (oeo:OEO_00020421, a temporal instant in OEO, flattened to an ISO 8601 date). Model: [https://schema.org/Date](https://schema.org/Date)
- `decommissioningStart[date]`: Decommissioning start: the date on which decommissioning began (oeo:OEO_00020417, flattened to an ISO 8601 date). Model: [https://schema.org/Date](https://schema.org/Date)
- `operationalStatus[string]`: Operational status of the object. Not an OEO term (OEO has no operating-status vocabulary for artificial objects); the values follow the Open Power System Data / BNetzA power plant list (operating, reserve, seasonal_conservation, shutdown_temporary, shutdown, special_case), plus planned and underConstruction.
- `eicCode[string]`: ENTSO-E Energy Identification Code (EIC) of this object. Not an OEO term; added because it is the identifier used for generation units, plants and grid nodes in European market data.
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
GridComponent:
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
      - GridComponent
      description: NGSI-LD Entity type. It must be equal to 'GridComponent'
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
    address:
      type: object
      description: The mailing address.
      x-ngsi:
        type: Property
        model: https://schema.org/address
      properties:
        streetAddress:
          type: string
        postalCode:
          type: string
        addressLocality:
          type: string
        addressRegion:
          type: string
        addressCountry:
          type: string
    oeoClass:
      type: string
      format: uri
      enum:
      - https://openenergyplatform.org/ontology/oeo/OEO_00000047
      - https://openenergyplatform.org/ontology/oeo/OEO_00000126
      - https://openenergyplatform.org/ontology/oeo/OEO_00320065
      - https://openenergyplatform.org/ontology/oeo/OEO_00020249
      - https://openenergyplatform.org/ontology/oeo/OEO_00000144
      - https://openenergyplatform.org/ontology/oeo/OEO_00000399
      - https://openenergyplatform.org/ontology/oeo/OEO_00020007
      - https://openenergyplatform.org/ontology/oeo/OEO_00020006
      - https://openenergyplatform.org/ontology/oeo/OEO_00000255
      - https://openenergyplatform.org/ontology/oeo/OEO_00000296
      - https://openenergyplatform.org/ontology/oeo/OEO_00020008
      - https://openenergyplatform.org/ontology/oeo/OEO_00440000
      - https://openenergyplatform.org/ontology/oeo/OEO_00000253
      - https://openenergyplatform.org/ontology/oeo/OEO_00420004
      - https://openenergyplatform.org/ontology/oeo/OEO_00440001
      - https://openenergyplatform.org/ontology/oeo/OEO_00020009
      - https://openenergyplatform.org/ontology/oeo/OEO_00000420
      - https://openenergyplatform.org/ontology/oeo/OEO_00440002
      - https://openenergyplatform.org/ontology/oeo/OEO_00320040
      description: 'The specific OEO class of this entity (rdf:type), as the class IRI. OEO v2.14.0 declares 19 classes in the ''grid component'' hierarchy (this class and all its subclasses), all allowed here: AC-line = oeo:OEO_00000047; HVDC-line = oeo:OEO_00000126; bidirectional vehicle charging station = oeo:OEO_00320065; compressed-air energy storage unit = oeo:OEO_00020249; electricity grid component = oeo:OEO_00000144; energy storage unit = oeo:OEO_00000399; gas grid component = oeo:OEO_00020007; grid component = oeo:OEO_00020006; grid component link = oeo:OEO_00000255; grid node = oeo:OEO_00000296; heating grid component = oeo:OEO_00020008; overhead power line = oeo:OEO_00440000; power line = oeo:OEO_00000253; power line for vehicles = oeo:OEO_00420004; submarine power line = oeo:OEO_00440001; switchyard = oeo:OEO_00020009; transformer = oeo:OEO_00000420; underground power line = oeo:OEO_00440002; vehicle charging station = oeo:OEO_00320040.'
      x-ngsi:
        type: Relationship
    partOf:
      type: string
      format: uri
      description: 'The SupplyGrid this component is part of (BFO ''part of''; OEO axiom: grid component part of some supply grid).'
      x-ngsi:
        type: Relationship
    isConnectedTo:
      type: array
      items:
        type: string
        format: uri
      description: Neighbouring grid nodes in the same supply grid (oeo:OEO_00000526 'is connected to', domain and range grid node). Only meaningful when oeoClass is grid node or one of its specialisations; for links use hasPart / connects patterns of the grid model in use.
      x-ngsi:
        type: Relationship
    ratedVoltage:
      type: string
      format: uri
      enum:
      - https://openenergyplatform.org/ontology/oeo/OEO_00410073
      - https://openenergyplatform.org/ontology/oeo/OEO_00410072
      - https://openenergyplatform.org/ontology/oeo/OEO_00410070
      - https://openenergyplatform.org/ontology/oeo/OEO_00410071
      description: 'Rated voltage class: the intended operating voltage level (oeo:OEO_00410068 subclasses): extra high rated voltage = oeo:OEO_00410073; high rated voltage = oeo:OEO_00410072; low rated voltage = oeo:OEO_00410070; medium rated voltage = oeo:OEO_00410071.'
      x-ngsi:
        type: Relationship
    powerRating:
      type: number
      minimum: 0
      description: 'Power rating: the maximum power the object can convert (charge/discharge power for storage). OEO models this as a quantity value class (oeo:OEO_00230001) linked through ''has quantity value''; flattened here to a plain number in the stated unit.'
      x-ngsi:
        type: Property
        units: MW
    gridOperator:
      type: array
      items:
        type: string
      description: 'Name(s) of the grid operator(s) (TSO/DSO) responsible for this object. Not an OEO term: OEO declares ''power plant operator'' but no grid operator class.'
      x-ngsi:
        type: Property
    commissioningEnd:
      type: string
      format: date
      description: 'Commissioning end: the date on which commissioning finished, i.e. the start of commercial operation (oeo:OEO_00020421, a temporal instant in OEO, flattened to an ISO 8601 date).'
      x-ngsi:
        type: Property
        model: https://schema.org/Date
    decommissioningStart:
      type: string
      format: date
      description: 'Decommissioning start: the date on which decommissioning began (oeo:OEO_00020417, flattened to an ISO 8601 date).'
      x-ngsi:
        type: Property
        model: https://schema.org/Date
    operationalStatus:
      type: string
      enum:
      - operating
      - reserve
      - seasonal_conservation
      - shutdown_temporary
      - shutdown
      - special_case
      - planned
      - underConstruction
      description: Operational status of the object. Not an OEO term (OEO has no operating-status vocabulary for artificial objects); the values follow the Open Power System Data / BNetzA power plant list (operating, reserve, seasonal_conservation, shutdown_temporary, shutdown, special_case), plus planned and underConstruction.
      x-ngsi:
        type: Property
    eicCode:
      type: string
      description: ENTSO-E Energy Identification Code (EIC) of this object. Not an OEO term; added because it is the identifier used for generation units, plants and grid nodes in European market data.
      x-ngsi:
        type: Property
  type: object
  description: 'A grid component is an energy transformation unit that is a discrete part of a supply grid serving a specific purpose. A grid component is defined by having a grid component role (oeo:OEO_00020006 ''grid component'', Open Energy Ontology v2.14.0, definition verbatim). Modelled generically: the specific OEO subclass (grid node, switchyard, transformer, AC-line, HVDC-line, vehicle charging station, ...) is carried in oeoClass.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: OpenEnergyOntology,OEO,Energy,Grid
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/GridComponent/schema.json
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

#### GridComponent NGSI-v2 key-values Example

Here is an example of a GridComponent in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching",
  "type": "GridComponent",
  "name": "Irsching",
  "description": "Extra-high-voltage grid node of the TenneT transmission grid to which the Irsching power plant units are connected.",
  "source": "Open Power System Data, conventional_power_plants_DE (network_node, voltage and network_operator columns of records BNA0993, BNA0994, BNA0995)",
  "dataProvider": "Open Power System Data",
  "oeoClass": "https://openenergyplatform.org/ontology/oeo/OEO_00000296",
  "partOf": "urn:ngsi-ld:SupplyGrid:DE-TenneT-TransmissionGrid",
  "ratedVoltage": "https://openenergyplatform.org/ontology/oeo/OEO_00410073",
  "gridOperator": ["TenneT TSO GmbH"]
}
```

</details>

#### GridComponent NGSI-v2 normalized Example

Here is an example of a GridComponent in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching",
  "type": "GridComponent",
  "name": {
    "type": "Text",
    "value": "Irsching"
  },
  "description": {
    "type": "Text",
    "value": "Extra-high-voltage grid node of the TenneT transmission grid to which the Irsching power plant units are connected."
  },
  "source": {
    "type": "Text",
    "value": "Open Power System Data, conventional_power_plants_DE (network_node, voltage and network_operator columns of records BNA0993, BNA0994, BNA0995)"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Open Power System Data"
  },
  "oeoClass": {
    "type": "URL",
    "value": "https://openenergyplatform.org/ontology/oeo/OEO_00000296"
  },
  "partOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:SupplyGrid:DE-TenneT-TransmissionGrid"
  },
  "ratedVoltage": {
    "type": "URL",
    "value": "https://openenergyplatform.org/ontology/oeo/OEO_00410073"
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

#### GridComponent NGSI-LD key-values Example

Here is an example of a GridComponent in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching",
  "type": "GridComponent",
  "name": "Irsching",
  "description": "Extra-high-voltage grid node of the TenneT transmission grid to which the Irsching power plant units are connected.",
  "source": "Open Power System Data, conventional_power_plants_DE (network_node, voltage and network_operator columns of records BNA0993, BNA0994, BNA0995)",
  "dataProvider": "Open Power System Data",
  "oeoClass": "https://openenergyplatform.org/ontology/oeo/OEO_00000296",
  "partOf": "urn:ngsi-ld:SupplyGrid:DE-TenneT-TransmissionGrid",
  "ratedVoltage": "https://openenergyplatform.org/ontology/oeo/OEO_00410073",
  "gridOperator": [
    "TenneT TSO GmbH"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/GridComponent/context.jsonld"
  ]
}
```

</details>

#### GridComponent NGSI-LD normalized Example

Here is an example of a GridComponent in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching",
  "type": "GridComponent",
  "name": {
    "type": "Property",
    "value": "Irsching"
  },
  "description": {
    "type": "Property",
    "value": "Extra-high-voltage grid node of the TenneT transmission grid to which the Irsching power plant units are connected."
  },
  "source": {
    "type": "Property",
    "value": "Open Power System Data, conventional_power_plants_DE (network_node, voltage and network_operator columns of records BNA0993, BNA0994, BNA0995)"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Open Power System Data"
  },
  "oeoClass": {
    "type": "Relationship",
    "object": "https://openenergyplatform.org/ontology/oeo/OEO_00000296"
  },
  "partOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:SupplyGrid:DE-TenneT-TransmissionGrid"
  },
  "ratedVoltage": {
    "type": "Relationship",
    "object": "https://openenergyplatform.org/ontology/oeo/OEO_00410073"
  },
  "gridOperator": {
    "type": "Property",
    "value": [
      "TenneT TSO GmbH"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/GridComponent/context.jsonld"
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

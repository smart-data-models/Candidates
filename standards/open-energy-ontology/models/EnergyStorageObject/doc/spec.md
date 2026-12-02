<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: EnergyStorageObject
===========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC0-1.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An energy storage object is an artificial object that has the function energy storage (oeo:OEO_00000159 'energy storage object', Open Energy Ontology v2.14.0, definition verbatim). Modelled generically: the specific OEO subclass (lithium-ion battery, flow battery, sensible heat storage object, underground hydrogen storage object, ...) is carried in oeoClass. Note that OEO classifies pumped hydro storage as a power plant (pumped hydro storage power plant), not as an energy storage object; use PowerPlant for those.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'EnergyStorageObject'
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
- `oeoClass[uri]`: The specific OEO class of this entity (rdf:type), as the class IRI. OEO v2.14.0 declares 29 classes in the 'energy storage object' hierarchy (this class and all its subclasses), all allowed here: LFP battery = oeo:OEO_00280013; NMC battery = oeo:OEO_00280012; battery = oeo:OEO_00000068; chemical energy storage object = oeo:OEO_00020363; chemical heat storage object = oeo:OEO_00310033; electrical energy storage object = oeo:OEO_00020362; energy storage object = oeo:OEO_00000159; flow battery = oeo:OEO_00000169; kinetic energy storage object = oeo:OEO_00020364; latent fluid-gaseous heat storage object = oeo:OEO_00310045; latent heat storage object = oeo:OEO_00310043; latent solid-fluid heat storage object = oeo:OEO_00310044; lead-acid battery = oeo:OEO_00280014; liquid-metal battery = oeo:OEO_00000259; lithium-ion battery = oeo:OEO_00000248; molten-salt battery = oeo:OEO_00000282; potential energy storage object = oeo:OEO_00020371; sensible fluid heat storage object = oeo:OEO_00310038; sensible heat storage object = oeo:OEO_00310037; sensible solid heat storage object = oeo:OEO_00310039; sodium-ion battery = oeo:OEO_00000376; sodium-sulphur battery = oeo:OEO_00000377; sorption heat storage object = oeo:OEO_00310034; superconducting magnetic energy storage = oeo:OEO_00000374; thermal energy storage object = oeo:OEO_00020365; thermo-chemical heat storage object = oeo:OEO_00310032; traction battery = oeo:OEO_00010026; underground fuel storage object = oeo:OEO_00010325; underground hydrogen storage object = oeo:OEO_00000429.
- `partOf[uri]`: The entity this storage object is part of, typically a GridComponent of OEO class 'energy storage unit' (oeo:OEO_00000399) or a PowerPlant (BFO 'part of').
- `refGridConnectionPoint[uri]`: The GridComponent (usually a grid node / substation) through which the object feeds into or draws from the supply grid. Not an OEO property: OEO only states that a power plant 'has part some electricity grid component' and that grid nodes are connected to each other, without a relation from a plant to an external grid node.
- `energyStorageCapacity[number]`: Energy storage capacity: the maximum energy the energy storage object can store. OEO models this as a quantity value class (oeo:OEO_00230000) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
- `powerRating[number]`: Power rating: the maximum power the object can convert (charge/discharge power for storage). OEO models this as a quantity value class (oeo:OEO_00230001) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
- `efficiencyValue[number]`: Efficiency value: the ratio between the useful outputs and the inputs of the energy transformation, as a fraction 0..1 (for storage: round-trip efficiency). OEO models this as a quantity value class (oeo:OEO_00140050) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
- `operationalLifeTime[number]`: Operational life time: the lifetime of the object, measured from the end of construction to the start of decommissioning. OEO models this as a quantity value class (oeo:OEO_00020178) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
- `commissioningEnd[date]`: Commissioning end: the date on which commissioning finished, i.e. the start of commercial operation (oeo:OEO_00020421, a temporal instant in OEO, flattened to an ISO 8601 date). Model: [https://schema.org/Date](https://schema.org/Date)
- `decommissioningStart[date]`: Decommissioning start: the date on which decommissioning began (oeo:OEO_00020417, flattened to an ISO 8601 date). Model: [https://schema.org/Date](https://schema.org/Date)
- `operationalStatus[string]`: Operational status of the object. Not an OEO term (OEO has no operating-status vocabulary for artificial objects); the values follow the Open Power System Data / BNetzA power plant list (operating, reserve, seasonal_conservation, shutdown_temporary, shutdown, special_case), plus planned and underConstruction.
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
EnergyStorageObject:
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
      - EnergyStorageObject
      description: NGSI-LD Entity type. It must be equal to 'EnergyStorageObject'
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
      - https://openenergyplatform.org/ontology/oeo/OEO_00280013
      - https://openenergyplatform.org/ontology/oeo/OEO_00280012
      - https://openenergyplatform.org/ontology/oeo/OEO_00000068
      - https://openenergyplatform.org/ontology/oeo/OEO_00020363
      - https://openenergyplatform.org/ontology/oeo/OEO_00310033
      - https://openenergyplatform.org/ontology/oeo/OEO_00020362
      - https://openenergyplatform.org/ontology/oeo/OEO_00000159
      - https://openenergyplatform.org/ontology/oeo/OEO_00000169
      - https://openenergyplatform.org/ontology/oeo/OEO_00020364
      - https://openenergyplatform.org/ontology/oeo/OEO_00310045
      - https://openenergyplatform.org/ontology/oeo/OEO_00310043
      - https://openenergyplatform.org/ontology/oeo/OEO_00310044
      - https://openenergyplatform.org/ontology/oeo/OEO_00280014
      - https://openenergyplatform.org/ontology/oeo/OEO_00000259
      - https://openenergyplatform.org/ontology/oeo/OEO_00000248
      - https://openenergyplatform.org/ontology/oeo/OEO_00000282
      - https://openenergyplatform.org/ontology/oeo/OEO_00020371
      - https://openenergyplatform.org/ontology/oeo/OEO_00310038
      - https://openenergyplatform.org/ontology/oeo/OEO_00310037
      - https://openenergyplatform.org/ontology/oeo/OEO_00310039
      - https://openenergyplatform.org/ontology/oeo/OEO_00000376
      - https://openenergyplatform.org/ontology/oeo/OEO_00000377
      - https://openenergyplatform.org/ontology/oeo/OEO_00310034
      - https://openenergyplatform.org/ontology/oeo/OEO_00000374
      - https://openenergyplatform.org/ontology/oeo/OEO_00020365
      - https://openenergyplatform.org/ontology/oeo/OEO_00310032
      - https://openenergyplatform.org/ontology/oeo/OEO_00010026
      - https://openenergyplatform.org/ontology/oeo/OEO_00010325
      - https://openenergyplatform.org/ontology/oeo/OEO_00000429
      description: 'The specific OEO class of this entity (rdf:type), as the class IRI. OEO v2.14.0 declares 29 classes in the ''energy storage object'' hierarchy (this class and all its subclasses), all allowed here: LFP battery = oeo:OEO_00280013; NMC battery = oeo:OEO_00280012; battery = oeo:OEO_00000068; chemical energy storage object = oeo:OEO_00020363; chemical heat storage object = oeo:OEO_00310033; electrical energy storage object = oeo:OEO_00020362; energy storage object = oeo:OEO_00000159; flow battery = oeo:OEO_00000169; kinetic energy storage object = oeo:OEO_00020364; latent fluid-gaseous heat storage object = oeo:OEO_00310045; latent heat storage object = oeo:OEO_00310043; latent solid-fluid heat storage object = oeo:OEO_00310044; lead-acid battery = oeo:OEO_00280014; liquid-metal battery = oeo:OEO_00000259; lithium-ion battery = oeo:OEO_00000248; molten-salt battery = oeo:OEO_00000282; potential energy storage object = oeo:OEO_00020371; sensible fluid heat storage object = oeo:OEO_00310038; sensible heat storage object = oeo:OEO_00310037; sensible solid heat storage object = oeo:OEO_00310039; sodium-ion battery = oeo:OEO_00000376; sodium-sulphur battery = oeo:OEO_00000377; sorption heat storage object = oeo:OEO_00310034; superconducting magnetic energy storage = oeo:OEO_00000374; thermal energy storage object = oeo:OEO_00020365; thermo-chemical heat storage object = oeo:OEO_00310032; traction battery = oeo:OEO_00010026; underground fuel storage object = oeo:OEO_00010325; underground hydrogen storage object = oeo:OEO_00000429.'
      x-ngsi:
        type: Relationship
    partOf:
      type: string
      format: uri
      description: The entity this storage object is part of, typically a GridComponent of OEO class 'energy storage unit' (oeo:OEO_00000399) or a PowerPlant (BFO 'part of').
      x-ngsi:
        type: Relationship
    refGridConnectionPoint:
      type: string
      format: uri
      description: 'The GridComponent (usually a grid node / substation) through which the object feeds into or draws from the supply grid. Not an OEO property: OEO only states that a power plant ''has part some electricity grid component'' and that grid nodes are connected to each other, without a relation from a plant to an external grid node.'
      x-ngsi:
        type: Relationship
    energyStorageCapacity:
      type: number
      minimum: 0
      description: 'Energy storage capacity: the maximum energy the energy storage object can store. OEO models this as a quantity value class (oeo:OEO_00230000) linked through ''has quantity value''; flattened here to a plain number in the stated unit.'
      x-ngsi:
        type: Property
        units: MWh
    powerRating:
      type: number
      minimum: 0
      description: 'Power rating: the maximum power the object can convert (charge/discharge power for storage). OEO models this as a quantity value class (oeo:OEO_00230001) linked through ''has quantity value''; flattened here to a plain number in the stated unit.'
      x-ngsi:
        type: Property
        units: MW
    efficiencyValue:
      type: number
      minimum: 0
      description: 'Efficiency value: the ratio between the useful outputs and the inputs of the energy transformation, as a fraction 0..1 (for storage: round-trip efficiency). OEO models this as a quantity value class (oeo:OEO_00140050) linked through ''has quantity value''; flattened here to a plain number in the stated unit.'
      x-ngsi:
        type: Property
        units: C62 (ratio)
      maximum: 1
    operationalLifeTime:
      type: number
      minimum: 0
      description: 'Operational life time: the lifetime of the object, measured from the end of construction to the start of decommissioning. OEO models this as a quantity value class (oeo:OEO_00020178) linked through ''has quantity value''; flattened here to a plain number in the stated unit.'
      x-ngsi:
        type: Property
        units: ANN (years)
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
  type: object
  description: 'An energy storage object is an artificial object that has the function energy storage (oeo:OEO_00000159 ''energy storage object'', Open Energy Ontology v2.14.0, definition verbatim). Modelled generically: the specific OEO subclass (lithium-ion battery, flow battery, sensible heat storage object, underground hydrogen storage object, ...) is carried in oeoClass. Note that OEO classifies pumped hydro storage as a power plant (pumped hydro storage power plant), not as an energy storage object; use PowerPlant for those.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: OpenEnergyOntology,OEO,Energy,EnergyStorage
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/EnergyStorageObject/schema.json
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

#### EnergyStorageObject NGSI-v2 key-values Example

Here is an example of a EnergyStorageObject in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyStorageObject:example-bess-001",
  "type": "EnergyStorageObject",
  "name": "Example grid battery storage system",
  "description": "Synthetic example: a grid-connected lithium-ion battery energy storage system. Values are illustrative, not taken from a real installation.",
  "source": "Synthetic example (no instance data in the Open Energy Ontology)",
  "dataProvider": "Smart Data Models",
  "oeoClass": "https://openenergyplatform.org/ontology/oeo/OEO_00000248",
  "energyStorageCapacity": 10,
  "powerRating": 5,
  "efficiencyValue": 0.88,
  "operationalLifeTime": 15,
  "commissioningEnd": "2024-06-01",
  "operationalStatus": "operating"
}
```

</details>

#### EnergyStorageObject NGSI-v2 normalized Example

Here is an example of a EnergyStorageObject in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyStorageObject:example-bess-001",
  "type": "EnergyStorageObject",
  "name": {
    "type": "Text",
    "value": "Example grid battery storage system"
  },
  "description": {
    "type": "Text",
    "value": "Synthetic example: a grid-connected lithium-ion battery energy storage system. Values are illustrative, not taken from a real installation."
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no instance data in the Open Energy Ontology)"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Smart Data Models"
  },
  "oeoClass": {
    "type": "URL",
    "value": "https://openenergyplatform.org/ontology/oeo/OEO_00000248"
  },
  "energyStorageCapacity": {
    "type": "Number",
    "value": 10
  },
  "powerRating": {
    "type": "Number",
    "value": 5
  },
  "efficiencyValue": {
    "type": "Number",
    "value": 0.88
  },
  "operationalLifeTime": {
    "type": "Number",
    "value": 15
  },
  "commissioningEnd": {
    "type": "DateTime",
    "value": "2024-06-01"
  },
  "operationalStatus": {
    "type": "Text",
    "value": "operating"
  }
}
```

</details>

#### EnergyStorageObject NGSI-LD key-values Example

Here is an example of a EnergyStorageObject in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyStorageObject:example-bess-001",
  "type": "EnergyStorageObject",
  "name": "Example grid battery storage system",
  "description": "Synthetic example: a grid-connected lithium-ion battery energy storage system. Values are illustrative, not taken from a real installation.",
  "source": "Synthetic example (no instance data in the Open Energy Ontology)",
  "dataProvider": "Smart Data Models",
  "oeoClass": "https://openenergyplatform.org/ontology/oeo/OEO_00000248",
  "energyStorageCapacity": 10,
  "powerRating": 5,
  "efficiencyValue": 0.88,
  "operationalLifeTime": 15,
  "commissioningEnd": "2024-06-01",
  "operationalStatus": "operating",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/EnergyStorageObject/context.jsonld"
  ]
}
```

</details>

#### EnergyStorageObject NGSI-LD normalized Example

Here is an example of a EnergyStorageObject in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyStorageObject:example-bess-001",
  "type": "EnergyStorageObject",
  "name": {
    "type": "Property",
    "value": "Example grid battery storage system"
  },
  "description": {
    "type": "Property",
    "value": "Synthetic example: a grid-connected lithium-ion battery energy storage system. Values are illustrative, not taken from a real installation."
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no instance data in the Open Energy Ontology)"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Smart Data Models"
  },
  "oeoClass": {
    "type": "Relationship",
    "object": "https://openenergyplatform.org/ontology/oeo/OEO_00000248"
  },
  "energyStorageCapacity": {
    "type": "Property",
    "value": 10
  },
  "powerRating": {
    "type": "Property",
    "value": 5
  },
  "efficiencyValue": {
    "type": "Property",
    "value": 0.88
  },
  "operationalLifeTime": {
    "type": "Property",
    "value": 15
  },
  "commissioningEnd": {
    "type": "Property",
    "value": "2024-06-01"
  },
  "operationalStatus": {
    "type": "Property",
    "value": "operating"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/EnergyStorageObject/context.jsonld"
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

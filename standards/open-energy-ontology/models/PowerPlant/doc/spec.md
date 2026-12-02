<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PowerPlant
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC0-1.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A power plant is an energy transformation unit consisting of power generating units and a grid component that feeds electric energy into an electric grid (oeo:OEO_00000031 'power plant', Open Energy Ontology v2.14.0, definition verbatim). Modelled generically: the specific OEO subclass (coal, gas, wind farm, pumped hydro storage power plant, ...) is carried in oeoClass rather than as 37 separate entity types.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PowerPlant'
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
- `oeoClass[uri]`: The specific OEO class of this entity (rdf:type), as the class IRI. OEO v2.14.0 declares 37 classes in the 'power plant' hierarchy (this class and all its subclasses), all allowed here: base load power plant = oeo:OEO_00020515; biofuel power plant = oeo:OEO_00000073; biogas power plant = oeo:OEO_00000004; closed-loop pumped hydro storage power plant = oeo:OEO_00010092; coal power plant = oeo:OEO_00000089; combined cycle gas power plant = oeo:OEO_00020463; field photovoltaic power plant = oeo:OEO_00000165; fueled power plant = oeo:OEO_00000174; gas power plant = oeo:OEO_00000184; geothermal power plant = oeo:OEO_00000192; hard coal power plant = oeo:OEO_00000205; hydro power plant = oeo:OEO_00010086; hydro storage power plant = oeo:OEO_00010088; hydrogen power plant = oeo:OEO_00000221; lignite power plant = oeo:OEO_00000252; marine current energy power plant = oeo:OEO_00010111; marine tidal energy power plant = oeo:OEO_00010112; marine wave energy power plant = oeo:OEO_00010113; nuclear power plant = oeo:OEO_00000303; offshore wind farm = oeo:OEO_00000308; oil power plant = oeo:OEO_00000310; onshore wind farm = oeo:OEO_00000311; open cycle gas power plant = oeo:OEO_00020464; open-loop pumped hydro storage power plant = oeo:OEO_00010091; photovoltaic power plant = oeo:OEO_00000324; power plant = oeo:OEO_00000031; power plant with electro motive generator = oeo:OEO_00140162; pumped hydro storage power plant = oeo:OEO_00010089; renewable power plant = oeo:OEO_00010362; reservoir hydro storage power plant = oeo:OEO_00010094; rooftop photovoltaic power plant = oeo:OEO_00000361; run of river power plant = oeo:OEO_00010087; solar power plant = oeo:OEO_00000386; solar thermal power plant = oeo:OEO_00000389; solid biomass power plant = oeo:OEO_00000036; waste power plant = oeo:OEO_00000440; wind farm = oeo:OEO_00000447.
- `hasPart[array]`: The PowerGeneratingUnit (and, optionally, GridComponent) entities this power plant has as parts (BFO 'has part'; OEO axiom: power plant has part some power generating unit and has part some electricity grid component).
- `refGridConnectionPoint[uri]`: The GridComponent (usually a grid node / substation) through which the object feeds into or draws from the supply grid. Not an OEO property: OEO only states that a power plant 'has part some electricity grid component' and that grid nodes are connected to each other, without a relation from a plant to an external grid node.
- `powerPlantOperator[array]`: Name(s) of the power plant operator(s): the agent(s) operating the generation station (oeo:OEO_00140130 'power plant operator' is an agent class in OEO; carried here as the operator's name).
- `uses[array]`: The fuel(s) or energy carrier(s) the object requires as input to work (oeo:OEO_00000503 'uses'), given as OEO class IRIs, e.g. natural gas = oeo:OEO_00000292, mineral oil = oeo:OEO_00010317, lignite = oeo:OEO_00000251, hard coal = oeo:OEO_00000204. Any OEO portion-of-matter / energy-carrier class IRI is allowed.
- `nameplateCapacity[number]`: Nameplate capacity: the maximum power the object can generate under nominal conditions (gross). OEO models this as a quantity value class (oeo:OEO_00230003) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
- `declaredNetCapacity[number]`: Declared net capacity: the maximum power the object can deliver to the electrical grid (gross capacity minus own consumption). OEO models this as a quantity value class (oeo:OEO_00230002) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
- `fullLoadHours[number]`: Full load hours: annual energy generated divided by the declared net capacity. OEO models this as a quantity value class (oeo:OEO_00140144) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
- `netCapacityFactor[number]`: Net capacity factor: net electricity generation over a time step divided by the declared net capacity times the duration of the time step, as a fraction 0..1. OEO models this as a quantity value class (oeo:OEO_00240016) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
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
PowerPlant:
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
      - PowerPlant
      description: NGSI-LD Entity type. It must be equal to 'PowerPlant'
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
      - https://openenergyplatform.org/ontology/oeo/OEO_00020515
      - https://openenergyplatform.org/ontology/oeo/OEO_00000073
      - https://openenergyplatform.org/ontology/oeo/OEO_00000004
      - https://openenergyplatform.org/ontology/oeo/OEO_00010092
      - https://openenergyplatform.org/ontology/oeo/OEO_00000089
      - https://openenergyplatform.org/ontology/oeo/OEO_00020463
      - https://openenergyplatform.org/ontology/oeo/OEO_00000165
      - https://openenergyplatform.org/ontology/oeo/OEO_00000174
      - https://openenergyplatform.org/ontology/oeo/OEO_00000184
      - https://openenergyplatform.org/ontology/oeo/OEO_00000192
      - https://openenergyplatform.org/ontology/oeo/OEO_00000205
      - https://openenergyplatform.org/ontology/oeo/OEO_00010086
      - https://openenergyplatform.org/ontology/oeo/OEO_00010088
      - https://openenergyplatform.org/ontology/oeo/OEO_00000221
      - https://openenergyplatform.org/ontology/oeo/OEO_00000252
      - https://openenergyplatform.org/ontology/oeo/OEO_00010111
      - https://openenergyplatform.org/ontology/oeo/OEO_00010112
      - https://openenergyplatform.org/ontology/oeo/OEO_00010113
      - https://openenergyplatform.org/ontology/oeo/OEO_00000303
      - https://openenergyplatform.org/ontology/oeo/OEO_00000308
      - https://openenergyplatform.org/ontology/oeo/OEO_00000310
      - https://openenergyplatform.org/ontology/oeo/OEO_00000311
      - https://openenergyplatform.org/ontology/oeo/OEO_00020464
      - https://openenergyplatform.org/ontology/oeo/OEO_00010091
      - https://openenergyplatform.org/ontology/oeo/OEO_00000324
      - https://openenergyplatform.org/ontology/oeo/OEO_00000031
      - https://openenergyplatform.org/ontology/oeo/OEO_00140162
      - https://openenergyplatform.org/ontology/oeo/OEO_00010089
      - https://openenergyplatform.org/ontology/oeo/OEO_00010362
      - https://openenergyplatform.org/ontology/oeo/OEO_00010094
      - https://openenergyplatform.org/ontology/oeo/OEO_00000361
      - https://openenergyplatform.org/ontology/oeo/OEO_00010087
      - https://openenergyplatform.org/ontology/oeo/OEO_00000386
      - https://openenergyplatform.org/ontology/oeo/OEO_00000389
      - https://openenergyplatform.org/ontology/oeo/OEO_00000036
      - https://openenergyplatform.org/ontology/oeo/OEO_00000440
      - https://openenergyplatform.org/ontology/oeo/OEO_00000447
      description: 'The specific OEO class of this entity (rdf:type), as the class IRI. OEO v2.14.0 declares 37 classes in the ''power plant'' hierarchy (this class and all its subclasses), all allowed here: base load power plant = oeo:OEO_00020515; biofuel power plant = oeo:OEO_00000073; biogas power plant = oeo:OEO_00000004; closed-loop pumped hydro storage power plant = oeo:OEO_00010092; coal power plant = oeo:OEO_00000089; combined cycle gas power plant = oeo:OEO_00020463; field photovoltaic power plant = oeo:OEO_00000165; fueled power plant = oeo:OEO_00000174; gas power plant = oeo:OEO_00000184; geothermal power plant = oeo:OEO_00000192; hard coal power plant = oeo:OEO_00000205; hydro power plant = oeo:OEO_00010086; hydro storage power plant = oeo:OEO_00010088; hydrogen power plant = oeo:OEO_00000221; lignite power plant = oeo:OEO_00000252; marine current energy power plant = oeo:OEO_00010111; marine tidal energy power plant = oeo:OEO_00010112; marine wave energy power plant = oeo:OEO_00010113; nuclear power plant = oeo:OEO_00000303; offshore wind farm = oeo:OEO_00000308; oil power plant = oeo:OEO_00000310; onshore wind farm = oeo:OEO_00000311; open cycle gas power plant = oeo:OEO_00020464; open-loop pumped hydro storage power plant = oeo:OEO_00010091; photovoltaic power plant = oeo:OEO_00000324; power plant = oeo:OEO_00000031; power plant with electro motive generator = oeo:OEO_00140162; pumped hydro storage power plant = oeo:OEO_00010089; renewable power plant = oeo:OEO_00010362; reservoir hydro storage power plant = oeo:OEO_00010094; rooftop photovoltaic power plant = oeo:OEO_00000361; run of river power plant = oeo:OEO_00010087; solar power plant = oeo:OEO_00000386; solar thermal power plant = oeo:OEO_00000389; solid biomass power plant = oeo:OEO_00000036; waste power plant = oeo:OEO_00000440; wind farm = oeo:OEO_00000447.'
      x-ngsi:
        type: Relationship
    hasPart:
      type: array
      items:
        type: string
        format: uri
      description: 'The PowerGeneratingUnit (and, optionally, GridComponent) entities this power plant has as parts (BFO ''has part''; OEO axiom: power plant has part some power generating unit and has part some electricity grid component).'
      x-ngsi:
        type: Relationship
    refGridConnectionPoint:
      type: string
      format: uri
      description: 'The GridComponent (usually a grid node / substation) through which the object feeds into or draws from the supply grid. Not an OEO property: OEO only states that a power plant ''has part some electricity grid component'' and that grid nodes are connected to each other, without a relation from a plant to an external grid node.'
      x-ngsi:
        type: Relationship
    powerPlantOperator:
      type: array
      items:
        type: string
      description: 'Name(s) of the power plant operator(s): the agent(s) operating the generation station (oeo:OEO_00140130 ''power plant operator'' is an agent class in OEO; carried here as the operator''s name).'
      x-ngsi:
        type: Property
    uses:
      type: array
      items:
        type: string
        format: uri
      description: The fuel(s) or energy carrier(s) the object requires as input to work (oeo:OEO_00000503 'uses'), given as OEO class IRIs, e.g. natural gas = oeo:OEO_00000292, mineral oil = oeo:OEO_00010317, lignite = oeo:OEO_00000251, hard coal = oeo:OEO_00000204. Any OEO portion-of-matter / energy-carrier class IRI is allowed.
      x-ngsi:
        type: Relationship
    nameplateCapacity:
      type: number
      minimum: 0
      description: 'Nameplate capacity: the maximum power the object can generate under nominal conditions (gross). OEO models this as a quantity value class (oeo:OEO_00230003) linked through ''has quantity value''; flattened here to a plain number in the stated unit.'
      x-ngsi:
        type: Property
        units: MW
    declaredNetCapacity:
      type: number
      minimum: 0
      description: 'Declared net capacity: the maximum power the object can deliver to the electrical grid (gross capacity minus own consumption). OEO models this as a quantity value class (oeo:OEO_00230002) linked through ''has quantity value''; flattened here to a plain number in the stated unit.'
      x-ngsi:
        type: Property
        units: MW
    fullLoadHours:
      type: number
      minimum: 0
      description: 'Full load hours: annual energy generated divided by the declared net capacity. OEO models this as a quantity value class (oeo:OEO_00140144) linked through ''has quantity value''; flattened here to a plain number in the stated unit.'
      x-ngsi:
        type: Property
        units: HUR (hours per year)
      maximum: 8784
    netCapacityFactor:
      type: number
      minimum: 0
      description: 'Net capacity factor: net electricity generation over a time step divided by the declared net capacity times the duration of the time step, as a fraction 0..1. OEO models this as a quantity value class (oeo:OEO_00240016) linked through ''has quantity value''; flattened here to a plain number in the stated unit.'
      x-ngsi:
        type: Property
        units: C62 (ratio)
      maximum: 1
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
  description: 'A power plant is an energy transformation unit consisting of power generating units and a grid component that feeds electric energy into an electric grid (oeo:OEO_00000031 ''power plant'', Open Energy Ontology v2.14.0, definition verbatim). Modelled generically: the specific OEO subclass (coal, gas, wind farm, pumped hydro storage power plant, ...) is carried in oeoClass rather than as 37 separate entity types.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: OpenEnergyOntology,OEO,Energy,PowerPlant
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/PowerPlant/schema.json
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

#### PowerPlant NGSI-v2 key-values Example

Here is an example of a PowerPlant in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerPlant:DE-11WD2IRSC000179N",
  "type": "PowerPlant",
  "name": "Kraftwerk Irsching",
  "description": "Gas- and oil-fired power plant site at Irsching (Vohburg an der Donau) with three units: Irsching 3 (oil, steam turbine), Irsching 4 'Ulrich Hartmann' and Irsching 5 (natural gas, combined cycle).",
  "source": "Open Power System Data, conventional_power_plants_DE (BNetzA Kraftwerksliste / UBA), records BNA0993, BNA0994, BNA0995",
  "dataProvider": "Open Power System Data",
  "location": {
    "type": "Point",
    "coordinates": [11.580033, 48.76702]
  },
  "address": {
    "postalCode": "85088",
    "addressLocality": "Vohburg",
    "addressRegion": "Bayern",
    "addressCountry": "DE"
  },
  "oeoClass": "https://openenergyplatform.org/ontology/oeo/OEO_00000174",
  "hasPart": [
    "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG30000606",
    "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG4000061X",
    "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG5000062N"
  ],
  "refGridConnectionPoint": "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching",
  "powerPlantOperator": ["Uniper Kraftwerke GmbH", "Gemeinschaftskraftwerk Irsching GmbH"],
  "uses": ["https://openenergyplatform.org/ontology/oeo/OEO_00000292", "https://openenergyplatform.org/ontology/oeo/OEO_00010317"],
  "nameplateCapacity": 1894,
  "declaredNetCapacity": 1822,
  "operationalStatus": "operating",
  "eicCode": "11WD2IRSC000179N"
}
```

</details>

#### PowerPlant NGSI-v2 normalized Example

Here is an example of a PowerPlant in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerPlant:DE-11WD2IRSC000179N",
  "type": "PowerPlant",
  "name": {
    "type": "Text",
    "value": "Kraftwerk Irsching"
  },
  "description": {
    "type": "Text",
    "value": "Gas- and oil-fired power plant site at Irsching (Vohburg an der Donau) with three units: Irsching 3 (oil, steam turbine), Irsching 4 'Ulrich Hartmann' and Irsching 5 (natural gas, combined cycle)."
  },
  "source": {
    "type": "Text",
    "value": "Open Power System Data, conventional_power_plants_DE (BNetzA Kraftwerksliste / UBA), records BNA0993, BNA0994, BNA0995"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Open Power System Data"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        11.580033,
        48.76702
      ]
    }
  },
  "address": {
    "type": "StructuredValue",
    "value": {
      "postalCode": "85088",
      "addressLocality": "Vohburg",
      "addressRegion": "Bayern",
      "addressCountry": "DE"
    }
  },
  "oeoClass": {
    "type": "URL",
    "value": "https://openenergyplatform.org/ontology/oeo/OEO_00000174"
  },
  "hasPart": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG30000606",
      "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG4000061X",
      "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG5000062N"
    ]
  },
  "refGridConnectionPoint": {
    "type": "URL",
    "value": "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching"
  },
  "powerPlantOperator": {
    "type": "StructuredValue",
    "value": [
      "Uniper Kraftwerke GmbH",
      "Gemeinschaftskraftwerk Irsching GmbH"
    ]
  },
  "uses": {
    "type": "URL",
    "value": [
      "https://openenergyplatform.org/ontology/oeo/OEO_00000292",
      "https://openenergyplatform.org/ontology/oeo/OEO_00010317"
    ]
  },
  "nameplateCapacity": {
    "type": "Number",
    "value": 1894
  },
  "declaredNetCapacity": {
    "type": "Number",
    "value": 1822
  },
  "operationalStatus": {
    "type": "Text",
    "value": "operating"
  },
  "eicCode": {
    "type": "Text",
    "value": "11WD2IRSC000179N"
  }
}
```

</details>

#### PowerPlant NGSI-LD key-values Example

Here is an example of a PowerPlant in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerPlant:DE-11WD2IRSC000179N",
  "type": "PowerPlant",
  "name": "Kraftwerk Irsching",
  "description": "Gas- and oil-fired power plant site at Irsching (Vohburg an der Donau) with three units: Irsching 3 (oil, steam turbine), Irsching 4 'Ulrich Hartmann' and Irsching 5 (natural gas, combined cycle).",
  "source": "Open Power System Data, conventional_power_plants_DE (BNetzA Kraftwerksliste / UBA), records BNA0993, BNA0994, BNA0995",
  "dataProvider": "Open Power System Data",
  "location": {
    "type": "Point",
    "coordinates": [
      11.580033,
      48.76702
    ]
  },
  "address": {
    "postalCode": "85088",
    "addressLocality": "Vohburg",
    "addressRegion": "Bayern",
    "addressCountry": "DE"
  },
  "oeoClass": "https://openenergyplatform.org/ontology/oeo/OEO_00000174",
  "hasPart": [
    "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG30000606",
    "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG4000061X",
    "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG5000062N"
  ],
  "refGridConnectionPoint": "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching",
  "powerPlantOperator": [
    "Uniper Kraftwerke GmbH",
    "Gemeinschaftskraftwerk Irsching GmbH"
  ],
  "uses": [
    "https://openenergyplatform.org/ontology/oeo/OEO_00000292",
    "https://openenergyplatform.org/ontology/oeo/OEO_00010317"
  ],
  "nameplateCapacity": 1894,
  "declaredNetCapacity": 1822,
  "operationalStatus": "operating",
  "eicCode": "11WD2IRSC000179N",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/PowerPlant/context.jsonld"
  ]
}
```

</details>

#### PowerPlant NGSI-LD normalized Example

Here is an example of a PowerPlant in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerPlant:DE-11WD2IRSC000179N",
  "type": "PowerPlant",
  "name": {
    "type": "Property",
    "value": "Kraftwerk Irsching"
  },
  "description": {
    "type": "Property",
    "value": "Gas- and oil-fired power plant site at Irsching (Vohburg an der Donau) with three units: Irsching 3 (oil, steam turbine), Irsching 4 'Ulrich Hartmann' and Irsching 5 (natural gas, combined cycle)."
  },
  "source": {
    "type": "Property",
    "value": "Open Power System Data, conventional_power_plants_DE (BNetzA Kraftwerksliste / UBA), records BNA0993, BNA0994, BNA0995"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Open Power System Data"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        11.580033,
        48.76702
      ]
    }
  },
  "address": {
    "type": "Property",
    "value": {
      "postalCode": "85088",
      "addressLocality": "Vohburg",
      "addressRegion": "Bayern",
      "addressCountry": "DE"
    }
  },
  "oeoClass": {
    "type": "Relationship",
    "object": "https://openenergyplatform.org/ontology/oeo/OEO_00000174"
  },
  "hasPart": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG30000606",
      "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG4000061X",
      "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG5000062N"
    ]
  },
  "refGridConnectionPoint": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:GridComponent:DE-TenneT-Irsching"
  },
  "powerPlantOperator": {
    "type": "Property",
    "value": [
      "Uniper Kraftwerke GmbH",
      "Gemeinschaftskraftwerk Irsching GmbH"
    ]
  },
  "uses": {
    "type": "Relationship",
    "object": [
      "https://openenergyplatform.org/ontology/oeo/OEO_00000292",
      "https://openenergyplatform.org/ontology/oeo/OEO_00010317"
    ]
  },
  "nameplateCapacity": {
    "type": "Property",
    "value": 1894
  },
  "declaredNetCapacity": {
    "type": "Property",
    "value": 1822
  },
  "operationalStatus": {
    "type": "Property",
    "value": "operating"
  },
  "eicCode": {
    "type": "Property",
    "value": "11WD2IRSC000179N"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/PowerPlant/context.jsonld"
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

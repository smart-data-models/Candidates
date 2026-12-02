<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PowerGeneratingUnit
===========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC0-1.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A power generating unit is an energy transformation unit that has the function to produce electrical energy (oeo:OEO_00000334 'power generating unit', Open Energy Ontology v2.14.0, definition verbatim; German 'Kraftwerksblock'). Modelled generically: the specific OEO subclass (gas fired power unit, lignite power unit, wind energy converting unit, PV panel, ...) is carried in oeoClass.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PowerGeneratingUnit'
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
- `oeoClass[uri]`: The specific OEO class of this entity (rdf:type), as the class IRI. OEO v2.14.0 declares 30 classes in the 'power generating unit' hierarchy (this class and all its subclasses), all allowed here: PERC panel = oeo:OEO_00280011; PMSG wind energy converting unit = oeo:OEO_00280008; PV panel = oeo:OEO_00000348; SCIG wind energy converting unit = oeo:OEO_00280017; biofuel power unit = oeo:OEO_00000003; biogas power unit = oeo:OEO_00000005; coal power unit = oeo:OEO_00000008; direct drive wind energy converting unit = oeo:OEO_00280018; fueled power unit = oeo:OEO_00000175; gas fired power unit = oeo:OEO_00000017; gearbox wind energy converting unit = oeo:OEO_00280019; geothermal power unit = oeo:OEO_00000019; hard coal power unit = oeo:OEO_00000021; hydro power unit = oeo:OEO_00010085; hydrogen power unit = oeo:OEO_00000022; lignite power unit = oeo:OEO_00000024; marine current energy converting unit = oeo:OEO_00010108; marine tidal energy converting unit = oeo:OEO_00010109; marine wave energy converting unit = oeo:OEO_00010110; nuclear power unit = oeo:OEO_00000029; oil power unit = oeo:OEO_00000030; power generating unit = oeo:OEO_00000334; power-only generating unit = oeo:OEO_00010401; renewable power unit = oeo:OEO_00010361; solar power unit = oeo:OEO_00000034; solar thermal power unit = oeo:OEO_00000035; solid biomass power unit = oeo:OEO_00000037; steam power unit = oeo:OEO_00310028; waste power unit = oeo:OEO_00000041; wind energy converting unit = oeo:OEO_00000044.
- `partOf[uri]`: The PowerPlant this unit is part of (BFO 'part of').
- `powerPlantOperator[array]`: Name(s) of the power plant operator(s): the agent(s) operating the generation station (oeo:OEO_00140130 'power plant operator' is an agent class in OEO; carried here as the operator's name).
- `uses[array]`: The fuel(s) or energy carrier(s) the object requires as input to work (oeo:OEO_00000503 'uses'), given as OEO class IRIs, e.g. natural gas = oeo:OEO_00000292, mineral oil = oeo:OEO_00010317, lignite = oeo:OEO_00000251, hard coal = oeo:OEO_00000204. Any OEO portion-of-matter / energy-carrier class IRI is allowed.
- `nameplateCapacity[number]`: Nameplate capacity: the maximum power the object can generate under nominal conditions (gross). OEO models this as a quantity value class (oeo:OEO_00230003) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
- `declaredNetCapacity[number]`: Declared net capacity: the maximum power the object can deliver to the electrical grid (gross capacity minus own consumption). OEO models this as a quantity value class (oeo:OEO_00230002) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
- `efficiencyValue[number]`: Efficiency value: the ratio between the useful outputs and the inputs of the energy transformation, as a fraction 0..1 (for storage: round-trip efficiency). OEO models this as a quantity value class (oeo:OEO_00140050) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
- `fullLoadHours[number]`: Full load hours: annual energy generated divided by the declared net capacity. OEO models this as a quantity value class (oeo:OEO_00140144) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
- `netCapacityFactor[number]`: Net capacity factor: net electricity generation over a time step divided by the declared net capacity times the duration of the time step, as a fraction 0..1. OEO models this as a quantity value class (oeo:OEO_00240016) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
- `operationalLifeTime[number]`: Operational life time: the lifetime of the object, measured from the end of construction to the start of decommissioning. OEO models this as a quantity value class (oeo:OEO_00020178) linked through 'has quantity value'; flattened here to a plain number in the stated unit.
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
PowerGeneratingUnit:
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
      - PowerGeneratingUnit
      description: NGSI-LD Entity type. It must be equal to 'PowerGeneratingUnit'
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
      - https://openenergyplatform.org/ontology/oeo/OEO_00280011
      - https://openenergyplatform.org/ontology/oeo/OEO_00280008
      - https://openenergyplatform.org/ontology/oeo/OEO_00000348
      - https://openenergyplatform.org/ontology/oeo/OEO_00280017
      - https://openenergyplatform.org/ontology/oeo/OEO_00000003
      - https://openenergyplatform.org/ontology/oeo/OEO_00000005
      - https://openenergyplatform.org/ontology/oeo/OEO_00000008
      - https://openenergyplatform.org/ontology/oeo/OEO_00280018
      - https://openenergyplatform.org/ontology/oeo/OEO_00000175
      - https://openenergyplatform.org/ontology/oeo/OEO_00000017
      - https://openenergyplatform.org/ontology/oeo/OEO_00280019
      - https://openenergyplatform.org/ontology/oeo/OEO_00000019
      - https://openenergyplatform.org/ontology/oeo/OEO_00000021
      - https://openenergyplatform.org/ontology/oeo/OEO_00010085
      - https://openenergyplatform.org/ontology/oeo/OEO_00000022
      - https://openenergyplatform.org/ontology/oeo/OEO_00000024
      - https://openenergyplatform.org/ontology/oeo/OEO_00010108
      - https://openenergyplatform.org/ontology/oeo/OEO_00010109
      - https://openenergyplatform.org/ontology/oeo/OEO_00010110
      - https://openenergyplatform.org/ontology/oeo/OEO_00000029
      - https://openenergyplatform.org/ontology/oeo/OEO_00000030
      - https://openenergyplatform.org/ontology/oeo/OEO_00000334
      - https://openenergyplatform.org/ontology/oeo/OEO_00010401
      - https://openenergyplatform.org/ontology/oeo/OEO_00010361
      - https://openenergyplatform.org/ontology/oeo/OEO_00000034
      - https://openenergyplatform.org/ontology/oeo/OEO_00000035
      - https://openenergyplatform.org/ontology/oeo/OEO_00000037
      - https://openenergyplatform.org/ontology/oeo/OEO_00310028
      - https://openenergyplatform.org/ontology/oeo/OEO_00000041
      - https://openenergyplatform.org/ontology/oeo/OEO_00000044
      description: 'The specific OEO class of this entity (rdf:type), as the class IRI. OEO v2.14.0 declares 30 classes in the ''power generating unit'' hierarchy (this class and all its subclasses), all allowed here: PERC panel = oeo:OEO_00280011; PMSG wind energy converting unit = oeo:OEO_00280008; PV panel = oeo:OEO_00000348; SCIG wind energy converting unit = oeo:OEO_00280017; biofuel power unit = oeo:OEO_00000003; biogas power unit = oeo:OEO_00000005; coal power unit = oeo:OEO_00000008; direct drive wind energy converting unit = oeo:OEO_00280018; fueled power unit = oeo:OEO_00000175; gas fired power unit = oeo:OEO_00000017; gearbox wind energy converting unit = oeo:OEO_00280019; geothermal power unit = oeo:OEO_00000019; hard coal power unit = oeo:OEO_00000021; hydro power unit = oeo:OEO_00010085; hydrogen power unit = oeo:OEO_00000022; lignite power unit = oeo:OEO_00000024; marine current energy converting unit = oeo:OEO_00010108; marine tidal energy converting unit = oeo:OEO_00010109; marine wave energy converting unit = oeo:OEO_00010110; nuclear power unit = oeo:OEO_00000029; oil power unit = oeo:OEO_00000030; power generating unit = oeo:OEO_00000334; power-only generating unit = oeo:OEO_00010401; renewable power unit = oeo:OEO_00010361; solar power unit = oeo:OEO_00000034; solar thermal power unit = oeo:OEO_00000035; solid biomass power unit = oeo:OEO_00000037; steam power unit = oeo:OEO_00310028; waste power unit = oeo:OEO_00000041; wind energy converting unit = oeo:OEO_00000044.'
      x-ngsi:
        type: Relationship
    partOf:
      type: string
      format: uri
      description: The PowerPlant this unit is part of (BFO 'part of').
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
    efficiencyValue:
      type: number
      minimum: 0
      description: 'Efficiency value: the ratio between the useful outputs and the inputs of the energy transformation, as a fraction 0..1 (for storage: round-trip efficiency). OEO models this as a quantity value class (oeo:OEO_00140050) linked through ''has quantity value''; flattened here to a plain number in the stated unit.'
      x-ngsi:
        type: Property
        units: C62 (ratio)
      maximum: 1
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
    eicCode:
      type: string
      description: ENTSO-E Energy Identification Code (EIC) of this object. Not an OEO term; added because it is the identifier used for generation units, plants and grid nodes in European market data.
      x-ngsi:
        type: Property
  type: object
  description: 'A power generating unit is an energy transformation unit that has the function to produce electrical energy (oeo:OEO_00000334 ''power generating unit'', Open Energy Ontology v2.14.0, definition verbatim; German ''Kraftwerksblock''). Modelled generically: the specific OEO subclass (gas fired power unit, lignite power unit, wind energy converting unit, PV panel, ...) is carried in oeoClass.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: OpenEnergyOntology,OEO,Energy,PowerGeneratingUnit
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/PowerGeneratingUnit/schema.json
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

#### PowerGeneratingUnit NGSI-v2 key-values Example

Here is an example of a PowerGeneratingUnit in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG4000061X",
  "type": "PowerGeneratingUnit",
  "name": "Ulrich Hartmann (Irsching)",
  "alternateName": "Irsching 4",
  "description": "Natural gas combined cycle unit 4 of the Irsching power plant.",
  "source": "Open Power System Data, conventional_power_plants_DE (BNetzA Kraftwerksliste / UBA), record BNA0995",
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
  "oeoClass": "https://openenergyplatform.org/ontology/oeo/OEO_00000017",
  "partOf": "urn:ngsi-ld:PowerPlant:DE-11WD2IRSC000179N",
  "powerPlantOperator": ["Uniper Kraftwerke GmbH"],
  "uses": ["https://openenergyplatform.org/ontology/oeo/OEO_00000292"],
  "nameplateCapacity": 578,
  "declaredNetCapacity": 561,
  "efficiencyValue": 0.604,
  "commissioningEnd": "2011-01-01",
  "operationalStatus": "operating",
  "eicCode": "11WD2IRG4000061X"
}
```

</details>

#### PowerGeneratingUnit NGSI-v2 normalized Example

Here is an example of a PowerGeneratingUnit in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG4000061X",
  "type": "PowerGeneratingUnit",
  "name": {
    "type": "Text",
    "value": "Ulrich Hartmann (Irsching)"
  },
  "alternateName": {
    "type": "Text",
    "value": "Irsching 4"
  },
  "description": {
    "type": "Text",
    "value": "Natural gas combined cycle unit 4 of the Irsching power plant."
  },
  "source": {
    "type": "Text",
    "value": "Open Power System Data, conventional_power_plants_DE (BNetzA Kraftwerksliste / UBA), record BNA0995"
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
    "value": "https://openenergyplatform.org/ontology/oeo/OEO_00000017"
  },
  "partOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:PowerPlant:DE-11WD2IRSC000179N"
  },
  "powerPlantOperator": {
    "type": "StructuredValue",
    "value": [
      "Uniper Kraftwerke GmbH"
    ]
  },
  "uses": {
    "type": "URL",
    "value": [
      "https://openenergyplatform.org/ontology/oeo/OEO_00000292"
    ]
  },
  "nameplateCapacity": {
    "type": "Number",
    "value": 578
  },
  "declaredNetCapacity": {
    "type": "Number",
    "value": 561
  },
  "efficiencyValue": {
    "type": "Number",
    "value": 0.604
  },
  "commissioningEnd": {
    "type": "DateTime",
    "value": "2011-01-01"
  },
  "operationalStatus": {
    "type": "Text",
    "value": "operating"
  },
  "eicCode": {
    "type": "Text",
    "value": "11WD2IRG4000061X"
  }
}
```

</details>

#### PowerGeneratingUnit NGSI-LD key-values Example

Here is an example of a PowerGeneratingUnit in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG4000061X",
  "type": "PowerGeneratingUnit",
  "name": "Ulrich Hartmann (Irsching)",
  "alternateName": "Irsching 4",
  "description": "Natural gas combined cycle unit 4 of the Irsching power plant.",
  "source": "Open Power System Data, conventional_power_plants_DE (BNetzA Kraftwerksliste / UBA), record BNA0995",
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
  "oeoClass": "https://openenergyplatform.org/ontology/oeo/OEO_00000017",
  "partOf": "urn:ngsi-ld:PowerPlant:DE-11WD2IRSC000179N",
  "powerPlantOperator": [
    "Uniper Kraftwerke GmbH"
  ],
  "uses": [
    "https://openenergyplatform.org/ontology/oeo/OEO_00000292"
  ],
  "nameplateCapacity": 578,
  "declaredNetCapacity": 561,
  "efficiencyValue": 0.604,
  "commissioningEnd": "2011-01-01",
  "operationalStatus": "operating",
  "eicCode": "11WD2IRG4000061X",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/PowerGeneratingUnit/context.jsonld"
  ]
}
```

</details>

#### PowerGeneratingUnit NGSI-LD normalized Example

Here is an example of a PowerGeneratingUnit in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerGeneratingUnit:DE-11WD2IRG4000061X",
  "type": "PowerGeneratingUnit",
  "name": {
    "type": "Property",
    "value": "Ulrich Hartmann (Irsching)"
  },
  "alternateName": {
    "type": "Property",
    "value": "Irsching 4"
  },
  "description": {
    "type": "Property",
    "value": "Natural gas combined cycle unit 4 of the Irsching power plant."
  },
  "source": {
    "type": "Property",
    "value": "Open Power System Data, conventional_power_plants_DE (BNetzA Kraftwerksliste / UBA), record BNA0995"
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
    "object": "https://openenergyplatform.org/ontology/oeo/OEO_00000017"
  },
  "partOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PowerPlant:DE-11WD2IRSC000179N"
  },
  "powerPlantOperator": {
    "type": "Property",
    "value": [
      "Uniper Kraftwerke GmbH"
    ]
  },
  "uses": {
    "type": "Relationship",
    "object": [
      "https://openenergyplatform.org/ontology/oeo/OEO_00000292"
    ]
  },
  "nameplateCapacity": {
    "type": "Property",
    "value": 578
  },
  "declaredNetCapacity": {
    "type": "Property",
    "value": 561
  },
  "efficiencyValue": {
    "type": "Property",
    "value": 0.604
  },
  "commissioningEnd": {
    "type": "Property",
    "value": "2011-01-01"
  },
  "operationalStatus": {
    "type": "Property",
    "value": "operating"
  },
  "eicCode": {
    "type": "Property",
    "value": "11WD2IRG4000061X"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-energy-ontology/models/PowerGeneratingUnit/context.jsonld"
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

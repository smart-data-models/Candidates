<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Vehicle
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A vehicle registered in a local entity's vehicle census/registry, used for purposes such as vehicle tax collection or mobility management (edintveh:Vehicle, reusing SAREF4AUTO's saref4auto:Vehicle).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Vehicle'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `licensePlateNumber[string]`: Alphanumeric identifier assigned to the vehicle for registration and identification purposes (edintveh:licensePlateNumber).
- `registeredOwner[uri]`: The person or organisation who owns the vehicle (edintveh:registeredOwner). The source ontology's 'Owner' is a union of Person or Organization; kept as an opaque Relationship since this candidate does not model a generic Person entity (out of scope, and privacy-sensitive) -- may point at this candidate family's existing Organization entity (edint-infraestructura) when the owner is one.
- `vehicleType[string]`: Type of vehicle, from the VehicleType controlled vocabulary (edintveh:vehicleType).
- `propulsionType[string]`: Propulsion type of the vehicle, from the VehiclePropulsionType controlled vocabulary (edintveh:propulsionType).
- `environmentalBadge[string]`: Environmental badge assigned to the vehicle (Spain's DGT distintivo ambiental), from the VehicleEnvironmentalBadge controlled vocabulary (edintveh:environmentalBadge).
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
Vehicle:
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
      - Vehicle
      description: NGSI-LD Entity type. It must be equal to 'Vehicle'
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
    licensePlateNumber:
      type: string
      description: Alphanumeric identifier assigned to the vehicle for registration and identification purposes (edintveh:licensePlateNumber).
      x-ngsi:
        type: Property
    registeredOwner:
      type: string
      format: uri
      description: The person or organisation who owns the vehicle (edintveh:registeredOwner). The source ontology's 'Owner' is a union of Person or Organization; kept as an opaque Relationship since this candidate does not model a generic Person entity (out of scope, and privacy-sensitive) -- may point at this candidate family's existing Organization entity (edint-infraestructura) when the owner is one.
      x-ngsi:
        type: Relationship
    vehicleType:
      type: string
      enum:
      - Ambulance
      - Bus
      - Truck
      - Van
      - Quadricycle
      - OffRoad
      - Car
      - ArticulatedVehicle
      - PRMAdaptedVehicle
      - AdaptableMixedVehicle
      - HousingVehicle
      description: Type of vehicle, from the VehicleType controlled vocabulary (edintveh:vehicleType).
      x-ngsi:
        type: Property
    propulsionType:
      type: string
      enum:
      - ButaneGas
      - Diesel
      - UnleadedGasoline
      - Electric
      - LPG
      - CompressedNaturalGas
      - LiquefiedNaturalGas
      - PluginHybrid
      - NonPluginHybrid
      - Other
      description: Propulsion type of the vehicle, from the VehiclePropulsionType controlled vocabulary (edintveh:propulsionType).
      x-ngsi:
        type: Property
    environmentalBadge:
      type: string
      enum:
      - Eco
      - B
      - C
      - ZeroEmissions
      - NoBadge
      description: Environmental badge assigned to the vehicle (Spain's DGT distintivo ambiental), from the VehicleEnvironmentalBadge controlled vocabulary (edintveh:environmentalBadge).
      x-ngsi:
        type: Property
  type: object
  description: A vehicle registered in a local entity's vehicle census/registry, used for purposes such as vehicle tax collection or mobility management (edintveh:Vehicle, reusing SAREF4AUTO's saref4auto:Vehicle).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,Transportation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-vehiculos/models/Vehicle/schema.json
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

#### Vehicle NGSI-v2 key-values Example

Here is an example of a Vehicle in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:1234ABC",
  "type": "Vehicle",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-vehiculos",
  "licensePlateNumber": "1234ABC",
  "registeredOwner": "urn:ngsi-ld:Organization:10047540",
  "vehicleType": "Van",
  "propulsionType": "Electric",
  "environmentalBadge": "ZeroEmissions"
}
```

</details>

#### Vehicle NGSI-v2 normalized Example

Here is an example of a Vehicle in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:1234ABC",
  "type": "Vehicle",
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-vehiculos"
  },
  "licensePlateNumber": {
    "type": "Text",
    "value": "1234ABC"
  },
  "registeredOwner": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:10047540"
  },
  "vehicleType": {
    "type": "Text",
    "value": "Van"
  },
  "propulsionType": {
    "type": "Text",
    "value": "Electric"
  },
  "environmentalBadge": {
    "type": "Text",
    "value": "ZeroEmissions"
  }
}
```

</details>

#### Vehicle NGSI-LD key-values Example

Here is an example of a Vehicle in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:1234ABC",
  "type": "Vehicle",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-vehiculos",
  "licensePlateNumber": "1234ABC",
  "registeredOwner": "urn:ngsi-ld:Organization:10047540",
  "vehicleType": "Van",
  "propulsionType": "Electric",
  "environmentalBadge": "ZeroEmissions",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-vehiculos/models/Vehicle/context.jsonld"
  ]
}
```

</details>

#### Vehicle NGSI-LD normalized Example

Here is an example of a Vehicle in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:1234ABC",
  "type": "Vehicle",
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-vehiculos"
  },
  "licensePlateNumber": {
    "type": "Property",
    "value": "1234ABC"
  },
  "registeredOwner": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:10047540"
  },
  "vehicleType": {
    "type": "Property",
    "value": "Van"
  },
  "propulsionType": {
    "type": "Property",
    "value": "Electric"
  },
  "environmentalBadge": {
    "type": "Property",
    "value": "ZeroEmissions"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-vehiculos/models/Vehicle/context.jsonld"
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

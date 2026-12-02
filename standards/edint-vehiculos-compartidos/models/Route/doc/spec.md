<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Route
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The path traveled to get from an origin to a destination, for a shared vehicle trip (edintvc:Route).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Route'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `originDock[uri]`: The dock in a station from where the vehicle departed (edintvc:originDock).
- `destinationDock[uri]`: The dock in a station where the vehicle's route ends (edintvc:destinationDock).
- `originSpot[uri]`: The parking spot from where the vehicle's route starts (edintvc:originSpot), edint-aparcamiento's ParkingSpot.
- `destinationSpot[uri]`: The parking spot where the vehicle's route ends (edintvc:destinationSpot), edint-aparcamiento's ParkingSpot.
- `hasWaypoint[array]`: The Waypoint(s) of this route, e.g. reported by a vehicle with GPS (edintvc:hasWaypoint).
- `madeByVehicle[uri]`: The SharedVehicle that made this route (edintvc:madeByVehicle).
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
Route:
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
      - Route
      description: NGSI-LD Entity type. It must be equal to 'Route'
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
    originDock:
      type: string
      format: uri
      description: The dock in a station from where the vehicle departed (edintvc:originDock).
      x-ngsi:
        type: Relationship
    destinationDock:
      type: string
      format: uri
      description: The dock in a station where the vehicle's route ends (edintvc:destinationDock).
      x-ngsi:
        type: Relationship
    originSpot:
      type: string
      format: uri
      description: The parking spot from where the vehicle's route starts (edintvc:originSpot), edint-aparcamiento's ParkingSpot.
      x-ngsi:
        type: Relationship
    destinationSpot:
      type: string
      format: uri
      description: The parking spot where the vehicle's route ends (edintvc:destinationSpot), edint-aparcamiento's ParkingSpot.
      x-ngsi:
        type: Relationship
    hasWaypoint:
      type: array
      items:
        type: string
        format: uri
      description: The Waypoint(s) of this route, e.g. reported by a vehicle with GPS (edintvc:hasWaypoint).
      x-ngsi:
        type: Relationship
    madeByVehicle:
      type: string
      format: uri
      description: The SharedVehicle that made this route (edintvc:madeByVehicle).
      x-ngsi:
        type: Relationship
  type: object
  description: The path traveled to get from an origin to a destination, for a shared vehicle trip (edintvc:Route).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,Transportation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-vehiculos-compartidos/models/Route/schema.json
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

#### Route NGSI-v2 key-values Example

Here is an example of a Route in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Route:BiciMAD-4521-2026-06-03T12",
  "type": "Route",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-vehiculos-compartidos",
  "originDock": "urn:ngsi-ld:Dock:BiciMAD-001-01",
  "destinationDock": "urn:ngsi-ld:Dock:BiciMAD-002-05",
  "madeByVehicle": "urn:ngsi-ld:SharedVehicle:BiciMAD-bike-4521",
  "hasWaypoint": [
    "urn:ngsi-ld:Waypoint:BiciMAD-4521-2026-06-03T12-01"
  ]
}
```

</details>

#### Route NGSI-v2 normalized Example

Here is an example of a Route in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Route:BiciMAD-4521-2026-06-03T12",
  "type": "Route",
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-vehiculos-compartidos"
  },
  "originDock": {
    "type": "URL",
    "value": "urn:ngsi-ld:Dock:BiciMAD-001-01"
  },
  "destinationDock": {
    "type": "URL",
    "value": "urn:ngsi-ld:Dock:BiciMAD-002-05"
  },
  "madeByVehicle": {
    "type": "URL",
    "value": "urn:ngsi-ld:SharedVehicle:BiciMAD-bike-4521"
  },
  "hasWaypoint": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Waypoint:BiciMAD-4521-2026-06-03T12-01"
    ]
  }
}
```

</details>

#### Route NGSI-LD key-values Example

Here is an example of a Route in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Route:BiciMAD-4521-2026-06-03T12",
  "type": "Route",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-vehiculos-compartidos",
  "originDock": "urn:ngsi-ld:Dock:BiciMAD-001-01",
  "destinationDock": "urn:ngsi-ld:Dock:BiciMAD-002-05",
  "madeByVehicle": "urn:ngsi-ld:SharedVehicle:BiciMAD-bike-4521",
  "hasWaypoint": [
    "urn:ngsi-ld:Waypoint:BiciMAD-4521-2026-06-03T12-01"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-vehiculos-compartidos/models/Route/context.jsonld"
  ]
}
```

</details>

#### Route NGSI-LD normalized Example

Here is an example of a Route in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Route:BiciMAD-4521-2026-06-03T12",
  "type": "Route",
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-vehiculos-compartidos"
  },
  "originDock": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Dock:BiciMAD-001-01"
  },
  "destinationDock": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Dock:BiciMAD-002-05"
  },
  "madeByVehicle": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:SharedVehicle:BiciMAD-bike-4521"
  },
  "hasWaypoint": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Waypoint:BiciMAD-4521-2026-06-03T12-01"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-vehiculos-compartidos/models/Route/context.jsonld"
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

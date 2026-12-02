<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PhotovoltaicSystem
==========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A photovoltaic (PV) system that converts sunlight into electricity, installed on a municipal infrastructure element (edintfotov:PhotovoltaicSystem, subclass of geosparql:Feature and sosa:FeatureOfInterest). Ranges from residential rooftops to utility-scale plants.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PhotovoltaicSystem'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `location[object]`: Geojson reference to the item. Point providing the geographical position of the entity.
  - `type[string]`
  - `coordinates[array]`: Coordinates of the Point, in WGS84 [longitude, latitude] order.
- `hasStatus[string]`: Current operational status of the system, from the PhotovoltaicSystemStatus controlled vocabulary (edintfotov:hasStatus).
- `hasUsageType[string]`: How the system connects to the utility grid -- Grid-Connected (net metering/selling excess power, no batteries), Stand-Alone (battery storage, no grid), or Hybrid (grid connection plus battery/other storage) -- from the PhotovoltaicSystemUsageType controlled vocabulary (edintfotov:hasUsageType).
- `installationOrganization[uri]`: The Organization that installed the system (edintfotov:installationOrganization).
- `inServiceDate[date]`: The date the system was put into service (edintfotov:inServiceDate). xsd:date, no time component.
- `installedPhotovoltaicPower[number]`: Total rated capacity of the mounted and connected solar panels, in kW or MW (edintfotov:installedPhotovoltaicPower).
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
PhotovoltaicSystem:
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
      - PhotovoltaicSystem
      description: NGSI-LD Entity type. It must be equal to 'PhotovoltaicSystem'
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
    location:
      type: object
      description: Geojson reference to the item. Point providing the geographical position of the entity.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          minItems: 2
          items:
            type: number
          description: Coordinates of the Point, in WGS84 [longitude, latitude] order.
          x-ngsi:
            type: Property
      required:
      - type
      - coordinates
    hasStatus:
      type: string
      enum:
      - OutOfService
      - Operative
      - Partial
      description: Current operational status of the system, from the PhotovoltaicSystemStatus controlled vocabulary (edintfotov:hasStatus).
      x-ngsi:
        type: Property
    hasUsageType:
      type: string
      enum:
      - Grid
      - StandAlone
      - Hybrid
      description: How the system connects to the utility grid -- Grid-Connected (net metering/selling excess power, no batteries), Stand-Alone (battery storage, no grid), or Hybrid (grid connection plus battery/other storage) -- from the PhotovoltaicSystemUsageType controlled vocabulary (edintfotov:hasUsageType).
      x-ngsi:
        type: Property
    installationOrganization:
      type: string
      format: uri
      description: The Organization that installed the system (edintfotov:installationOrganization).
      x-ngsi:
        type: Relationship
    inServiceDate:
      type: string
      format: date
      description: The date the system was put into service (edintfotov:inServiceDate). xsd:date, no time component.
      x-ngsi:
        type: Property
    installedPhotovoltaicPower:
      type: number
      description: Total rated capacity of the mounted and connected solar panels, in kW or MW (edintfotov:installedPhotovoltaicPower).
      x-ngsi:
        type: Property
  type: object
  description: A photovoltaic (PV) system that converts sunlight into electricity, installed on a municipal infrastructure element (edintfotov:PhotovoltaicSystem, subclass of geosparql:Feature and sosa:FeatureOfInterest). Ranges from residential rooftops to utility-scale plants.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure,Energy
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-fotovoltaica/models/PhotovoltaicSystem/schema.json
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

#### PhotovoltaicSystem NGSI-v2 key-values Example

Here is an example of a PhotovoltaicSystem in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PhotovoltaicSystem:mun-mad-04-roof",
  "type": "PhotovoltaicSystem",
  "name": "Instalación fotovoltaica - Centro de Día Municipal Nicanor Barroso",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-fotovoltaica",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.6597,
      40.4082
    ]
  },
  "hasStatus": "Operative",
  "hasUsageType": "Grid",
  "installationOrganization": "urn:ngsi-ld:Organization:10047540",
  "inServiceDate": "2025-06-01",
  "installedPhotovoltaicPower": 42.5
}
```

</details>

#### PhotovoltaicSystem NGSI-v2 normalized Example

Here is an example of a PhotovoltaicSystem in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PhotovoltaicSystem:mun-mad-04-roof",
  "type": "PhotovoltaicSystem",
  "name": {
    "type": "Text",
    "value": "Instalación fotovoltaica - Centro de Día Municipal Nicanor Barroso"
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-fotovoltaica"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.6597,
        40.4082
      ]
    }
  },
  "hasStatus": {
    "type": "Text",
    "value": "Operative"
  },
  "hasUsageType": {
    "type": "Text",
    "value": "Grid"
  },
  "installationOrganization": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:10047540"
  },
  "inServiceDate": {
    "type": "DateTime",
    "value": "2025-06-01"
  },
  "installedPhotovoltaicPower": {
    "type": "Number",
    "value": 42.5
  }
}
```

</details>

#### PhotovoltaicSystem NGSI-LD key-values Example

Here is an example of a PhotovoltaicSystem in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PhotovoltaicSystem:mun-mad-04-roof",
  "type": "PhotovoltaicSystem",
  "name": "Instalación fotovoltaica - Centro de Día Municipal Nicanor Barroso",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-fotovoltaica",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.6597,
      40.4082
    ]
  },
  "hasStatus": "Operative",
  "hasUsageType": "Grid",
  "installationOrganization": "urn:ngsi-ld:Organization:10047540",
  "inServiceDate": "2025-06-01",
  "installedPhotovoltaicPower": 42.5,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-fotovoltaica/models/PhotovoltaicSystem/context.jsonld"
  ]
}
```

</details>

#### PhotovoltaicSystem NGSI-LD normalized Example

Here is an example of a PhotovoltaicSystem in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PhotovoltaicSystem:mun-mad-04-roof",
  "type": "PhotovoltaicSystem",
  "name": {
    "type": "Property",
    "value": "Instalación fotovoltaica - Centro de Día Municipal Nicanor Barroso"
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-fotovoltaica"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.6597,
        40.4082
      ]
    }
  },
  "hasStatus": {
    "type": "Property",
    "value": "Operative"
  },
  "hasUsageType": {
    "type": "Property",
    "value": "Grid"
  },
  "installationOrganization": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:10047540"
  },
  "inServiceDate": {
    "type": "Property",
    "value": "2025-06-01"
  },
  "installedPhotovoltaicPower": {
    "type": "Property",
    "value": 42.5
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-fotovoltaica/models/PhotovoltaicSystem/context.jsonld"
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

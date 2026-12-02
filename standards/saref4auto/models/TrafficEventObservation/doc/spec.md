<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: TrafficEventObservation
===============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4auto)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Act of carrying out an observation resulting in a traffic event description (s4auto:TrafficEventObservation, subclass of saref:Observation). saref:hasResult links to the cause of the traffic event (TrafficEventCause); s4auto:affectsTrafficDirection links to the traffic direction the event affects.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'TrafficEventObservation'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `location[object]`: Geojson reference to the item. WGS84 position, modeling s4auto:Position / s4auto:GeoPosition.
  - `type[string]`
  - `coordinates[array]`: Coordinates of the Point, in WGS84 [longitude, latitude] order.
- `dateObserved[date-time]`: Time at which the traffic event was observed. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `affectsTrafficDirection[string]`: Traffic direction affected by the observed event, relative to the event position (s4auto:affectsTrafficDirection, s4auto:TrafficDirection_*).
- `eventCause[uri]`: The TrafficEventCause describing the cause of this traffic event (saref:hasResult).
- `observedBy[uri]`: The sensor/device/road side unit that made this observation (saref:madeBySensor).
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
TrafficEventObservation:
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
      - TrafficEventObservation
      description: NGSI-LD Entity type. It must be equal to 'TrafficEventObservation'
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
      description: Geojson reference to the item. WGS84 position, modeling s4auto:Position / s4auto:GeoPosition.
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
    dateObserved:
      type: string
      format: date-time
      description: Time at which the traffic event was observed.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    affectsTrafficDirection:
      type: string
      enum:
      - allTrafficDirections
      - upstreamTraffic
      - downstreamTraffic
      - oppositeTraffic
      description: Traffic direction affected by the observed event, relative to the event position (s4auto:affectsTrafficDirection, s4auto:TrafficDirection_*).
      x-ngsi:
        type: Property
    eventCause:
      type: string
      format: uri
      description: The TrafficEventCause describing the cause of this traffic event (saref:hasResult).
      x-ngsi:
        type: Relationship
    observedBy:
      type: string
      format: uri
      description: The sensor/device/road side unit that made this observation (saref:madeBySensor).
      x-ngsi:
        type: Relationship
  type: object
  description: Act of carrying out an observation resulting in a traffic event description (s4auto:TrafficEventObservation, subclass of saref:Observation). saref:hasResult links to the cause of the traffic event (TrafficEventCause); s4auto:affectsTrafficDirection links to the traffic direction the event affects.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AUTO,Transportation,ConnectedAndAutomatedVehicles,ITS
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/TrafficEventObservation/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4auto
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### TrafficEventObservation NGSI-v2 key-values Example

Here is an example of a TrafficEventObservation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficEventObservation:example001",
  "type": "TrafficEventObservation",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.177,
      41.387
    ]
  },
  "dateObserved": "2026-10-14T07:45:00Z",
  "affectsTrafficDirection": "downstreamTraffic",
  "eventCause": "urn:ngsi-ld:TrafficEventCause:Accident",
  "observedBy": "urn:ngsi-ld:RoadSideSensor:barcelona-highway-km12"
}
```

</details>

#### TrafficEventObservation NGSI-v2 normalized Example

Here is an example of a TrafficEventObservation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficEventObservation:example001",
  "type": "TrafficEventObservation",
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        2.177,
        41.387
      ]
    }
  },
  "dateObserved": {
    "type": "DateTime",
    "value": "2026-10-14T07:45:00Z"
  },
  "affectsTrafficDirection": {
    "type": "Text",
    "value": "downstreamTraffic"
  },
  "eventCause": {
    "type": "URL",
    "value": "urn:ngsi-ld:TrafficEventCause:Accident"
  },
  "observedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:RoadSideSensor:barcelona-highway-km12"
  }
}
```

</details>

#### TrafficEventObservation NGSI-LD key-values Example

Here is an example of a TrafficEventObservation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficEventObservation:example001",
  "type": "TrafficEventObservation",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.177,
      41.387
    ]
  },
  "dateObserved": "2026-10-14T07:45:00Z",
  "affectsTrafficDirection": "downstreamTraffic",
  "eventCause": "urn:ngsi-ld:TrafficEventCause:Accident",
  "observedBy": "urn:ngsi-ld:RoadSideSensor:barcelona-highway-km12",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/TrafficEventObservation/context.jsonld"
  ]
}
```

</details>

#### TrafficEventObservation NGSI-LD normalized Example

Here is an example of a TrafficEventObservation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficEventObservation:example001",
  "type": "TrafficEventObservation",
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        2.177,
        41.387
      ]
    }
  },
  "dateObserved": {
    "type": "Property",
    "value": "2026-10-14T07:45:00Z"
  },
  "affectsTrafficDirection": {
    "type": "Property",
    "value": "downstreamTraffic"
  },
  "eventCause": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TrafficEventCause:Accident"
  },
  "observedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:RoadSideSensor:barcelona-highway-km12"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/TrafficEventObservation/context.jsonld"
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

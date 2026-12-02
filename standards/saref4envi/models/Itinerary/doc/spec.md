<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Itinerary
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4envi/Itinerary. Set of road segments that make up the route taken by a waste collection vehicle, from its depot to the collection points on its round and finally to a waste processing site. Subclass of geo:Feature and saref:FeatureOfInterest (ETSI TS 103 410-2 clause 6.2.2.1.3).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Itinerary'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: Geolocation of the itinerary, expressed as a GeoJSON LineString.
  - `type[string]`
  - `coordinates[array]`
- `consistsOf[array]`: An itinerary consists of one or more road segments (ontology restriction: allValuesFrom RoadSegment). Links to RoadSegment entities. Model: [https://saref.etsi.org/core/consistsOf](https://saref.etsi.org/core/consistsOf)
- `averageSpeedLimit[number]`: Mean speed limit for a road segment or an itinerary. Unit: km/h; not fixed by the ontology. Model: [https://saref.etsi.org/saref4envi/AverageSpeedLimit](https://saref.etsi.org/saref4envi/AverageSpeedLimit)
- `length[number]`: Length in distance of a journey or an itinerary. Unit: kilometre (km); not fixed by the ontology. Model: [https://saref.etsi.org/saref4envi/Length](https://saref.etsi.org/saref4envi/Length)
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
Itinerary:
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
      - Itinerary
      description: NGSI-LD Entity type. It must be equal to 'Itinerary'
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
      description: A sequence of characters giving the source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    location:
      type: object
      description: Geolocation of the itinerary, expressed as a GeoJSON LineString.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - LineString
        coordinates:
          type: array
          items: {}
    consistsOf:
      type: array
      items:
        type: string
        format: uri
      description: 'An itinerary consists of one or more road segments (ontology restriction: allValuesFrom RoadSegment). Links to RoadSegment entities.'
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/core/consistsOf
    averageSpeedLimit:
      type: number
      description: 'Mean speed limit for a road segment or an itinerary. Unit: km/h; not fixed by the ontology.'
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/AverageSpeedLimit
    length:
      type: number
      description: 'Length in distance of a journey or an itinerary. Unit: kilometre (km); not fixed by the ontology.'
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/Length
  type: object
  description: https://saref.etsi.org/saref4envi/Itinerary. Set of road segments that make up the route taken by a waste collection vehicle, from its depot to the collection points on its round and finally to a waste processing site. Subclass of geo:Feature and saref:FeatureOfInterest (ETSI TS 103 410-2 clause 6.2.2.1.3).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENVI,WasteManagement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Itinerary/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Itinerary NGSI-v2 key-values Example

Here is an example of a Itinerary in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Itinerary:eixample-round-monday-am",
  "type": "Itinerary",
  "dateCreated": "2026-01-20T10:00:00Z",
  "dateModified": "2026-09-25T06:15:00Z",
  "source": "https://example.org/waste-management/itineraries/eixample-round-monday-am",
  "dataProvider": "AjuntamentDeBarcelona",
  "location": {
    "type": "LineString",
    "coordinates": [
      [2.1263, 41.3453],
      [2.1420, 41.3620],
      [2.1589, 41.3879],
      [2.1610, 41.3950]
    ]
  },
  "consistsOf": [
    "urn:ngsi-ld:RoadSegment:seg-001",
    "urn:ngsi-ld:RoadSegment:seg-002"
  ],
  "averageSpeedLimit": 30,
  "length": 12.5
}
```

</details>

#### Itinerary NGSI-v2 normalized Example

Here is an example of a Itinerary in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Itinerary:eixample-round-monday-am",
  "type": "Itinerary",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-20T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-09-25T06:15:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://example.org/waste-management/itineraries/eixample-round-monday-am"
  },
  "dataProvider": {
    "type": "Text",
    "value": "AjuntamentDeBarcelona"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "LineString",
      "coordinates": [
        [
          2.1263,
          41.3453
        ],
        [
          2.142,
          41.362
        ],
        [
          2.1589,
          41.3879
        ],
        [
          2.161,
          41.395
        ]
      ]
    }
  },
  "consistsOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:RoadSegment:seg-001",
      "urn:ngsi-ld:RoadSegment:seg-002"
    ]
  },
  "averageSpeedLimit": {
    "type": "Number",
    "value": 30
  },
  "length": {
    "type": "Number",
    "value": 12.5
  }
}
```

</details>

#### Itinerary NGSI-LD key-values Example

Here is an example of a Itinerary in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Itinerary:eixample-round-monday-am",
  "type": "Itinerary",
  "dateCreated": "2026-01-20T10:00:00Z",
  "dateModified": "2026-09-25T06:15:00Z",
  "source": "https://example.org/waste-management/itineraries/eixample-round-monday-am",
  "dataProvider": "AjuntamentDeBarcelona",
  "location": {
    "type": "LineString",
    "coordinates": [
      [
        2.1263,
        41.3453
      ],
      [
        2.142,
        41.362
      ],
      [
        2.1589,
        41.3879
      ],
      [
        2.161,
        41.395
      ]
    ]
  },
  "consistsOf": [
    "urn:ngsi-ld:RoadSegment:seg-001",
    "urn:ngsi-ld:RoadSegment:seg-002"
  ],
  "averageSpeedLimit": 30,
  "length": 12.5,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Itinerary/context.jsonld"
  ]
}
```

</details>

#### Itinerary NGSI-LD normalized Example

Here is an example of a Itinerary in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Itinerary:eixample-round-monday-am",
  "type": "Itinerary",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-20T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-09-25T06:15:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://example.org/waste-management/itineraries/eixample-round-monday-am"
  },
  "dataProvider": {
    "type": "Property",
    "value": "AjuntamentDeBarcelona"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "LineString",
      "coordinates": [
        [
          2.1263,
          41.3453
        ],
        [
          2.142,
          41.362
        ],
        [
          2.1589,
          41.3879
        ],
        [
          2.161,
          41.395
        ]
      ]
    }
  },
  "consistsOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:RoadSegment:seg-001",
      "urn:ngsi-ld:RoadSegment:seg-002"
    ]
  },
  "averageSpeedLimit": {
    "type": "Property",
    "value": 30
  },
  "length": {
    "type": "Property",
    "value": 12.5
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Itinerary/context.jsonld"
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

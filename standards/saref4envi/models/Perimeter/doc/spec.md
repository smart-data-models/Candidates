<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Perimeter
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4envi/Perimeter. Spatial extent considered as containing: (1) the attributee or attributees of a container, or (2) the generator or generators of a waste flux. Subclass of geo:Feature and saref:FeatureOfInterest (ETSI TS 103 410-2 clause 6.2.1.1.2); base class for s4envi:Building, s4envi:City, s4envi:Neighbourhood and s4envi:CollectionOfBuildings, whose own models document only their own additional attributes and inherit this model's attributes, including location, consistsOf and population.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Perimeter'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: Geolocation of the perimeter, expressed as a GeoJSON Polygon.
  - `type[string]`
  - `coordinates[array]`
- `consistsOf[array]`: A perimeter consists of the generator(s) of a waste flux (ontology restriction: at least one). Links to WasteProducer entities. Model: [https://saref.etsi.org/core/consistsOf](https://saref.etsi.org/core/consistsOf)
- `population[integer]`: Total number of people living within a perimeter. Model: [https://saref.etsi.org/saref4envi/Population](https://saref.etsi.org/saref4envi/Population)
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
Perimeter:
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
      - Perimeter
      description: NGSI-LD Entity type. It must be equal to 'Perimeter'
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
      description: Geolocation of the perimeter, expressed as a GeoJSON Polygon.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Polygon
        coordinates:
          type: array
          items: {}
    consistsOf:
      type: array
      items:
        type: string
        format: uri
      description: 'A perimeter consists of the generator(s) of a waste flux (ontology restriction: at least one). Links to WasteProducer entities.'
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/core/consistsOf
    population:
      type: integer
      description: Total number of people living within a perimeter.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/Population
  type: object
  description: 'https://saref.etsi.org/saref4envi/Perimeter. Spatial extent considered as containing: (1) the attributee or attributees of a container, or (2) the generator or generators of a waste flux. Subclass of geo:Feature and saref:FeatureOfInterest (ETSI TS 103 410-2 clause 6.2.1.1.2); base class for s4envi:Building, s4envi:City, s4envi:Neighbourhood and s4envi:CollectionOfBuildings, whose own models document only their own additional attributes and inherit this model''s attributes, including location, consistsOf and population.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENVI,SmartCities
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Perimeter/schema.json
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

#### Perimeter NGSI-v2 key-values Example

Here is an example of a Perimeter in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Perimeter:barcelona-eixample-perimeter",
  "type": "Perimeter",
  "dateCreated": "2026-01-10T08:00:00Z",
  "dateModified": "2026-09-20T10:15:00Z",
  "source": "https://example.org/urban-planning/perimeters/eixample",
  "dataProvider": "AjuntamentDeBarcelona",
  "location": {
    "type": "Polygon",
    "coordinates": [
      [
        [2.1534, 41.3850],
        [2.1650, 41.3850],
        [2.1650, 41.3920],
        [2.1534, 41.3920],
        [2.1534, 41.3850]
      ]
    ]
  },
  "consistsOf": [
    "urn:ngsi-ld:WasteProducer:eixample-household-cluster-01",
    "urn:ngsi-ld:WasteProducer:eixample-commercial-cluster-02"
  ],
  "population": 265000
}
```

</details>

#### Perimeter NGSI-v2 normalized Example

Here is an example of a Perimeter in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Perimeter:barcelona-eixample-perimeter",
  "type": "Perimeter",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T08:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-09-20T10:15:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://example.org/urban-planning/perimeters/eixample"
  },
  "dataProvider": {
    "type": "Text",
    "value": "AjuntamentDeBarcelona"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Polygon",
      "coordinates": [
        [
          [
            2.1534,
            41.385
          ],
          [
            2.165,
            41.385
          ],
          [
            2.165,
            41.392
          ],
          [
            2.1534,
            41.392
          ],
          [
            2.1534,
            41.385
          ]
        ]
      ]
    }
  },
  "consistsOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:WasteProducer:eixample-household-cluster-01",
      "urn:ngsi-ld:WasteProducer:eixample-commercial-cluster-02"
    ]
  },
  "population": {
    "type": "Number",
    "value": 265000
  }
}
```

</details>

#### Perimeter NGSI-LD key-values Example

Here is an example of a Perimeter in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Perimeter:barcelona-eixample-perimeter",
  "type": "Perimeter",
  "dateCreated": "2026-01-10T08:00:00Z",
  "dateModified": "2026-09-20T10:15:00Z",
  "source": "https://example.org/urban-planning/perimeters/eixample",
  "dataProvider": "AjuntamentDeBarcelona",
  "location": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          2.1534,
          41.385
        ],
        [
          2.165,
          41.385
        ],
        [
          2.165,
          41.392
        ],
        [
          2.1534,
          41.392
        ],
        [
          2.1534,
          41.385
        ]
      ]
    ]
  },
  "consistsOf": [
    "urn:ngsi-ld:WasteProducer:eixample-household-cluster-01",
    "urn:ngsi-ld:WasteProducer:eixample-commercial-cluster-02"
  ],
  "population": 265000,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Perimeter/context.jsonld"
  ]
}
```

</details>

#### Perimeter NGSI-LD normalized Example

Here is an example of a Perimeter in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Perimeter:barcelona-eixample-perimeter",
  "type": "Perimeter",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T08:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-09-20T10:15:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://example.org/urban-planning/perimeters/eixample"
  },
  "dataProvider": {
    "type": "Property",
    "value": "AjuntamentDeBarcelona"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Polygon",
      "coordinates": [
        [
          [
            2.1534,
            41.385
          ],
          [
            2.165,
            41.385
          ],
          [
            2.165,
            41.392
          ],
          [
            2.1534,
            41.392
          ],
          [
            2.1534,
            41.385
          ]
        ]
      ]
    }
  },
  "consistsOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:WasteProducer:eixample-household-cluster-01",
      "urn:ngsi-ld:WasteProducer:eixample-commercial-cluster-02"
    ]
  },
  "population": {
    "type": "Property",
    "value": 265000
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Perimeter/context.jsonld"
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

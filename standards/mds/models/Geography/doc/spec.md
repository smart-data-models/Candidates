<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Geography
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An MDS geography: an immutable, versioned GeoJSON area published by an agency (municipal boundary, policy zone, stop area, district, ...) that policies, events and reports refer to. (MDS 2.1.0, geography/README.md section 'Geography Fields'; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Geography:&lt;geography_id&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Geography'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: Name of geography. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/name](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/name)
- `description[string]`: Detailed description of geography. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/description](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/description)
- `geography_type[string]`: Type of geography, e.g. 'municipal_boundary' or 'council_district' or custom text. See Geography Type. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/geography_type](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/geography_type)
- `geography_id[uuid]`: Unique ID of geography. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/geography_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/geography_id)
- `geography_json[object]`: The GeoJSON that defines the geographical coordinates. A GeoJSON FeatureCollection. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/geography_json](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/geography_json)
  - `type[string]`
  - `features[array]`
- `effective_date[integer]`: The date at which a Geography is considered live. Must be at or after 'published_date'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/effective_date](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/effective_date)
- `published_date[integer]`: Time that the geography was published, i.e. made immutable. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/published_date](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/published_date)
- `retire_date[integer]`: Time that the geography is slated to retire. Once the retire date is passed, new policies can no longer reference it and old policies referencing it should be updated. Retired geographies should continue to be returned in the geographies list. Must be after 'effective_date'. Geographies referencing others with 'prev_geographies' immediately replace the previous ones. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/retire_date](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/retire_date)
- `prev_geographies[array]`: Unique IDs of prior geographies replaced by this one. Points to Geography entities (urn:ngsi-ld:Geography:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/prev_geographies](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/prev_geographies)
- `location[object]`: Geojson reference to the item. Not an MDS field (Smart Data Models addition): the geometries of the features of geography_json merged into one GeoJSON geometry (Polygons/MultiPolygons into a MultiPolygon, Points into a MultiPoint), so that NGSI-LD geo-queries work. The MDS object is kept unchanged.
  - `type[string]`
  - `coordinates[array]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `geography_id`
- `geography_json`
- `id`
- `name`
- `published_date`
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
Geography:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Geography:<geography_id>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Geography
      description: NGSI-LD Entity type. It must be equal to 'Geography'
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
      description: Name of geography.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/name
    description:
      type: string
      description: Detailed description of geography.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/description
    geography_type:
      type: string
      description: Type of geography, e.g. 'municipal_boundary' or 'council_district' or custom text. See Geography Type.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/geography_type
    geography_id:
      type: string
      format: uuid
      description: Unique ID of geography.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/geography_id
    geography_json:
      type: object
      description: The GeoJSON that defines the geographical coordinates. A GeoJSON FeatureCollection.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/geography_json
      properties:
        type:
          type: string
          enum:
          - FeatureCollection
        features:
          type: array
      required:
      - type
      - features
    effective_date:
      type: integer
      minimum: 0
      description: The date at which a Geography is considered live. Must be at or after 'published_date'
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/effective_date
        units: milliseconds since the Unix epoch (MDS Timestamp).
    published_date:
      type: integer
      minimum: 0
      description: Time that the geography was published, i.e. made immutable
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/published_date
        units: milliseconds since the Unix epoch (MDS Timestamp).
    retire_date:
      type: integer
      minimum: 0
      description: Time that the geography is slated to retire. Once the retire date is passed, new policies can no longer reference it and old policies referencing it should be updated. Retired geographies should continue to be returned in the geographies list. Must be after 'effective_date'. Geographies referencing others with 'prev_geographies' immediately replace the previous ones
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/retire_date
        units: milliseconds since the Unix epoch (MDS Timestamp).
    prev_geographies:
      type: array
      uniqueItems: true
      items:
        type: string
        format: uri
      description: Unique IDs of prior geographies replaced by this one. Points to Geography entities (urn:ngsi-ld:Geography:<MDS UUID>).
      x-ngsi:
        type: Relationship
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/geography/README.md#geography-fields/prev_geographies
    location:
      type: object
      description: 'Geojson reference to the item. Not an MDS field (Smart Data Models addition): the geometries of the features of geography_json merged into one GeoJSON geometry (Polygons/MultiPolygons into a MultiPolygon, Points into a MultiPoint), so that NGSI-LD geo-queries work. The MDS object is kept unchanged.'
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
          - MultiPoint
          - LineString
          - MultiLineString
          - Polygon
          - MultiPolygon
        coordinates:
          type: array
      required:
      - type
      - coordinates
  type: object
  description: 'An MDS geography: an immutable, versioned GeoJSON area published by an agency (municipal boundary, policy zone, stop area, district, ...) that policies, events and reports refer to. (MDS 2.1.0, geography/README.md section ''Geography Fields''; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)'
  required:
  - id
  - type
  - name
  - geography_id
  - geography_json
  - published_date
  x-version: 0.0.1
  x-model-tags: MDS,OpenMobilityFoundation,SharedMobility,Micromobility,MobilityRegulation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Geography/schema.json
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

#### Geography NGSI-v2 key-values Example

Here is an example of a Geography in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Geography:e00535dd-d8ff-4b1b-920d-34e7404d0208",
  "type": "Geography",
  "name": "Municipal Boundary",
  "description": "Full municipal jurisdiction for the combined city/county",
  "geography_type": "municipal_boundary",
  "geography_id": "e00535dd-d8ff-4b1b-920d-34e7404d0208",
  "geography_json": {
    "type": "FeatureCollection",
    "name": "municpal-area",
    "crs": {
      "type": "name",
      "properties": {
        "name": "urn:ogc:def:crs:OGC:1.3:CRS84"
      }
    },
    "features": [
      {
        "type": "Feature",
        "properties": {
          "OBJECTID": 5,
          "Id": 0,
          "Sq_Mi": 60.550265754,
          "Shape_Leng": 185901.063827,
          "Shape_Area": 1663704916.55
        },
        "geometry": {
          "type": "MultiPolygon",
          "coordinates": [
            [
              [
                [
                  -85.58527205,
                  38.33943051
                ],
                [
                  -85.57472593,
                  38.33397682
                ],
                [
                  -85.56132152,
                  38.33712447
                ],
                [
                  -85.46820576,
                  38.28530907
                ],
                [
                  -85.40489897,
                  38.26372993
                ],
                [
                  -85.42882965,
                  38.11838268
                ],
                [
                  -85.47990054,
                  38.10012788
                ],
                [
                  -85.5156694,
                  38.0888458
                ],
                [
                  -85.55727019,
                  38.0738407
                ],
                [
                  -85.71257769,
                  38.08731067
                ],
                [
                  -85.87491706,
                  38.04249755
                ],
                [
                  -85.9127894,
                  38.02065209
                ],
                [
                  -85.91386636,
                  38.01084294
                ],
                [
                  -85.92296871,
                  38.00835825
                ],
                [
                  -85.93439332,
                  37.99721021
                ],
                [
                  -85.94504404,
                  38.00242617
                ],
                [
                  -85.92365375,
                  38.02485602
                ],
                [
                  -85.91897861,
                  38.04069909
                ],
                [
                  -85.91615965,
                  38.06363497
                ],
                [
                  -85.90503869,
                  38.08999571
                ],
                [
                  -85.90447161,
                  38.10704281
                ],
                [
                  -85.90909604,
                  38.14234149
                ],
                [
                  -85.90694183,
                  38.16551688
                ],
                [
                  -85.8960499,
                  38.18545067
                ],
                [
                  -85.87498805,
                  38.20769732
                ],
                [
                  -85.85167377,
                  38.22260746
                ],
                [
                  -85.8388626,
                  38.24053623
                ],
                [
                  -85.83604951,
                  38.2654566
                ],
                [
                  -85.82906505,
                  38.27655435
                ],
                [
                  -85.81454622,
                  38.28300985
                ],
                [
                  -85.78805785,
                  38.28835803
                ],
                [
                  -85.77307441,
                  38.28576107
                ],
                [
                  -85.76092171,
                  38.2719139
                ],
                [
                  -85.74159518,
                  38.26766835
                ],
                [
                  -85.67996168,
                  38.29758455
                ],
                [
                  -85.65437319,
                  38.32535197
                ],
                [
                  -85.6386343,
                  38.36385737
                ],
                [
                  -85.63781707,
                  38.38023911
                ],
                [
                  -85.56941279,
                  38.34175185
                ],
                [
                  -85.58527205,
                  38.33943051
                ]
              ]
            ]
          ]
        }
      }
    ]
  },
  "effective_date": 1570034561834,
  "published_date": 1570035222868,
  "prev_geographies": [
    "urn:ngsi-ld:Geography:40d78c83-493f-40ad-8aba-a1ef036c5ffa"
  ],
  "location": {
    "type": "MultiPolygon",
    "coordinates": [
      [
        [
          [
            -85.58527205,
            38.33943051
          ],
          [
            -85.57472593,
            38.33397682
          ],
          [
            -85.56132152,
            38.33712447
          ],
          [
            -85.46820576,
            38.28530907
          ],
          [
            -85.40489897,
            38.26372993
          ],
          [
            -85.42882965,
            38.11838268
          ],
          [
            -85.47990054,
            38.10012788
          ],
          [
            -85.5156694,
            38.0888458
          ],
          [
            -85.55727019,
            38.0738407
          ],
          [
            -85.71257769,
            38.08731067
          ],
          [
            -85.87491706,
            38.04249755
          ],
          [
            -85.9127894,
            38.02065209
          ],
          [
            -85.91386636,
            38.01084294
          ],
          [
            -85.92296871,
            38.00835825
          ],
          [
            -85.93439332,
            37.99721021
          ],
          [
            -85.94504404,
            38.00242617
          ],
          [
            -85.92365375,
            38.02485602
          ],
          [
            -85.91897861,
            38.04069909
          ],
          [
            -85.91615965,
            38.06363497
          ],
          [
            -85.90503869,
            38.08999571
          ],
          [
            -85.90447161,
            38.10704281
          ],
          [
            -85.90909604,
            38.14234149
          ],
          [
            -85.90694183,
            38.16551688
          ],
          [
            -85.8960499,
            38.18545067
          ],
          [
            -85.87498805,
            38.20769732
          ],
          [
            -85.85167377,
            38.22260746
          ],
          [
            -85.8388626,
            38.24053623
          ],
          [
            -85.83604951,
            38.2654566
          ],
          [
            -85.82906505,
            38.27655435
          ],
          [
            -85.81454622,
            38.28300985
          ],
          [
            -85.78805785,
            38.28835803
          ],
          [
            -85.77307441,
            38.28576107
          ],
          [
            -85.76092171,
            38.2719139
          ],
          [
            -85.74159518,
            38.26766835
          ],
          [
            -85.67996168,
            38.29758455
          ],
          [
            -85.65437319,
            38.32535197
          ],
          [
            -85.6386343,
            38.36385737
          ],
          [
            -85.63781707,
            38.38023911
          ],
          [
            -85.56941279,
            38.34175185
          ],
          [
            -85.58527205,
            38.33943051
          ]
        ]
      ]
    ]
  },
  "source": "Real example published by the Open Mobility Foundation in the MDS repository (geography/examples/municipal-boundary.json, tag 2.1.0): the Louisville Metro (KY) municipal boundary geography. CC BY 4.0, Open Mobility Foundation. prev_geographies UUIDs turned into NGSI-LD URNs; location derived from geography_json."
}
```

</details>

#### Geography NGSI-v2 normalized Example

Here is an example of a Geography in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Geography:e00535dd-d8ff-4b1b-920d-34e7404d0208",
  "type": "Geography",
  "name": {
    "type": "Text",
    "value": "Municipal Boundary"
  },
  "description": {
    "type": "Text",
    "value": "Full municipal jurisdiction for the combined city/county"
  },
  "geography_type": {
    "type": "Text",
    "value": "municipal_boundary"
  },
  "geography_id": {
    "type": "Text",
    "value": "e00535dd-d8ff-4b1b-920d-34e7404d0208"
  },
  "geography_json": {
    "type": "StructuredValue",
    "value": {
      "type": "FeatureCollection",
      "name": "municpal-area",
      "crs": {
        "type": "name",
        "properties": {
          "name": "urn:ogc:def:crs:OGC:1.3:CRS84"
        }
      },
      "features": [
        {
          "type": "Feature",
          "properties": {
            "OBJECTID": 5,
            "Id": 0,
            "Sq_Mi": 60.550265754,
            "Shape_Leng": 185901.063827,
            "Shape_Area": 1663704916.55
          },
          "geometry": {
            "type": "MultiPolygon",
            "coordinates": [
              [
                [
                  [
                    -85.58527205,
                    38.33943051
                  ],
                  [
                    -85.57472593,
                    38.33397682
                  ],
                  [
                    -85.56132152,
                    38.33712447
                  ],
                  [
                    -85.46820576,
                    38.28530907
                  ],
                  [
                    -85.40489897,
                    38.26372993
                  ],
                  [
                    -85.42882965,
                    38.11838268
                  ],
                  [
                    -85.47990054,
                    38.10012788
                  ],
                  [
                    -85.5156694,
                    38.0888458
                  ],
                  [
                    -85.55727019,
                    38.0738407
                  ],
                  [
                    -85.71257769,
                    38.08731067
                  ],
                  [
                    -85.87491706,
                    38.04249755
                  ],
                  [
                    -85.9127894,
                    38.02065209
                  ],
                  [
                    -85.91386636,
                    38.01084294
                  ],
                  [
                    -85.92296871,
                    38.00835825
                  ],
                  [
                    -85.93439332,
                    37.99721021
                  ],
                  [
                    -85.94504404,
                    38.00242617
                  ],
                  [
                    -85.92365375,
                    38.02485602
                  ],
                  [
                    -85.91897861,
                    38.04069909
                  ],
                  [
                    -85.91615965,
                    38.06363497
                  ],
                  [
                    -85.90503869,
                    38.08999571
                  ],
                  [
                    -85.90447161,
                    38.10704281
                  ],
                  [
                    -85.90909604,
                    38.14234149
                  ],
                  [
                    -85.90694183,
                    38.16551688
                  ],
                  [
                    -85.8960499,
                    38.18545067
                  ],
                  [
                    -85.87498805,
                    38.20769732
                  ],
                  [
                    -85.85167377,
                    38.22260746
                  ],
                  [
                    -85.8388626,
                    38.24053623
                  ],
                  [
                    -85.83604951,
                    38.2654566
                  ],
                  [
                    -85.82906505,
                    38.27655435
                  ],
                  [
                    -85.81454622,
                    38.28300985
                  ],
                  [
                    -85.78805785,
                    38.28835803
                  ],
                  [
                    -85.77307441,
                    38.28576107
                  ],
                  [
                    -85.76092171,
                    38.2719139
                  ],
                  [
                    -85.74159518,
                    38.26766835
                  ],
                  [
                    -85.67996168,
                    38.29758455
                  ],
                  [
                    -85.65437319,
                    38.32535197
                  ],
                  [
                    -85.6386343,
                    38.36385737
                  ],
                  [
                    -85.63781707,
                    38.38023911
                  ],
                  [
                    -85.56941279,
                    38.34175185
                  ],
                  [
                    -85.58527205,
                    38.33943051
                  ]
                ]
              ]
            ]
          }
        }
      ]
    }
  },
  "effective_date": {
    "type": "Number",
    "value": 1570034561834
  },
  "published_date": {
    "type": "Number",
    "value": 1570035222868
  },
  "prev_geographies": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Geography:40d78c83-493f-40ad-8aba-a1ef036c5ffa"
    ]
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "MultiPolygon",
      "coordinates": [
        [
          [
            [
              -85.58527205,
              38.33943051
            ],
            [
              -85.57472593,
              38.33397682
            ],
            [
              -85.56132152,
              38.33712447
            ],
            [
              -85.46820576,
              38.28530907
            ],
            [
              -85.40489897,
              38.26372993
            ],
            [
              -85.42882965,
              38.11838268
            ],
            [
              -85.47990054,
              38.10012788
            ],
            [
              -85.5156694,
              38.0888458
            ],
            [
              -85.55727019,
              38.0738407
            ],
            [
              -85.71257769,
              38.08731067
            ],
            [
              -85.87491706,
              38.04249755
            ],
            [
              -85.9127894,
              38.02065209
            ],
            [
              -85.91386636,
              38.01084294
            ],
            [
              -85.92296871,
              38.00835825
            ],
            [
              -85.93439332,
              37.99721021
            ],
            [
              -85.94504404,
              38.00242617
            ],
            [
              -85.92365375,
              38.02485602
            ],
            [
              -85.91897861,
              38.04069909
            ],
            [
              -85.91615965,
              38.06363497
            ],
            [
              -85.90503869,
              38.08999571
            ],
            [
              -85.90447161,
              38.10704281
            ],
            [
              -85.90909604,
              38.14234149
            ],
            [
              -85.90694183,
              38.16551688
            ],
            [
              -85.8960499,
              38.18545067
            ],
            [
              -85.87498805,
              38.20769732
            ],
            [
              -85.85167377,
              38.22260746
            ],
            [
              -85.8388626,
              38.24053623
            ],
            [
              -85.83604951,
              38.2654566
            ],
            [
              -85.82906505,
              38.27655435
            ],
            [
              -85.81454622,
              38.28300985
            ],
            [
              -85.78805785,
              38.28835803
            ],
            [
              -85.77307441,
              38.28576107
            ],
            [
              -85.76092171,
              38.2719139
            ],
            [
              -85.74159518,
              38.26766835
            ],
            [
              -85.67996168,
              38.29758455
            ],
            [
              -85.65437319,
              38.32535197
            ],
            [
              -85.6386343,
              38.36385737
            ],
            [
              -85.63781707,
              38.38023911
            ],
            [
              -85.56941279,
              38.34175185
            ],
            [
              -85.58527205,
              38.33943051
            ]
          ]
        ]
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "Real example published by the Open Mobility Foundation in the MDS repository (geography/examples/municipal-boundary.json, tag 2.1.0): the Louisville Metro (KY) municipal boundary geography. CC BY 4.0, Open Mobility Foundation. prev_geographies UUIDs turned into NGSI-LD URNs; location derived from geography_json."
  }
}
```

</details>

#### Geography NGSI-LD key-values Example

Here is an example of a Geography in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Geography:e00535dd-d8ff-4b1b-920d-34e7404d0208",
  "type": "Geography",
  "name": "Municipal Boundary",
  "description": "Full municipal jurisdiction for the combined city/county",
  "geography_type": "municipal_boundary",
  "geography_id": "e00535dd-d8ff-4b1b-920d-34e7404d0208",
  "geography_json": {
    "type": "FeatureCollection",
    "name": "municpal-area",
    "crs": {
      "type": "name",
      "properties": {
        "name": "urn:ogc:def:crs:OGC:1.3:CRS84"
      }
    },
    "features": [
      {
        "type": "Feature",
        "properties": {
          "OBJECTID": 5,
          "Id": 0,
          "Sq_Mi": 60.550265754,
          "Shape_Leng": 185901.063827,
          "Shape_Area": 1663704916.55
        },
        "geometry": {
          "type": "MultiPolygon",
          "coordinates": [
            [
              [
                [
                  -85.58527205,
                  38.33943051
                ],
                [
                  -85.57472593,
                  38.33397682
                ],
                [
                  -85.56132152,
                  38.33712447
                ],
                [
                  -85.46820576,
                  38.28530907
                ],
                [
                  -85.40489897,
                  38.26372993
                ],
                [
                  -85.42882965,
                  38.11838268
                ],
                [
                  -85.47990054,
                  38.10012788
                ],
                [
                  -85.5156694,
                  38.0888458
                ],
                [
                  -85.55727019,
                  38.0738407
                ],
                [
                  -85.71257769,
                  38.08731067
                ],
                [
                  -85.87491706,
                  38.04249755
                ],
                [
                  -85.9127894,
                  38.02065209
                ],
                [
                  -85.91386636,
                  38.01084294
                ],
                [
                  -85.92296871,
                  38.00835825
                ],
                [
                  -85.93439332,
                  37.99721021
                ],
                [
                  -85.94504404,
                  38.00242617
                ],
                [
                  -85.92365375,
                  38.02485602
                ],
                [
                  -85.91897861,
                  38.04069909
                ],
                [
                  -85.91615965,
                  38.06363497
                ],
                [
                  -85.90503869,
                  38.08999571
                ],
                [
                  -85.90447161,
                  38.10704281
                ],
                [
                  -85.90909604,
                  38.14234149
                ],
                [
                  -85.90694183,
                  38.16551688
                ],
                [
                  -85.8960499,
                  38.18545067
                ],
                [
                  -85.87498805,
                  38.20769732
                ],
                [
                  -85.85167377,
                  38.22260746
                ],
                [
                  -85.8388626,
                  38.24053623
                ],
                [
                  -85.83604951,
                  38.2654566
                ],
                [
                  -85.82906505,
                  38.27655435
                ],
                [
                  -85.81454622,
                  38.28300985
                ],
                [
                  -85.78805785,
                  38.28835803
                ],
                [
                  -85.77307441,
                  38.28576107
                ],
                [
                  -85.76092171,
                  38.2719139
                ],
                [
                  -85.74159518,
                  38.26766835
                ],
                [
                  -85.67996168,
                  38.29758455
                ],
                [
                  -85.65437319,
                  38.32535197
                ],
                [
                  -85.6386343,
                  38.36385737
                ],
                [
                  -85.63781707,
                  38.38023911
                ],
                [
                  -85.56941279,
                  38.34175185
                ],
                [
                  -85.58527205,
                  38.33943051
                ]
              ]
            ]
          ]
        }
      }
    ]
  },
  "effective_date": 1570034561834,
  "published_date": 1570035222868,
  "prev_geographies": [
    "urn:ngsi-ld:Geography:40d78c83-493f-40ad-8aba-a1ef036c5ffa"
  ],
  "location": {
    "type": "MultiPolygon",
    "coordinates": [
      [
        [
          [
            -85.58527205,
            38.33943051
          ],
          [
            -85.57472593,
            38.33397682
          ],
          [
            -85.56132152,
            38.33712447
          ],
          [
            -85.46820576,
            38.28530907
          ],
          [
            -85.40489897,
            38.26372993
          ],
          [
            -85.42882965,
            38.11838268
          ],
          [
            -85.47990054,
            38.10012788
          ],
          [
            -85.5156694,
            38.0888458
          ],
          [
            -85.55727019,
            38.0738407
          ],
          [
            -85.71257769,
            38.08731067
          ],
          [
            -85.87491706,
            38.04249755
          ],
          [
            -85.9127894,
            38.02065209
          ],
          [
            -85.91386636,
            38.01084294
          ],
          [
            -85.92296871,
            38.00835825
          ],
          [
            -85.93439332,
            37.99721021
          ],
          [
            -85.94504404,
            38.00242617
          ],
          [
            -85.92365375,
            38.02485602
          ],
          [
            -85.91897861,
            38.04069909
          ],
          [
            -85.91615965,
            38.06363497
          ],
          [
            -85.90503869,
            38.08999571
          ],
          [
            -85.90447161,
            38.10704281
          ],
          [
            -85.90909604,
            38.14234149
          ],
          [
            -85.90694183,
            38.16551688
          ],
          [
            -85.8960499,
            38.18545067
          ],
          [
            -85.87498805,
            38.20769732
          ],
          [
            -85.85167377,
            38.22260746
          ],
          [
            -85.8388626,
            38.24053623
          ],
          [
            -85.83604951,
            38.2654566
          ],
          [
            -85.82906505,
            38.27655435
          ],
          [
            -85.81454622,
            38.28300985
          ],
          [
            -85.78805785,
            38.28835803
          ],
          [
            -85.77307441,
            38.28576107
          ],
          [
            -85.76092171,
            38.2719139
          ],
          [
            -85.74159518,
            38.26766835
          ],
          [
            -85.67996168,
            38.29758455
          ],
          [
            -85.65437319,
            38.32535197
          ],
          [
            -85.6386343,
            38.36385737
          ],
          [
            -85.63781707,
            38.38023911
          ],
          [
            -85.56941279,
            38.34175185
          ],
          [
            -85.58527205,
            38.33943051
          ]
        ]
      ]
    ]
  },
  "source": "Real example published by the Open Mobility Foundation in the MDS repository (geography/examples/municipal-boundary.json, tag 2.1.0): the Louisville Metro (KY) municipal boundary geography. CC BY 4.0, Open Mobility Foundation. prev_geographies UUIDs turned into NGSI-LD URNs; location derived from geography_json.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Geography/context.jsonld"
  ]
}
```

</details>

#### Geography NGSI-LD normalized Example

Here is an example of a Geography in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Geography:e00535dd-d8ff-4b1b-920d-34e7404d0208",
  "type": "Geography",
  "name": {
    "type": "Property",
    "value": "Municipal Boundary"
  },
  "description": {
    "type": "Property",
    "value": "Full municipal jurisdiction for the combined city/county"
  },
  "geography_type": {
    "type": "Property",
    "value": "municipal_boundary"
  },
  "geography_id": {
    "type": "Property",
    "value": "e00535dd-d8ff-4b1b-920d-34e7404d0208"
  },
  "geography_json": {
    "type": "Property",
    "value": {
      "type": "FeatureCollection",
      "name": "municpal-area",
      "crs": {
        "type": "name",
        "properties": {
          "name": "urn:ogc:def:crs:OGC:1.3:CRS84"
        }
      },
      "features": [
        {
          "type": "Feature",
          "properties": {
            "OBJECTID": 5,
            "Id": 0,
            "Sq_Mi": 60.550265754,
            "Shape_Leng": 185901.063827,
            "Shape_Area": 1663704916.55
          },
          "geometry": {
            "type": "MultiPolygon",
            "coordinates": [
              [
                [
                  [
                    -85.58527205,
                    38.33943051
                  ],
                  [
                    -85.57472593,
                    38.33397682
                  ],
                  [
                    -85.56132152,
                    38.33712447
                  ],
                  [
                    -85.46820576,
                    38.28530907
                  ],
                  [
                    -85.40489897,
                    38.26372993
                  ],
                  [
                    -85.42882965,
                    38.11838268
                  ],
                  [
                    -85.47990054,
                    38.10012788
                  ],
                  [
                    -85.5156694,
                    38.0888458
                  ],
                  [
                    -85.55727019,
                    38.0738407
                  ],
                  [
                    -85.71257769,
                    38.08731067
                  ],
                  [
                    -85.87491706,
                    38.04249755
                  ],
                  [
                    -85.9127894,
                    38.02065209
                  ],
                  [
                    -85.91386636,
                    38.01084294
                  ],
                  [
                    -85.92296871,
                    38.00835825
                  ],
                  [
                    -85.93439332,
                    37.99721021
                  ],
                  [
                    -85.94504404,
                    38.00242617
                  ],
                  [
                    -85.92365375,
                    38.02485602
                  ],
                  [
                    -85.91897861,
                    38.04069909
                  ],
                  [
                    -85.91615965,
                    38.06363497
                  ],
                  [
                    -85.90503869,
                    38.08999571
                  ],
                  [
                    -85.90447161,
                    38.10704281
                  ],
                  [
                    -85.90909604,
                    38.14234149
                  ],
                  [
                    -85.90694183,
                    38.16551688
                  ],
                  [
                    -85.8960499,
                    38.18545067
                  ],
                  [
                    -85.87498805,
                    38.20769732
                  ],
                  [
                    -85.85167377,
                    38.22260746
                  ],
                  [
                    -85.8388626,
                    38.24053623
                  ],
                  [
                    -85.83604951,
                    38.2654566
                  ],
                  [
                    -85.82906505,
                    38.27655435
                  ],
                  [
                    -85.81454622,
                    38.28300985
                  ],
                  [
                    -85.78805785,
                    38.28835803
                  ],
                  [
                    -85.77307441,
                    38.28576107
                  ],
                  [
                    -85.76092171,
                    38.2719139
                  ],
                  [
                    -85.74159518,
                    38.26766835
                  ],
                  [
                    -85.67996168,
                    38.29758455
                  ],
                  [
                    -85.65437319,
                    38.32535197
                  ],
                  [
                    -85.6386343,
                    38.36385737
                  ],
                  [
                    -85.63781707,
                    38.38023911
                  ],
                  [
                    -85.56941279,
                    38.34175185
                  ],
                  [
                    -85.58527205,
                    38.33943051
                  ]
                ]
              ]
            ]
          }
        }
      ]
    }
  },
  "effective_date": {
    "type": "Property",
    "value": 1570034561834
  },
  "published_date": {
    "type": "Property",
    "value": 1570035222868
  },
  "prev_geographies": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Geography:40d78c83-493f-40ad-8aba-a1ef036c5ffa"
    ]
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "MultiPolygon",
      "coordinates": [
        [
          [
            [
              -85.58527205,
              38.33943051
            ],
            [
              -85.57472593,
              38.33397682
            ],
            [
              -85.56132152,
              38.33712447
            ],
            [
              -85.46820576,
              38.28530907
            ],
            [
              -85.40489897,
              38.26372993
            ],
            [
              -85.42882965,
              38.11838268
            ],
            [
              -85.47990054,
              38.10012788
            ],
            [
              -85.5156694,
              38.0888458
            ],
            [
              -85.55727019,
              38.0738407
            ],
            [
              -85.71257769,
              38.08731067
            ],
            [
              -85.87491706,
              38.04249755
            ],
            [
              -85.9127894,
              38.02065209
            ],
            [
              -85.91386636,
              38.01084294
            ],
            [
              -85.92296871,
              38.00835825
            ],
            [
              -85.93439332,
              37.99721021
            ],
            [
              -85.94504404,
              38.00242617
            ],
            [
              -85.92365375,
              38.02485602
            ],
            [
              -85.91897861,
              38.04069909
            ],
            [
              -85.91615965,
              38.06363497
            ],
            [
              -85.90503869,
              38.08999571
            ],
            [
              -85.90447161,
              38.10704281
            ],
            [
              -85.90909604,
              38.14234149
            ],
            [
              -85.90694183,
              38.16551688
            ],
            [
              -85.8960499,
              38.18545067
            ],
            [
              -85.87498805,
              38.20769732
            ],
            [
              -85.85167377,
              38.22260746
            ],
            [
              -85.8388626,
              38.24053623
            ],
            [
              -85.83604951,
              38.2654566
            ],
            [
              -85.82906505,
              38.27655435
            ],
            [
              -85.81454622,
              38.28300985
            ],
            [
              -85.78805785,
              38.28835803
            ],
            [
              -85.77307441,
              38.28576107
            ],
            [
              -85.76092171,
              38.2719139
            ],
            [
              -85.74159518,
              38.26766835
            ],
            [
              -85.67996168,
              38.29758455
            ],
            [
              -85.65437319,
              38.32535197
            ],
            [
              -85.6386343,
              38.36385737
            ],
            [
              -85.63781707,
              38.38023911
            ],
            [
              -85.56941279,
              38.34175185
            ],
            [
              -85.58527205,
              38.33943051
            ]
          ]
        ]
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "Real example published by the Open Mobility Foundation in the MDS repository (geography/examples/municipal-boundary.json, tag 2.1.0): the Louisville Metro (KY) municipal boundary geography. CC BY 4.0, Open Mobility Foundation. prev_geographies UUIDs turned into NGSI-LD URNs; location derived from geography_json."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Geography/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CellPopulationDensityData
=================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Population density data of a cell in a concrete time range. In case of insufficient data, to guarantee an anonymized prediction due to the k-anonymity within a specific cell and time range, no population density data is returned and the property `dataType` value is LOW_DENSITY. In case of a cell not supported `dataType` value is NO_DATA (CAMARA population-density-data 1.0.0, PopulationDensityData release r4.3, OpenAPI component CellPopulationDensityData; field names kept verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `if[*]`
  - `dataType[*]`
- `then[*]`
- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:CellPopulationDensityData:&lt;geohash&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CellPopulationDensityData'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `startTime[date-time]`: Interval start time. Model: [https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/TimedPopulationDensityData/properties/startTime](https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/TimedPopulationDensityData/properties/startTime)
- `endTime[date-time]`: Interval end time. Model: [https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/TimedPopulationDensityData/properties/endTime](https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/TimedPopulationDensityData/properties/endTime)
- `geohash[string]`: Geohash string identifying a cell using the [Geohash system](https://en.wikipedia.org/wiki/Geohash), encoding a geographic location into a short string. Characters are taken from the base-32 geohash alphabet (`0-9` and `b-z` excluding `a`, `i`, `l`, `o`). The length of the string determines the cell granularity (precision). Model: [https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/CellPopulationDensityData/properties/geohash](https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/CellPopulationDensityData/properties/geohash)
- `dataType[string]`: Type of population density data returned for the cell, the possible values are: - `DENSITY_ESTIMATION`: The population density estimation is returned for the cell. - `LOW_DENSITY`: The data related to the cell is not sufficient to guarantee k-anonymity, so no population density estimation is returned. - `NO_DATA`: The cell is outside the MNO coverage area, so no population density data is returned. Model: [https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/CellPopulationDensityData/properties/dataType](https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/CellPopulationDensityData/properties/dataType)
- `minPplDensity[int32]`: Minimum estimated number of people for the cell. Model: [https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/DensityEstimation/allOf/1/properties/minPplDensity](https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/DensityEstimation/allOf/1/properties/minPplDensity)
- `pplDensity[int32]`: Estimated number of people for the cell. Model: [https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/DensityEstimation/allOf/1/properties/pplDensity](https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/DensityEstimation/allOf/1/properties/pplDensity)
- `maxPplDensity[int32]`: Maximum estimated number of people for the cell. Model: [https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/DensityEstimation/allOf/1/properties/maxPplDensity](https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/DensityEstimation/allOf/1/properties/maxPplDensity)
- `location[object]`: Geojson reference to the item. Not a CAMARA field (Smart Data Models addition): a GeoJSON Polygon built from the bounding box of the `geohash` cell, so that NGSI-LD geo-queries work. The CAMARA object is kept unchanged.
  - `type[string]`
  - `coordinates[array]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `dataType`
- `geohash`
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
CellPopulationDensityData:
  properties:
    if:
      properties:
        dataType:
          const: DENSITY_ESTIMATION
      required:
      - dataType
    then:
      required:
      - minPplDensity
      - pplDensity
      - maxPplDensity
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:CellPopulationDensityData:<geohash>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - CellPopulationDensityData
      description: NGSI-LD Entity type. It must be equal to 'CellPopulationDensityData'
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
    startTime:
      type: string
      format: date-time
      maxLength: 64
      description: Interval start time.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/TimedPopulationDensityData/properties/startTime
      examples:
      - '2023-07-03T10:00:00Z'
    endTime:
      type: string
      format: date-time
      maxLength: 64
      description: Interval end time.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/TimedPopulationDensityData/properties/endTime
      examples:
      - '2023-07-03T11:00:00Z'
    geohash:
      type: string
      description: Geohash string identifying a cell using the [Geohash system](https://en.wikipedia.org/wiki/Geohash), encoding a geographic location into a short string. Characters are taken from the base-32 geohash alphabet (`0-9` and `b-z` excluding `a`, `i`, `l`, `o`). The length of the string determines the cell granularity (precision).
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/CellPopulationDensityData/properties/geohash
      pattern: ^[0-9bcdefghjkmnpqrstuvwxyz]{1,12}$
      maxLength: 12
      examples:
      - ezdmemd
    dataType:
      type: string
      description: 'Type of population density data returned for the cell, the possible values are: - `DENSITY_ESTIMATION`: The population density estimation is returned for the cell. - `LOW_DENSITY`: The data related to the cell is not sufficient to guarantee k-anonymity, so no population density estimation is returned. - `NO_DATA`: The cell is outside the MNO coverage area, so no population density data is returned.'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/CellPopulationDensityData/properties/dataType
      enum:
      - NO_DATA
      - LOW_DENSITY
      - DENSITY_ESTIMATION
    minPplDensity:
      type: integer
      format: int32
      minimum: 0
      maximum: 2147483647
      description: Minimum estimated number of people for the cell.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/DensityEstimation/allOf/1/properties/minPplDensity
    pplDensity:
      type: integer
      format: int32
      minimum: 0
      maximum: 2147483647
      description: Estimated number of people for the cell.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/DensityEstimation/allOf/1/properties/pplDensity
    maxPplDensity:
      type: integer
      format: int32
      minimum: 0
      maximum: 2147483647
      description: Maximum estimated number of people for the cell.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/PopulationDensityData/r4.3/code/API_definitions/population-density-data.yaml#/components/schemas/DensityEstimation/allOf/1/properties/maxPplDensity
    location:
      type: object
      description: 'Geojson reference to the item. Not a CAMARA field (Smart Data Models addition): a GeoJSON Polygon built from the bounding box of the `geohash` cell, so that NGSI-LD geo-queries work. The CAMARA object is kept unchanged.'
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Polygon
        coordinates:
          type: array
          items:
            type: array
            minItems: 4
            items:
              type: array
              minItems: 2
              items:
                type: number
      required:
      - type
      - coordinates
  type: object
  description: Population density data of a cell in a concrete time range. In case of insufficient data, to guarantee an anonymized prediction due to the k-anonymity within a specific cell and time range, no population density data is returned and the property `dataType` value is LOW_DENSITY. In case of a cell not supported `dataType` value is NO_DATA (CAMARA population-density-data 1.0.0, PopulationDensityData release r4.3, OpenAPI component CellPopulationDensityData; field names kept verbatim.)
  required:
  - id
  - type
  - geohash
  - dataType
  x-version: 0.0.1
  x-model-tags: CAMARA,PopulationDensityData,Crowd,Telecom,NetworkAPI
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/CellPopulationDensityData/schema.json
  x-license-url: https://spdx.org/licenses/Apache-2.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### CellPopulationDensityData NGSI-v2 key-values Example

Here is an example of a CellPopulationDensityData in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CellPopulationDensityData:ezjmgtw",
  "type": "CellPopulationDensityData",
  "geohash": "ezjmgtw",
  "dataType": "DENSITY_ESTIMATION",
  "startTime": "2026-11-07T19:00:00Z",
  "endTime": "2026-11-07T20:00:00Z",
  "minPplDensity": 610,
  "pplDensity": 742,
  "maxPplDensity": 880,
  "location": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          -3.705139,
          40.415955
        ],
        [
          -3.703766,
          40.415955
        ],
        [
          -3.703766,
          40.417328
        ],
        [
          -3.705139,
          40.417328
        ],
        [
          -3.705139,
          40.415955
        ]
      ]
    ]
  },
  "source": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA population-density-data 1.0.0, Apache-2.0, CAMARA Project (Linux Foundation)."
}
```

</details>

#### CellPopulationDensityData NGSI-v2 normalized Example

Here is an example of a CellPopulationDensityData in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CellPopulationDensityData:ezjmgtw",
  "type": "CellPopulationDensityData",
  "geohash": {
    "type": "Text",
    "value": "ezjmgtw"
  },
  "dataType": {
    "type": "Text",
    "value": "DENSITY_ESTIMATION"
  },
  "startTime": {
    "type": "DateTime",
    "value": "2026-11-07T19:00:00Z"
  },
  "endTime": {
    "type": "DateTime",
    "value": "2026-11-07T20:00:00Z"
  },
  "minPplDensity": {
    "type": "Number",
    "value": 610
  },
  "pplDensity": {
    "type": "Number",
    "value": 742
  },
  "maxPplDensity": {
    "type": "Number",
    "value": 880
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Polygon",
      "coordinates": [
        [
          [
            -3.705139,
            40.415955
          ],
          [
            -3.703766,
            40.415955
          ],
          [
            -3.703766,
            40.417328
          ],
          [
            -3.705139,
            40.417328
          ],
          [
            -3.705139,
            40.415955
          ]
        ]
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA population-density-data 1.0.0, Apache-2.0, CAMARA Project (Linux Foundation)."
  }
}
```

</details>

#### CellPopulationDensityData NGSI-LD key-values Example

Here is an example of a CellPopulationDensityData in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CellPopulationDensityData:ezjmgtw",
  "type": "CellPopulationDensityData",
  "geohash": "ezjmgtw",
  "dataType": "DENSITY_ESTIMATION",
  "startTime": "2026-11-07T19:00:00Z",
  "endTime": "2026-11-07T20:00:00Z",
  "minPplDensity": 610,
  "pplDensity": 742,
  "maxPplDensity": 880,
  "location": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          -3.705139,
          40.415955
        ],
        [
          -3.703766,
          40.415955
        ],
        [
          -3.703766,
          40.417328
        ],
        [
          -3.705139,
          40.417328
        ],
        [
          -3.705139,
          40.415955
        ]
      ]
    ]
  },
  "source": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA population-density-data 1.0.0, Apache-2.0, CAMARA Project (Linux Foundation).",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/CellPopulationDensityData/context.jsonld"
  ]
}
```

</details>

#### CellPopulationDensityData NGSI-LD normalized Example

Here is an example of a CellPopulationDensityData in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CellPopulationDensityData:ezjmgtw",
  "type": "CellPopulationDensityData",
  "geohash": {
    "type": "Property",
    "value": "ezjmgtw"
  },
  "dataType": {
    "type": "Property",
    "value": "DENSITY_ESTIMATION"
  },
  "startTime": {
    "type": "Property",
    "value": "2026-11-07T19:00:00Z"
  },
  "endTime": {
    "type": "Property",
    "value": "2026-11-07T20:00:00Z"
  },
  "minPplDensity": {
    "type": "Property",
    "value": 610
  },
  "pplDensity": {
    "type": "Property",
    "value": 742
  },
  "maxPplDensity": {
    "type": "Property",
    "value": 880
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Polygon",
      "coordinates": [
        [
          [
            -3.705139,
            40.415955
          ],
          [
            -3.703766,
            40.415955
          ],
          [
            -3.703766,
            40.417328
          ],
          [
            -3.705139,
            40.417328
          ],
          [
            -3.705139,
            40.415955
          ]
        ]
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA population-density-data 1.0.0, Apache-2.0, CAMARA Project (Linux Foundation)."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/CellPopulationDensityData/context.jsonld"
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

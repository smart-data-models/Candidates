<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: RegionDeviceCount
=========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **RegionDeviceCount result (CAMARA region-device-count 0.2.0, RegionDeviceCount release r2.2, OpenAPI component RegionDeviceCountResponse; field names kept verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:RegionDeviceCount:&lt;local identifier of the counted region&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'RegionDeviceCount'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `area[object]`: . Model: [https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountRequestBody/properties/area](https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountRequestBody/properties/area)
- `starttime[date-time]`: Starting timestamp for counting the number of devices in the area. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone. Model: [https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountRequestBody/properties/starttime](https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountRequestBody/properties/starttime)
- `endtime[date-time]`: Ending timestamp for counting the number of devices in the area. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone. Model: [https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountRequestBody/properties/endtime](https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountRequestBody/properties/endtime)
- `filter[object]`: This parameter is used to filter devices. Currently, two filtering criteria are defined, `roamingStatus` and `deviceType`, which can be expanded in the future. `IN` logic is used used for multiple filtering items within a single filtering criterion, `AND` logic is used between multiple filtering criteria. - If a filtering critera is not provided, it means that there is no need to filter this item. - At least one of the criteria must be provided,a filter without any criteria is not allowed. - If no filtering is required, this parameter does not need to be provided. For example ,`filter:{roamingStatus: [roaming],deviceType: [human device,IoT device]}` means the API need to return the count of human network devices and IoT devices that are in roaming mode.`filter:{roamingStatus: [non-roaming]}` means that the API need to return the count of all devices that are not in roaming mode. Model: [https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountRequestBody/properties/filter](https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountRequestBody/properties/filter)
  - `roamingStatus[array]`: Filter whether the device is in roaming mode,'roaming' represents the need to filter devices that are in roaming mode,'non-roaming' represents the need to filter devices that are not roaming.
  - `deviceType[array]`: Filtering by device type, 'human device' represents the need to filter for human network devices, 'IoT device' represents the need to filter for IoT devices, and 'other' represents the need to filter for other types of devices.
- `count[number]`: Device Count. Model: [https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountResponse/properties/count](https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountResponse/properties/count)
- `status[string]`: SUPPORTED_AREA: The whole requested area is supported Region Device Count for the entire requested area is returned - Telco Coverage = 100 % PART_OF_AREA_NOT_SUPPORTED: Part of the requested area is outside the MNOs coverage area, the area outside the coverage area are not returned - 100% &gt;Telco Coverage &gt;=50% AREA_NOT_SUPPORTED: The whole requested area is outside the MNO coverage area No data will be returned- Telco Coverage &lt;50% DENSITY_BELOW_PRIVACY_THRESHOLD: The number of connected devices is below privacy threshold of local regulation TIME_INTERVAL_NO_DATA_FOUND: Unable to find device count data within the requested time interval. Model: [https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountResponse/properties/status](https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountResponse/properties/status)
- `location[object]`: Geojson reference to the item. Not a CAMARA field (Smart Data Models addition): a GeoJSON Polygon built from the CAMARA `area` (circle centre or polygon boundary), so that NGSI-LD geo-queries work. The CAMARA object is kept unchanged.
  - `type[string]`
  - `coordinates[array]`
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
RegionDeviceCount:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:RegionDeviceCount:<local identifier of the counted region>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - RegionDeviceCount
      description: NGSI-LD Entity type. It must be equal to 'RegionDeviceCount'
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
    area:
      description: ''
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountRequestBody/properties/area
      type: object
      oneOf:
      - areaType:
          type: string
          description: Type of this area. CIRCLE - The area is defined as a circle. POLYGON - The area is defined as a polygon.
          enum:
          - CIRCLE
        center:
          type: object
          description: Coordinates (latitude, longitude) defining a location in a map
          required:
          - latitude
          - longitude
          properties:
            latitude:
              description: Latitude component of a location
              type: number
              format: double
              minimum: -90
              maximum: 90
            longitude:
              description: Longitude component of location
              type: number
              format: double
              minimum: -180
              maximum: 180
          examples:
          - latitude: 50.735851
            longitude: 7.10066
        radius:
          type: number
          description: Distance from the center in meters
          minimum: 1
      - areaType:
          type: string
          description: Type of this area. CIRCLE - The area is defined as a circle. POLYGON - The area is defined as a polygon.
          enum:
          - POLYGON
        boundary:
          type: array
          items:
            type: object
            description: Coordinates (latitude, longitude) defining a location in a map
            required:
            - latitude
            - longitude
            properties:
              latitude:
                description: Latitude component of a location
                type: number
                format: double
                minimum: -90
                maximum: 90
              longitude:
                description: Longitude component of location
                type: number
                format: double
                minimum: -180
                maximum: 180
            examples:
            - latitude: 50.735851
              longitude: 7.10066
          minItems: 3
          maxItems: 15
    starttime:
      type: string
      format: date-time
      description: Starting timestamp for counting the number of devices in the area. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountRequestBody/properties/starttime
      examples:
      - '2023-07-03T14:27:08.312+02:00'
    endtime:
      type: string
      format: date-time
      description: Ending timestamp for counting the number of devices in the area. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountRequestBody/properties/endtime
      examples:
      - '2023-07-04T14:27:08.312+02:00'
    filter:
      description: 'This parameter is used to filter devices. Currently, two filtering criteria are defined, `roamingStatus` and `deviceType`, which can be expanded in the future. `IN` logic is used used for multiple filtering items within a single filtering criterion, `AND` logic is used between multiple filtering criteria. - If a filtering critera is not provided, it means that there is no need to filter this item. - At least one of the criteria must be provided,a filter without any criteria is not allowed. - If no filtering is required, this parameter does not need to be provided. For example ,`filter:{roamingStatus: [roaming],deviceType: [human device,IoT device]}` means the API need to return the count of human network devices and IoT devices that are in roaming mode.`filter:{roamingStatus: [non-roaming]}` means that the API need to return the count of all devices that are not in roaming mode.'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountRequestBody/properties/filter
      type: object
      properties:
        roamingStatus:
          description: Filter whether the device is in roaming mode,'roaming' represents the need to filter devices that are in roaming mode,'non-roaming' represents the need to filter devices that are not roaming.
          type: array
          items:
            type: string
            enum:
            - roaming
            - non-roaming
          minItems: 1
        deviceType:
          description: Filtering by device type, 'human device' represents the need to filter for human network devices, 'IoT device' represents the need to filter for IoT devices, and 'other' represents the need to filter for other types of devices.
          type: array
          items:
            type: string
            enum:
            - human device
            - IoT device
            - other
          minItems: 1
      anyOf:
      - required:
        - roamingStatus
      - required:
        - deviceType
    count:
      description: Device Count
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountResponse/properties/count
      type: number
    status:
      description: 'SUPPORTED_AREA: The whole requested area is supported Region Device Count for the entire requested area is returned - Telco Coverage = 100 % PART_OF_AREA_NOT_SUPPORTED: Part of the requested area is outside the MNOs coverage area, the area outside the coverage area are not returned - 100% >Telco Coverage >=50% AREA_NOT_SUPPORTED: The whole requested area is outside the MNO coverage area No data will be returned- Telco Coverage <50% DENSITY_BELOW_PRIVACY_THRESHOLD: The number of connected devices is below privacy threshold of local regulation TIME_INTERVAL_NO_DATA_FOUND: Unable to find device count data within the requested time interval'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/RegionDeviceCount/r2.2/code/API_definitions/region-device-count.yaml#/components/schemas/RegionDeviceCountResponse/properties/status
      type: string
      enum:
      - SUPPORTED_AREA
      - PART_OF_AREA_NOT_SUPPORTED
      - AREA_NOT_SUPPORTED
      - DENSITY_BELOW_PRIVACY_THRESHOLD
      - TIME_INTERVAL_NO_DATA_FOUND
    location:
      type: object
      description: 'Geojson reference to the item. Not a CAMARA field (Smart Data Models addition): a GeoJSON Polygon built from the CAMARA `area` (circle centre or polygon boundary), so that NGSI-LD geo-queries work. The CAMARA object is kept unchanged.'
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
  description: RegionDeviceCount result (CAMARA region-device-count 0.2.0, RegionDeviceCount release r2.2, OpenAPI component RegionDeviceCountResponse; field names kept verbatim.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: CAMARA,RegionDeviceCount,Crowd,Telecom,NetworkAPI
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/RegionDeviceCount/schema.json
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

#### RegionDeviceCount NGSI-v2 key-values Example

Here is an example of a RegionDeviceCount in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RegionDeviceCount:madrid-puerta-del-sol",
  "type": "RegionDeviceCount",
  "area": {
    "areaType": "POLYGON",
    "boundary": [
      {
        "latitude": 40.418,
        "longitude": -3.7055
      },
      {
        "latitude": 40.4181,
        "longitude": -3.702
      },
      {
        "latitude": 40.4156,
        "longitude": -3.7018
      },
      {
        "latitude": 40.4155,
        "longitude": -3.7056
      }
    ]
  },
  "starttime": "2026-11-07T19:00:00+01:00",
  "endtime": "2026-11-07T20:00:00+01:00",
  "filter": {
    "roamingStatus": [
      "roaming"
    ],
    "deviceType": [
      "human device"
    ]
  },
  "count": 1520,
  "status": "SUPPORTED_AREA",
  "location": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          -3.7055,
          40.418
        ],
        [
          -3.702,
          40.4181
        ],
        [
          -3.7018,
          40.4156
        ],
        [
          -3.7056,
          40.4155
        ],
        [
          -3.7055,
          40.418
        ]
      ]
    ]
  },
  "source": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA region-device-count 0.2.0, Apache-2.0, CAMARA Project (Linux Foundation)."
}
```

</details>

#### RegionDeviceCount NGSI-v2 normalized Example

Here is an example of a RegionDeviceCount in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RegionDeviceCount:madrid-puerta-del-sol",
  "type": "RegionDeviceCount",
  "area": {
    "type": "StructuredValue",
    "value": {
      "areaType": "POLYGON",
      "boundary": [
        {
          "latitude": 40.418,
          "longitude": -3.7055
        },
        {
          "latitude": 40.4181,
          "longitude": -3.702
        },
        {
          "latitude": 40.4156,
          "longitude": -3.7018
        },
        {
          "latitude": 40.4155,
          "longitude": -3.7056
        }
      ]
    }
  },
  "starttime": {
    "type": "DateTime",
    "value": "2026-11-07T19:00:00+01:00"
  },
  "endtime": {
    "type": "DateTime",
    "value": "2026-11-07T20:00:00+01:00"
  },
  "filter": {
    "type": "StructuredValue",
    "value": {
      "roamingStatus": [
        "roaming"
      ],
      "deviceType": [
        "human device"
      ]
    }
  },
  "count": {
    "type": "Number",
    "value": 1520
  },
  "status": {
    "type": "Text",
    "value": "SUPPORTED_AREA"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Polygon",
      "coordinates": [
        [
          [
            -3.7055,
            40.418
          ],
          [
            -3.702,
            40.4181
          ],
          [
            -3.7018,
            40.4156
          ],
          [
            -3.7056,
            40.4155
          ],
          [
            -3.7055,
            40.418
          ]
        ]
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA region-device-count 0.2.0, Apache-2.0, CAMARA Project (Linux Foundation)."
  }
}
```

</details>

#### RegionDeviceCount NGSI-LD key-values Example

Here is an example of a RegionDeviceCount in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RegionDeviceCount:madrid-puerta-del-sol",
  "type": "RegionDeviceCount",
  "area": {
    "areaType": "POLYGON",
    "boundary": [
      {
        "latitude": 40.418,
        "longitude": -3.7055
      },
      {
        "latitude": 40.4181,
        "longitude": -3.702
      },
      {
        "latitude": 40.4156,
        "longitude": -3.7018
      },
      {
        "latitude": 40.4155,
        "longitude": -3.7056
      }
    ]
  },
  "starttime": "2026-11-07T19:00:00+01:00",
  "endtime": "2026-11-07T20:00:00+01:00",
  "filter": {
    "roamingStatus": [
      "roaming"
    ],
    "deviceType": [
      "human device"
    ]
  },
  "count": 1520,
  "status": "SUPPORTED_AREA",
  "location": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          -3.7055,
          40.418
        ],
        [
          -3.702,
          40.4181
        ],
        [
          -3.7018,
          40.4156
        ],
        [
          -3.7056,
          40.4155
        ],
        [
          -3.7055,
          40.418
        ]
      ]
    ]
  },
  "source": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA region-device-count 0.2.0, Apache-2.0, CAMARA Project (Linux Foundation).",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/RegionDeviceCount/context.jsonld"
  ]
}
```

</details>

#### RegionDeviceCount NGSI-LD normalized Example

Here is an example of a RegionDeviceCount in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RegionDeviceCount:madrid-puerta-del-sol",
  "type": "RegionDeviceCount",
  "area": {
    "type": "Property",
    "value": {
      "areaType": "POLYGON",
      "boundary": [
        {
          "latitude": 40.418,
          "longitude": -3.7055
        },
        {
          "latitude": 40.4181,
          "longitude": -3.702
        },
        {
          "latitude": 40.4156,
          "longitude": -3.7018
        },
        {
          "latitude": 40.4155,
          "longitude": -3.7056
        }
      ]
    }
  },
  "starttime": {
    "type": "Property",
    "value": "2026-11-07T19:00:00+01:00"
  },
  "endtime": {
    "type": "Property",
    "value": "2026-11-07T20:00:00+01:00"
  },
  "filter": {
    "type": "Property",
    "value": {
      "roamingStatus": [
        "roaming"
      ],
      "deviceType": [
        "human device"
      ]
    }
  },
  "count": {
    "type": "Property",
    "value": 1520
  },
  "status": {
    "type": "Property",
    "value": "SUPPORTED_AREA"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Polygon",
      "coordinates": [
        [
          [
            -3.7055,
            40.418
          ],
          [
            -3.702,
            40.4181
          ],
          [
            -3.7018,
            40.4156
          ],
          [
            -3.7056,
            40.4155
          ],
          [
            -3.7055,
            40.418
          ]
        ]
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA region-device-count 0.2.0, Apache-2.0, CAMARA Project (Linux Foundation)."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/RegionDeviceCount/context.jsonld"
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

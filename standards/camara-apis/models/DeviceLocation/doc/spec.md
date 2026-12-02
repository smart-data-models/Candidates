<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DeviceLocation
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Device location (CAMARA location-retrieval 0.5.0, DeviceLocation release r3.2, OpenAPI component Location; field names kept verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:DeviceLocation:&lt;local identifier of the device&gt; (CAMARA gives the location no identifier).
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DeviceLocation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `lastLocationTime[date-time]`: Last date and time when the device was localized. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone. Model: [https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/location-retrieval.yaml#/components/schemas/Location/properties/lastLocationTime](https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/location-retrieval.yaml#/components/schemas/Location/properties/lastLocationTime)
- `area[object]`: Base schema for all areas. Model: [https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/location-retrieval.yaml#/components/schemas/Location/properties/area](https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/location-retrieval.yaml#/components/schemas/Location/properties/area)
- `device[object]`: An identifier for the end-user equipment able to connect to the network that the response refers to. This parameter is only returned when the API consumer includes the `device` parameter in their request (i.e. they are using a two-legged access token), and is relevant when more than one device identifier is specified, as only one of those device identifiers is allowed in the response. If the API consumer provides more than one device identifier in their request, the API provider must return a single identifier which is the one they are using to fulfil the request, even if the identifiers do not match the same device. API provider does not perform any logic to validate/correlate that the indicated device identifiers match the same device. No error should be returned if the identifiers are otherwise valid to prevent API consumers correlating different identifiers with a given end user. Model: [https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/location-retrieval.yaml#/components/schemas/Location/properties/device](https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/location-retrieval.yaml#/components/schemas/Location/properties/device)
  - `phoneNumber[string]`: A public identifier addressing a telephone subscription. In mobile networks it corresponds to the MSISDN (Mobile Station International Subscriber Directory Number). In order to be globally unique it has to be formatted in international format, according to E.164 standard, prefixed with '+'.
  - `networkAccessIdentifier[string]`: A public identifier addressing a subscription in a mobile network. In 3GPP terminology, it corresponds to the GPSI formatted with the External Identifier ({Local Identifier}@{Domain Identifier}). Unlike the telephone number, the network access identifier is not subjected to portability ruling in force, and is individually managed by each operator.
  - `ipv4Address[object]`: The device should be identified by either the public (observed) IP address and port as seen by the application server, or the private (local) and any public (observed) IP addresses in use by the device (this information can be obtained by various means, for example from some DNS servers). If the allocated and observed IP addresses are the same (i.e. NAT is not in use) then the same address should be specified for both publicAddress and privateAddress. If NAT64 is in use, the device should be identified by its publicAddress and publicPort, or separately by its allocated IPv6 address (field ipv6Address of the Device object) In all cases, publicAddress must be specified, along with at least one of either privateAddress or publicPort, dependent upon which is known. In general, mobile devices cannot be identified by their public IPv4 address alone.
  - `ipv6Address[ipv6]`: The device should be identified by the observed IPv6 address, or by any single IPv6 address from within the subnet allocated to the device (e.g. adding ::0 to the /64 prefix).
- `location[object]`: Geojson reference to the item. Not a CAMARA field (Smart Data Models addition): a GeoJSON Point built from the CAMARA `area` (the circle centre for a CIRCLE, the boundary for a POLYGON; the radius stays in `area`), so that NGSI-LD geo-queries work. The CAMARA object is kept unchanged.
  - `type[string]`
  - `coordinates[array]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `area`
- `id`
- `lastLocationTime`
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
DeviceLocation:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:DeviceLocation:<local identifier of the device> (CAMARA gives the location no identifier).'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - DeviceLocation
      description: NGSI-LD Entity type. It must be equal to 'DeviceLocation'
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
    lastLocationTime:
      description: Last date and time when the device was localized. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/location-retrieval.yaml#/components/schemas/Location/properties/lastLocationTime
      format: date-time
      type: string
      examples:
      - '2023-09-07T10:40:52Z'
    area:
      description: Base schema for all areas
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/location-retrieval.yaml#/components/schemas/Location/properties/area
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
          description: List of points defining a polygon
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
    device:
      description: An identifier for the end-user equipment able to connect to the network that the response refers to. This parameter is only returned when the API consumer includes the `device` parameter in their request (i.e. they are using a two-legged access token), and is relevant when more than one device identifier is specified, as only one of those device identifiers is allowed in the response. If the API consumer provides more than one device identifier in their request, the API provider must return a single identifier which is the one they are using to fulfil the request, even if the identifiers do not match the same device. API provider does not perform any logic to validate/correlate that the indicated device identifiers match the same device. No error should be returned if the identifiers are otherwise valid to prevent API consumers correlating different identifiers with a given end user.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/location-retrieval.yaml#/components/schemas/Location/properties/device
      type: object
      properties:
        phoneNumber:
          description: A public identifier addressing a telephone subscription. In mobile networks it corresponds to the MSISDN (Mobile Station International Subscriber Directory Number). In order to be globally unique it has to be formatted in international format, according to E.164 standard, prefixed with '+'.
          type: string
          pattern: ^\+[1-9][0-9]{4,14}$
          examples:
          - '+123456789'
        networkAccessIdentifier:
          description: A public identifier addressing a subscription in a mobile network. In 3GPP terminology, it corresponds to the GPSI formatted with the External Identifier ({Local Identifier}@{Domain Identifier}). Unlike the telephone number, the network access identifier is not subjected to portability ruling in force, and is individually managed by each operator.
          type: string
          examples:
          - 123456789@domain.com
        ipv4Address:
          type: object
          description: The device should be identified by either the public (observed) IP address and port as seen by the application server, or the private (local) and any public (observed) IP addresses in use by the device (this information can be obtained by various means, for example from some DNS servers). If the allocated and observed IP addresses are the same (i.e. NAT is not in use) then the same address should be specified for both publicAddress and privateAddress. If NAT64 is in use, the device should be identified by its publicAddress and publicPort, or separately by its allocated IPv6 address (field ipv6Address of the Device object) In all cases, publicAddress must be specified, along with at least one of either privateAddress or publicPort, dependent upon which is known. In general, mobile devices cannot be identified by their public IPv4 address alone.
          properties:
            publicAddress:
              description: A single IPv4 address with no subnet mask
              type: string
              format: ipv4
              examples:
              - 84.125.93.10
            privateAddress:
              description: A single IPv4 address with no subnet mask
              type: string
              format: ipv4
              examples:
              - 84.125.93.10
            publicPort:
              description: TCP or UDP port number
              type: integer
              minimum: 0
              maximum: 65535
          anyOf:
          - required:
            - publicAddress
            - privateAddress
          - required:
            - publicAddress
            - publicPort
          examples:
          - publicAddress: 84.125.93.10
            publicPort: 59765
        ipv6Address:
          description: The device should be identified by the observed IPv6 address, or by any single IPv6 address from within the subnet allocated to the device (e.g. adding ::0 to the /64 prefix).
          type: string
          format: ipv6
          examples:
          - 2001:db8:85a3:8d3:1319:8a2e:370:7344
      minProperties: 1
      maxProperties: 1
    location:
      type: object
      description: 'Geojson reference to the item. Not a CAMARA field (Smart Data Models addition): a GeoJSON Point built from the CAMARA `area` (the circle centre for a CIRCLE, the boundary for a POLYGON; the radius stays in `area`), so that NGSI-LD geo-queries work. The CAMARA object is kept unchanged.'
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
      required:
      - type
      - coordinates
  type: object
  description: Device location (CAMARA location-retrieval 0.5.0, DeviceLocation release r3.2, OpenAPI component Location; field names kept verbatim.)
  required:
  - id
  - type
  - lastLocationTime
  - area
  x-version: 0.0.1
  x-model-tags: CAMARA,DeviceLocation,LocationRetrieval,Telecom,NetworkAPI
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/DeviceLocation/schema.json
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

#### DeviceLocation NGSI-v2 key-values Example

Here is an example of a DeviceLocation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DeviceLocation:field-team-07",
  "type": "DeviceLocation",
  "device": {
    "phoneNumber": "+123456789"
  },
  "lastLocationTime": "2026-11-07T19:12:30Z",
  "area": {
    "areaType": "CIRCLE",
    "center": {
      "latitude": 40.416775,
      "longitude": -3.70379
    },
    "radius": 250
  },
  "location": {
    "type": "Point",
    "coordinates": [
      -3.70379,
      40.416775
    ]
  },
  "source": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA location-retrieval 0.5.0, Apache-2.0, CAMARA Project (Linux Foundation)."
}
```

</details>

#### DeviceLocation NGSI-v2 normalized Example

Here is an example of a DeviceLocation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DeviceLocation:field-team-07",
  "type": "DeviceLocation",
  "device": {
    "type": "StructuredValue",
    "value": {
      "phoneNumber": "+123456789"
    }
  },
  "lastLocationTime": {
    "type": "DateTime",
    "value": "2026-11-07T19:12:30Z"
  },
  "area": {
    "type": "StructuredValue",
    "value": {
      "areaType": "CIRCLE",
      "center": {
        "latitude": 40.416775,
        "longitude": -3.70379
      },
      "radius": 250
    }
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.70379,
        40.416775
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA location-retrieval 0.5.0, Apache-2.0, CAMARA Project (Linux Foundation)."
  }
}
```

</details>

#### DeviceLocation NGSI-LD key-values Example

Here is an example of a DeviceLocation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DeviceLocation:field-team-07",
  "type": "DeviceLocation",
  "device": {
    "phoneNumber": "+123456789"
  },
  "lastLocationTime": "2026-11-07T19:12:30Z",
  "area": {
    "areaType": "CIRCLE",
    "center": {
      "latitude": 40.416775,
      "longitude": -3.70379
    },
    "radius": 250
  },
  "location": {
    "type": "Point",
    "coordinates": [
      -3.70379,
      40.416775
    ]
  },
  "source": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA location-retrieval 0.5.0, Apache-2.0, CAMARA Project (Linux Foundation).",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/DeviceLocation/context.jsonld"
  ]
}
```

</details>

#### DeviceLocation NGSI-LD normalized Example

Here is an example of a DeviceLocation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DeviceLocation:field-team-07",
  "type": "DeviceLocation",
  "device": {
    "type": "Property",
    "value": {
      "phoneNumber": "+123456789"
    }
  },
  "lastLocationTime": {
    "type": "Property",
    "value": "2026-11-07T19:12:30Z"
  },
  "area": {
    "type": "Property",
    "value": {
      "areaType": "CIRCLE",
      "center": {
        "latitude": 40.416775,
        "longitude": -3.70379
      },
      "radius": 250
    }
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.70379,
        40.416775
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA location-retrieval 0.5.0, Apache-2.0, CAMARA Project (Linux Foundation)."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/DeviceLocation/context.jsonld"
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

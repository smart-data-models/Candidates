<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: GeofencingSubscription
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Represents a event-type subscription. (CAMARA geofencing-subscriptions 0.5.0, DeviceLocation release r3.2, OpenAPI component Subscription; field names kept verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:GeofencingSubscription:&lt;id&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'GeofencingSubscription'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `protocol[string]`: Identifier of a delivery protocol. Only HTTP is allowed for now. Model: [https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/protocol](https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/protocol)
- `sink[uri]`: The address to which events shall be delivered using the selected protocol. Model: [https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/sink](https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/sink)
- `types[array]`: Camara Event types eligible to be delivered by this subscription. Note: As of now we enforce to have only event type per subscription. Model: [https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/types](https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/types)
- `config[object]`: Implementation-specific configuration parameters are needed by the subscription manager for acquiring events. In CAMARA we have predefined attributes like `subscriptionExpireTime`, `subscriptionMaxEvents`, `initialEvent`. Specific event type attributes granted by the implementation are included in `subscriptionDetail`. Note: If a request is performed for several event types, all subscribed events will use the same `config` parameters. Model: [https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/config](https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/config)
  - `subscriptionExpireTime[date-time]`: The subscription expiration time (in date-time format) requested by the API consumer. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone.
  - `subscriptionMaxEvents[integer]`: Identifies the maximum number of event reports to be generated (&gt;=1) requested by the API consumer - Once this number is reached, the subscription ends. Note on combined usage of `initialEvent` and `subscriptionMaxEvents`: If an event is triggered following `initialEvent` set to `true`, this event will be counted towards `subscriptionMaxEvents`.
  - `initialEvent[boolean]`: Set to `true` by API consumer if consumer wants to get an event as soon as the subscription is created and current situation reflects event request. Example: Consumer request area entered event. If consumer sets initialEvent to true and device is already in the geofence, an event is triggered.
  - `subscriptionDetail[object]`: The detail of the event subscription granted by the implementation.
- `camaraId[string]`: The unique identifier of the subscription in the scope of the subscription manager. When this information is contained within an event notification, this concept SHALL be referred as subscriptionId as per Commonalities Event Notification Model. Model: [https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/id](https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/id)
- `startsAt[date-time]`: Date when the event subscription will begin/began It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone. Model: [https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/startsAt](https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/startsAt)
- `expiresAt[date-time]`: Date when the event subscription will expire. Only provided when `subscriptionExpireTime` is indicated by API client or Telco Operator has specific policy about that. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone. Model: [https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/expiresAt](https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/expiresAt)
- `status[string]`: Current status of the subscription - Management of Subscription State engine is not mandatory for now. Note not all statuses may be considered to be implemented. Details: - `ACTIVATION_REQUESTED`: Subscription creation (POST) is triggered but subscription creation process is not finished yet. - `ACTIVE`: Subscription creation process is completed. Subscription is fully operative. - `INACTIVE`: Subscription is temporarily inactive, but its workflow logic is not deleted. - `EXPIRED`: Subscription is ended (no longer active). This status applies when subscription is ended due to `SUBSCRIPTION_EXPIRED` or `ACCESS_TOKEN_EXPIRED` event. - `DELETED`: Subscription is ended as deleted (no longer active). This status applies when subscription information is kept (i.e. subscription workflow is no longer active but its meta-information is kept). Model: [https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/status](https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/status)
- `location[object]`: Geojson reference to the item. Not a CAMARA field (Smart Data Models addition): a GeoJSON Point built from the centre of the geofence circle in `config.subscriptionDetail.area`, so that NGSI-LD geo-queries work. The CAMARA object is kept unchanged.
  - `type[string]`
  - `coordinates[array]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `camaraId`
- `config`
- `id`
- `protocol`
- `sink`
- `startsAt`
- `type`
- `types`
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
GeofencingSubscription:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:GeofencingSubscription:<id>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - GeofencingSubscription
      description: NGSI-LD Entity type. It must be equal to 'GeofencingSubscription'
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
    protocol:
      type: string
      enum:
      - HTTP
      - MQTT3
      - MQTT5
      - AMQP
      - NATS
      - KAFKA
      description: Identifier of a delivery protocol. Only HTTP is allowed for now.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/protocol
      examples:
      - HTTP
    sink:
      type: string
      format: uri
      pattern: ^https:\/\/.+$
      description: The address to which events shall be delivered using the selected protocol.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/sink
      examples:
      - https://endpoint.example.com/sink
    types:
      description: 'Camara Event types eligible to be delivered by this subscription. Note: As of now we enforce to have only event type per subscription.'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/types
      type: array
      minItems: 1
      maxItems: 1
      items:
        type: string
        description: area-entered - Event triggered when the device enters the given area area-left - Event triggered when the device leaves the given area
        enum:
        - org.camaraproject.geofencing-subscriptions.v0.area-entered
        - org.camaraproject.geofencing-subscriptions.v0.area-left
    config:
      description: 'Implementation-specific configuration parameters are needed by the subscription manager for acquiring events. In CAMARA we have predefined attributes like `subscriptionExpireTime`, `subscriptionMaxEvents`, `initialEvent`. Specific event type attributes granted by the implementation are included in `subscriptionDetail`. Note: If a request is performed for several event types, all subscribed events will use the same `config` parameters.'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/config
      type: object
      properties:
        subscriptionExpireTime:
          type: string
          format: date-time
          examples:
          - '2023-01-17T13:18:23.682Z'
          description: The subscription expiration time (in date-time format) requested by the API consumer. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone.
        subscriptionMaxEvents:
          type: integer
          description: 'Identifies the maximum number of event reports to be generated (>=1) requested by the API consumer - Once this number is reached, the subscription ends. Note on combined usage of `initialEvent` and `subscriptionMaxEvents`: If an event is triggered following `initialEvent` set to `true`, this event will be counted towards `subscriptionMaxEvents`.'
          minimum: 1
          examples:
          - 5
        initialEvent:
          type: boolean
          description: 'Set to `true` by API consumer if consumer wants to get an event as soon as the subscription is created and current situation reflects event request. Example: Consumer request area entered event. If consumer sets initialEvent to true and device is already in the geofence, an event is triggered.'
        subscriptionDetail:
          description: The detail of the event subscription granted by the implementation.
          type: object
          properties:
            device:
              description: An identifier for the end-user equipment able to connect to the network that the response refers to. This parameter is only returned when the API consumer includes the `device` parameter in their request (i.e. they are using a two-legged access token), and is relevant when more than one device identifier is specified, as only one of those device identifiers is allowed in the response. If the API consumer provides more than one device identifier in their request, the API provider must return a single identifier which is the one they are using to fulfil the request, even if the identifiers do not match the same device. API provider does not perform any logic to validate/correlate that the indicated device identifiers match the same device. No error should be returned if the identifiers are otherwise valid to prevent API consumers correlating different identifiers with a given end user.
              type: object
              properties:
                phoneNumber:
                  description: A public identifier addressing a telephone subscription. In mobile networks, it corresponds to the MSISDN (Mobile Station International Subscriber Directory Number). In order to be globally unique it has to be formatted in international format, according to E.164 standard, prefixed with '+'.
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
                      description: A single IPv4 address with no subnet mask.
                      type: string
                      format: ipv4
                      examples:
                      - 84.125.93.10
                    privateAddress:
                      description: A single IPv4 address with no subnet mask.
                      type: string
                      format: ipv4
                      examples:
                      - 84.125.93.10
                    publicPort:
                      description: TCP or UDP port number.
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
            area:
              description: ''
              type: object
              oneOf:
              - areaType:
                  type: string
                  description: Type of this area. CIRCLE - The area is defined as a circle.
                  enum:
                  - CIRCLE
                center:
                  type: object
                  description: Coordinates (latitude, longitude) defining a location in a map.
                  required:
                  - latitude
                  - longitude
                  properties:
                    latitude: {}
                    longitude: {}
                  examples:
                  - latitude: 50.735851
                    longitude: 7.10066
                radius:
                  type: number
                  description: 'Expected accuracy for the subscription event of device location, in meters from `center`. Note: The area surface could be restricted locally depending on regulations. Implementations may enforce a larger minimum radius (e.g. 1000 meters).'
                  minimum: 1
          required:
          - area
      required:
      - subscriptionDetail
    camaraId:
      type: string
      description: The unique identifier of the subscription in the scope of the subscription manager. When this information is contained within an event notification, this concept SHALL be referred as subscriptionId as per Commonalities Event Notification Model.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/id
      examples:
      - '1119920371'
    startsAt:
      type: string
      format: date-time
      description: Date when the event subscription will begin/began It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/startsAt
      examples:
      - '2023-07-03T12:27:08.312Z'
    expiresAt:
      type: string
      format: date-time
      description: Date when the event subscription will expire. Only provided when `subscriptionExpireTime` is indicated by API client or Telco Operator has specific policy about that. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/expiresAt
      examples:
      - '2023-07-03T12:27:08.312Z'
    status:
      type: string
      description: 'Current status of the subscription - Management of Subscription State engine is not mandatory for now. Note not all statuses may be considered to be implemented. Details: - `ACTIVATION_REQUESTED`: Subscription creation (POST) is triggered but subscription creation process is not finished yet. - `ACTIVE`: Subscription creation process is completed. Subscription is fully operative. - `INACTIVE`: Subscription is temporarily inactive, but its workflow logic is not deleted. - `EXPIRED`: Subscription is ended (no longer active). This status applies when subscription is ended due to `SUBSCRIPTION_EXPIRED` or `ACCESS_TOKEN_EXPIRED` event. - `DELETED`: Subscription is ended as deleted (no longer active). This status applies when subscription information is kept (i.e. subscription workflow is no longer active but its meta-information is kept).'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/DeviceLocation/r3.2/code/API_definitions/geofencing-subscriptions.yaml#/components/schemas/Subscription/properties/status
      enum:
      - ACTIVATION_REQUESTED
      - ACTIVE
      - EXPIRED
      - INACTIVE
      - DELETED
    location:
      type: object
      description: 'Geojson reference to the item. Not a CAMARA field (Smart Data Models addition): a GeoJSON Point built from the centre of the geofence circle in `config.subscriptionDetail.area`, so that NGSI-LD geo-queries work. The CAMARA object is kept unchanged.'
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
  description: Represents a event-type subscription. (CAMARA geofencing-subscriptions 0.5.0, DeviceLocation release r3.2, OpenAPI component Subscription; field names kept verbatim.)
  required:
  - id
  - type
  - protocol
  - sink
  - types
  - config
  - camaraId
  - startsAt
  x-version: 0.0.1
  x-model-tags: CAMARA,DeviceLocation,Geofencing,Subscription,Telecom,NetworkAPI
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/GeofencingSubscription/schema.json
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

#### GeofencingSubscription NGSI-v2 key-values Example

Here is an example of a GeofencingSubscription in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeofencingSubscription:qs15-h556-rt89-1298",
  "type": "GeofencingSubscription",
  "camaraId": "qs15-h556-rt89-1298",
  "protocol": "HTTP",
  "sink": "https://endpoint.example.com/sink",
  "types": [
    "org.camaraproject.geofencing-subscriptions.v0.area-entered"
  ],
  "config": {
    "subscriptionDetail": {
      "device": {
        "phoneNumber": "+123456789"
      },
      "area": {
        "areaType": "CIRCLE",
        "center": {
          "latitude": 40.416775,
          "longitude": -3.70379
        },
        "radius": 500
      }
    },
    "subscriptionExpireTime": "2026-11-08T00:00:00Z",
    "subscriptionMaxEvents": 10,
    "initialEvent": true
  },
  "startsAt": "2026-11-07T16:00:00Z",
  "expiresAt": "2026-11-08T00:00:00Z",
  "status": "ACTIVE",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.70379,
      40.416775
    ]
  },
  "source": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA geofencing-subscriptions 0.5.0, Apache-2.0, CAMARA Project (Linux Foundation)."
}
```

</details>

#### GeofencingSubscription NGSI-v2 normalized Example

Here is an example of a GeofencingSubscription in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeofencingSubscription:qs15-h556-rt89-1298",
  "type": "GeofencingSubscription",
  "camaraId": {
    "type": "Text",
    "value": "qs15-h556-rt89-1298"
  },
  "protocol": {
    "type": "Text",
    "value": "HTTP"
  },
  "sink": {
    "type": "URL",
    "value": "https://endpoint.example.com/sink"
  },
  "types": {
    "type": "StructuredValue",
    "value": [
      "org.camaraproject.geofencing-subscriptions.v0.area-entered"
    ]
  },
  "config": {
    "type": "StructuredValue",
    "value": {
      "subscriptionDetail": {
        "device": {
          "phoneNumber": "+123456789"
        },
        "area": {
          "areaType": "CIRCLE",
          "center": {
            "latitude": 40.416775,
            "longitude": -3.70379
          },
          "radius": 500
        }
      },
      "subscriptionExpireTime": "2026-11-08T00:00:00Z",
      "subscriptionMaxEvents": 10,
      "initialEvent": true
    }
  },
  "startsAt": {
    "type": "DateTime",
    "value": "2026-11-07T16:00:00Z"
  },
  "expiresAt": {
    "type": "DateTime",
    "value": "2026-11-08T00:00:00Z"
  },
  "status": {
    "type": "Text",
    "value": "ACTIVE"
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
    "value": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA geofencing-subscriptions 0.5.0, Apache-2.0, CAMARA Project (Linux Foundation)."
  }
}
```

</details>

#### GeofencingSubscription NGSI-LD key-values Example

Here is an example of a GeofencingSubscription in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeofencingSubscription:qs15-h556-rt89-1298",
  "type": "GeofencingSubscription",
  "camaraId": "qs15-h556-rt89-1298",
  "protocol": "HTTP",
  "sink": "https://endpoint.example.com/sink",
  "types": [
    "org.camaraproject.geofencing-subscriptions.v0.area-entered"
  ],
  "config": {
    "subscriptionDetail": {
      "device": {
        "phoneNumber": "+123456789"
      },
      "area": {
        "areaType": "CIRCLE",
        "center": {
          "latitude": 40.416775,
          "longitude": -3.70379
        },
        "radius": 500
      }
    },
    "subscriptionExpireTime": "2026-11-08T00:00:00Z",
    "subscriptionMaxEvents": 10,
    "initialEvent": true
  },
  "startsAt": "2026-11-07T16:00:00Z",
  "expiresAt": "2026-11-08T00:00:00Z",
  "status": "ACTIVE",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.70379,
      40.416775
    ]
  },
  "source": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA geofencing-subscriptions 0.5.0, Apache-2.0, CAMARA Project (Linux Foundation).",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/GeofencingSubscription/context.jsonld"
  ]
}
```

</details>

#### GeofencingSubscription NGSI-LD normalized Example

Here is an example of a GeofencingSubscription in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeofencingSubscription:qs15-h556-rt89-1298",
  "type": "GeofencingSubscription",
  "camaraId": {
    "type": "Property",
    "value": "qs15-h556-rt89-1298"
  },
  "protocol": {
    "type": "Property",
    "value": "HTTP"
  },
  "sink": {
    "type": "Property",
    "value": "https://endpoint.example.com/sink"
  },
  "types": {
    "type": "Property",
    "value": [
      "org.camaraproject.geofencing-subscriptions.v0.area-entered"
    ]
  },
  "config": {
    "type": "Property",
    "value": {
      "subscriptionDetail": {
        "device": {
          "phoneNumber": "+123456789"
        },
        "area": {
          "areaType": "CIRCLE",
          "center": {
            "latitude": 40.416775,
            "longitude": -3.70379
          },
          "radius": 500
        }
      },
      "subscriptionExpireTime": "2026-11-08T00:00:00Z",
      "subscriptionMaxEvents": 10,
      "initialEvent": true
    }
  },
  "startsAt": {
    "type": "Property",
    "value": "2026-11-07T16:00:00Z"
  },
  "expiresAt": {
    "type": "Property",
    "value": "2026-11-08T00:00:00Z"
  },
  "status": {
    "type": "Property",
    "value": "ACTIVE"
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
    "value": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA geofencing-subscriptions 0.5.0, Apache-2.0, CAMARA Project (Linux Foundation)."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/GeofencingSubscription/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: QosProfile
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Data type with attributes of a QosProfile (CAMARA qos-profiles 1.1.0, QualityOnDemand release r3.2, OpenAPI component QosProfile; field names kept verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:QosProfile:&lt;name&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'QosProfile'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: A unique name for identifying a specific QoS profile. This may follow different formats depending on the service providers implementation. Some options addresses: - A UUID style string - Support for predefined profile names like `QOS_E`, `QOS_S`, `QOS_M`, and `QOS_L` - A searchable descriptive name. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/name](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/name)
- `description[string]`: A description of the QoS profile. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/description](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/description)
- `status[string]`: The current status of the QoS Profile - `ACTIVE`- QoS Profile is available to be used - `INACTIVE`- QoS Profile is not currently available to be deployed - `DEPRECATED`- QoS profile is actively being used in a QoD session, but can not be deployed in new QoD sessions. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/status](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/status)
- `countryAvailability[array]`: A list of countries, and optionally networks, for which the API provider makes the profile available. - When profiles are filtered for a specific device (i.e. using a 3-legged access token or an explicit device filter parameter), the profile can be used by that device in any of these countries when connected to any of the listed networks (assuming roaming is permitted for networks that are not the device's home network), or the API provider's own network if no networks are listed - When there is no device filter, availability for a given country means that the QoS profile may be available to some devices connected to the listed networks in that country (or to the API provider’s default network if none are listed). However, this does not imply that the profile is available to all devices, or that a particular device will be able to use the profile across all listed countries or networks. In particular, the response does not provide enough information to determine availability for roaming for specific devices; consumers should query the API with a specific device identifier to get definitive availability. - If this field is not present in the QoS profile, no assumption can be made about the availability of the profile in any given country or for any given network. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/countryAvailability](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/countryAvailability)
- `targetMinUpstreamRate[object]`: This is the target minimum upload speed for the QoS profile. It represents the minimum rate that the network attempts to deliver. Please note that this is a target value—the network might not always be able to provide this rate under all conditions. It helps ensure that applications like video calls or live streaming perform consistently. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/targetMinUpstreamRate](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/targetMinUpstreamRate)
  - `value[int32]`: Quantity of rate
  - `unit[string]`: Units of rate
- `maxUpstreamRate[object]`: The maximum best effort data. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxUpstreamRate](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxUpstreamRate)
  - `value[int32]`: Quantity of rate
  - `unit[string]`: Units of rate
- `maxUpstreamBurstRate[object]`: When defined, this is the maximum upstream burst rate for the QoS profile, that will enable the network to burst data at a higher rate than the maxUpstreamRate for a period of time. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxUpstreamBurstRate](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxUpstreamBurstRate)
  - `value[int32]`: Quantity of rate
  - `unit[string]`: Units of rate
- `targetMinDownstreamRate[object]`: This is the target maximum upload speed for the QoS profile. It represents the maximum rate that the network attempts to deliver. Please note that this is a target value—the network might not always be able to provide this rate under all conditions. It helps ensure that applications like video calls or live streaming perform consistently. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/targetMinDownstreamRate](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/targetMinDownstreamRate)
  - `value[int32]`: Quantity of rate
  - `unit[string]`: Units of rate
- `maxDownstreamRate[object]`: The maximum best effort rate. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxDownstreamRate](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxDownstreamRate)
  - `value[int32]`: Quantity of rate
  - `unit[string]`: Units of rate
- `maxDownstreamBurstRate[object]`: When defined, this is the maximum downstream burst rate for the QoS profile, that will enable the network to burst data at a higher rate than the maxDownstreamRate for a period of time. This can result in improved user experience when there is additional network capacity. For instance, when a user is streaming a video, the network can burst data at a higher rate to fill the buffer, and then return to the maxUpstreamRate once the buffer is full. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxDownstreamBurstRate](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxDownstreamBurstRate)
  - `value[int32]`: Quantity of rate
  - `unit[string]`: Units of rate
- `minDuration[object]`: The shortest time period that this profile can be deployed. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/minDuration](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/minDuration)
  - `value[int32]`: Quantity of duration
  - `unit[string]`: Units of time
- `maxDuration[object]`: The maximum time period that this profile can be deployed. Overall session duration must not exceed this value. This includes the initial requested duration plus any extensions. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxDuration](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxDuration)
  - `value[int32]`: Quantity of duration
  - `unit[string]`: Units of time
- `priority[int32]`: Priority levels allow efficient resource allocation and ensure optimal performance for various services in each technology, with the highest priority traffic receiving preferential treatment. The lower value the higher priority. Not all access networks use the same priority range, so this priority will be scaled to the access network's priority range. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/priority](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/priority)
- `packetDelayBudget[object]`: The packet delay budget is the maximum allowable one-way latency between the customer's device and the gateway from the operator's network to other networks. By limiting the delay, the network can provide an acceptable level of performance for various services, such as voice calls, video streaming, and data. The end-to-end or round trip latency will be about two times this value plus the latency not controlled by the operator. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/packetDelayBudget](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/packetDelayBudget)
  - `value[int32]`: Quantity of duration
  - `unit[string]`: Units of time
- `jitter[object]`: The jitter requirement aims to limit the maximum variation in round-trip packet delay for the 99th percentile of traffic, following ITU Y.1540 standards. It considers only acknowledged packets in a session, which are packets that receive a confirmation of receipt from the recipient (e.g., using TCP). This requirement helps maintain consistent latency, essential for real-time applications such as VoIP, video calls, and gaming. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/jitter](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/jitter)
  - `value[int32]`: Quantity of duration
  - `unit[string]`: Units of time
- `packetErrorLossRate[int32]`: This field specifies the acceptable level of data loss during transmission. The value is an exponent of 10, so a value of 3 means that up to 10⁻³, or 0.1%, of the data packets may be lost. This setting is part of a broader system that categorizes different types of network traffic (like phone calls, video streams, or data transfers) to ensure they perform reliably on the network. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/packetErrorLossRate](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/packetErrorLossRate)
- `l4sQueueType[string]`: NOTE: l4sQueueType is experimental and could change or be removed in a future release. Specifies the type of queue for L4S (Low Latency, Low Loss, Scalable Throughput) traffic management. L4S is an advanced queue management approach designed to provide ultra-low latency and high throughput for internet traffic, particularly beneficial for interactive applications such as gaming, video conferencing, and virtual reality. Queue Type Descriptions: - non-l4s-queue: A traditional queue used for legacy internet traffic that does not utilize L4S enhancements. It provides standard latency and throughput levels. - l4s-queue: A dedicated queue optimized for L4S traffic, delivering ultra-low latency, low loss, and scalable throughput to support latency-sensitive applications. - mixed-queue: A shared queue that can handle both L4S and traditional traffic, offering a balance between ultra-low latency for L4S flows and compatibility with non-L4S flows. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/l4sQueueType](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/l4sQueueType)
- `serviceClass[string]`: NOTE: serviceClass is experimental and could change or be removed in a future release. The name of a Service Class, representing a QoS Profile designed to provide optimized behavior for a specific application type. While DSCP values are commonly associated with Service Classes, their use may vary across network segments and may not be applied throughout the entire end-to-end QoS session. This aligns with the serviceClass concept used in HomeDevicesQoQ for consistent terminology. Service classes define specific QoS behaviors that map to DSCP (Differentiated Services Code Point) values or Microsoft QoS traffic types. The supported mappings are: 1. Values aligned with the [RFC4594](https://datatracker.ietf.org/doc/html/rfc4594) guidelines for differentiated traffic classes. 2. Microsoft [QOS_TRAFFIC_TYPE](https://learn.microsoft.com/en-us/windows/win32/api/qos2/ne-qos2-qos_traffic_type) values for Windows developers. Supported Service Classes: | Service Class Name | DSCP Name | DSCP value (decimal) | DCSP value (binary) | Microsoft Value | Application Examples | |-----------------------|-----------|----------------------|---------------------|-----------------|----------------------------------------------------------------------| | Microsoft Voice | CS7 | 56 | 111000 | 4,5 | Microsoft QOSTrafficTypeVoice and QOSTrafficTypeControl | | Microsoft Audio/Video | CS5 | 40 | 101000 | 2,3 | Microsoft QOSTrafficTypeExcellentEffort and QOSTrafficTypeAudioVideo | | Real-Time Interactive | CS4 | 32 | 100000 | | Video conferencing and Interactive gaming | | Multimedia Streaming | AF31 | 26 | 011010 | | Streaming video and audio on demand | | Broadcast Video | CS3 | 24 | 011000 | | Broadcast TV & live events | | Low-Latency Data | AF21 | 18 | 010010 | | Client/server transactions Web-based ordering | | High-Throughput Data | AF11 | 10 | 001010 | | Store and forward applications | | Low-Priority Data | CS1 | 8 | 001000 | 1 | Any flow that has no BW assurance - also: | | | | | | | Microsoft QOSTrafficTypeBackground | | Standard | DF(CS0) | 0 | 000000 | 0 | Undifferentiated applications - also: | | | | | | | Microsoft QOSTrafficTypeBestEffort |. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/serviceClass](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/serviceClass)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `name`
- `status`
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
QosProfile:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:QosProfile:<name>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - QosProfile
      description: NGSI-LD Entity type. It must be equal to 'QosProfile'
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
      description: 'A unique name for identifying a specific QoS profile. This may follow different formats depending on the service providers implementation. Some options addresses: - A UUID style string - Support for predefined profile names like `QOS_E`, `QOS_S`, `QOS_M`, and `QOS_L` - A searchable descriptive name'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/name
      type: string
      examples:
      - voice
      minLength: 3
      maxLength: 256
      pattern: ^[a-zA-Z0-9_.-]+$
    description:
      description: A description of the QoS profile.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/description
      type: string
      examples:
      - QoS profile for video streaming
    status:
      description: The current status of the QoS Profile - `ACTIVE`- QoS Profile is available to be used - `INACTIVE`- QoS Profile is not currently available to be deployed - `DEPRECATED`- QoS profile is actively being used in a QoD session, but can not be deployed in new QoD sessions
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/status
      type: string
      enum:
      - ACTIVE
      - INACTIVE
      - DEPRECATED
    countryAvailability:
      description: A list of countries, and optionally networks, for which the API provider makes the profile available. - When profiles are filtered for a specific device (i.e. using a 3-legged access token or an explicit device filter parameter), the profile can be used by that device in any of these countries when connected to any of the listed networks (assuming roaming is permitted for networks that are not the device's home network), or the API provider's own network if no networks are listed - When there is no device filter, availability for a given country means that the QoS profile may be available to some devices connected to the listed networks in that country (or to the API provider’s default network if none are listed). However, this does not imply that the profile is available to all devices, or that a particular device will be able to use the profile across all listed countries or networks. In particular, the response does not provide enough information to determine availability for roaming for specific devices; consumers should query the API with a specific device identifier to get definitive availability. - If this field is not present in the QoS profile, no assumption can be made about the availability of the profile in any given country or for any given network
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/countryAvailability
      type: array
      items:
        type: object
        required:
        - countryName
        properties:
          countryName:
            description: The two letter ISO 3166-2 country code for the country in which the QoS profile is available in at least one network
            type: string
            pattern: ^[A-Z]{2}$
            examples:
            - GB
          networks:
            description: A list of networks within the country for which the QoS profile is available from the API provider
            type: array
            items:
              description: The network identifier. For mobile networks, this is the PLMN Identifier (MCC + MNC), which is a 5 or 6 digit integer.
              type: string
              examples:
              - '23591'
            examples:
            - - '23591'
              - '23415'
        examples:
        - countryName: GB
          networks:
          - '23591'
          - '23415'
      examples:
      - - countryName: GB
          networks:
          - '23591'
          - '23415'
        - countryName: DE
          networks:
          - '26202'
    targetMinUpstreamRate:
      description: This is the target minimum upload speed for the QoS profile. It represents the minimum rate that the network attempts to deliver. Please note that this is a target value—the network might not always be able to provide this rate under all conditions. It helps ensure that applications like video calls or live streaming perform consistently.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/targetMinUpstreamRate
      type: object
      properties:
        value:
          description: Quantity of rate
          type: integer
          examples:
          - 10
          format: int32
          minimum: 0
          maximum: 1024
        unit:
          description: Units of rate
          type: string
          enum:
          - bps
          - kbps
          - Mbps
          - Gbps
          - Tbps
    maxUpstreamRate:
      description: The maximum best effort data
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxUpstreamRate
      type: object
      properties:
        value:
          description: Quantity of rate
          type: integer
          examples:
          - 10
          format: int32
          minimum: 0
          maximum: 1024
        unit:
          description: Units of rate
          type: string
          enum:
          - bps
          - kbps
          - Mbps
          - Gbps
          - Tbps
    maxUpstreamBurstRate:
      description: When defined, this is the maximum upstream burst rate for the QoS profile, that will enable the network to burst data at a higher rate than the maxUpstreamRate for a period of time.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxUpstreamBurstRate
      type: object
      properties:
        value:
          description: Quantity of rate
          type: integer
          examples:
          - 10
          format: int32
          minimum: 0
          maximum: 1024
        unit:
          description: Units of rate
          type: string
          enum:
          - bps
          - kbps
          - Mbps
          - Gbps
          - Tbps
    targetMinDownstreamRate:
      description: This is the target maximum upload speed for the QoS profile. It represents the maximum rate that the network attempts to deliver. Please note that this is a target value—the network might not always be able to provide this rate under all conditions. It helps ensure that applications like video calls or live streaming perform consistently.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/targetMinDownstreamRate
      type: object
      properties:
        value:
          description: Quantity of rate
          type: integer
          examples:
          - 10
          format: int32
          minimum: 0
          maximum: 1024
        unit:
          description: Units of rate
          type: string
          enum:
          - bps
          - kbps
          - Mbps
          - Gbps
          - Tbps
    maxDownstreamRate:
      description: The maximum best effort rate
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxDownstreamRate
      type: object
      properties:
        value:
          description: Quantity of rate
          type: integer
          examples:
          - 10
          format: int32
          minimum: 0
          maximum: 1024
        unit:
          description: Units of rate
          type: string
          enum:
          - bps
          - kbps
          - Mbps
          - Gbps
          - Tbps
    maxDownstreamBurstRate:
      description: When defined, this is the maximum downstream burst rate for the QoS profile, that will enable the network to burst data at a higher rate than the maxDownstreamRate for a period of time. This can result in improved user experience when there is additional network capacity. For instance, when a user is streaming a video, the network can burst data at a higher rate to fill the buffer, and then return to the maxUpstreamRate once the buffer is full.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxDownstreamBurstRate
      type: object
      properties:
        value:
          description: Quantity of rate
          type: integer
          examples:
          - 10
          format: int32
          minimum: 0
          maximum: 1024
        unit:
          description: Units of rate
          type: string
          enum:
          - bps
          - kbps
          - Mbps
          - Gbps
          - Tbps
    minDuration:
      description: The shortest time period that this profile can be deployed.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/minDuration
      type: object
      properties:
        value:
          description: Quantity of duration
          type: integer
          examples:
          - 12
          format: int32
          minimum: 1
        unit:
          description: Units of time
          type: string
          enum:
          - Days
          - Hours
          - Minutes
          - Seconds
          - Milliseconds
          - Microseconds
          - Nanoseconds
    maxDuration:
      description: The maximum time period that this profile can be deployed. Overall session duration must not exceed this value. This includes the initial requested duration plus any extensions.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/maxDuration
      type: object
      properties:
        value:
          description: Quantity of duration
          type: integer
          examples:
          - 12
          format: int32
          minimum: 1
        unit:
          description: Units of time
          type: string
          enum:
          - Days
          - Hours
          - Minutes
          - Seconds
          - Milliseconds
          - Microseconds
          - Nanoseconds
    priority:
      type: integer
      examples:
      - 20
      description: Priority levels allow efficient resource allocation and ensure optimal performance for various services in each technology, with the highest priority traffic receiving preferential treatment. The lower value the higher priority. Not all access networks use the same priority range, so this priority will be scaled to the access network's priority range.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/priority
      format: int32
      minimum: 1
      maximum: 100
    packetDelayBudget:
      description: The packet delay budget is the maximum allowable one-way latency between the customer's device and the gateway from the operator's network to other networks. By limiting the delay, the network can provide an acceptable level of performance for various services, such as voice calls, video streaming, and data. The end-to-end or round trip latency will be about two times this value plus the latency not controlled by the operator
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/packetDelayBudget
      type: object
      properties:
        value:
          description: Quantity of duration
          type: integer
          examples:
          - 12
          format: int32
          minimum: 1
        unit:
          description: Units of time
          type: string
          enum:
          - Days
          - Hours
          - Minutes
          - Seconds
          - Milliseconds
          - Microseconds
          - Nanoseconds
    jitter:
      description: The jitter requirement aims to limit the maximum variation in round-trip packet delay for the 99th percentile of traffic, following ITU Y.1540 standards. It considers only acknowledged packets in a session, which are packets that receive a confirmation of receipt from the recipient (e.g., using TCP). This requirement helps maintain consistent latency, essential for real-time applications such as VoIP, video calls, and gaming.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/jitter
      type: object
      properties:
        value:
          description: Quantity of duration
          type: integer
          examples:
          - 12
          format: int32
          minimum: 1
        unit:
          description: Units of time
          type: string
          enum:
          - Days
          - Hours
          - Minutes
          - Seconds
          - Milliseconds
          - Microseconds
          - Nanoseconds
    packetErrorLossRate:
      type: integer
      description: This field specifies the acceptable level of data loss during transmission. The value is an exponent of 10, so a value of 3 means that up to 10⁻³, or 0.1%, of the data packets may be lost. This setting is part of a broader system that categorizes different types of network traffic (like phone calls, video streams, or data transfers) to ensure they perform reliably on the network.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/packetErrorLossRate
      format: int32
      minimum: 1
      maximum: 10
      examples:
      - 3
    l4sQueueType:
      type: string
      enum:
      - non-l4s-queue
      - l4s-queue
      - mixed-queue
      description: 'NOTE: l4sQueueType is experimental and could change or be removed in a future release. Specifies the type of queue for L4S (Low Latency, Low Loss, Scalable Throughput) traffic management. L4S is an advanced queue management approach designed to provide ultra-low latency and high throughput for internet traffic, particularly beneficial for interactive applications such as gaming, video conferencing, and virtual reality. Queue Type Descriptions: - non-l4s-queue: A traditional queue used for legacy internet traffic that does not utilize L4S enhancements. It provides standard latency and throughput levels. - l4s-queue: A dedicated queue optimized for L4S traffic, delivering ultra-low latency, low loss, and scalable throughput to support latency-sensitive applications. - mixed-queue: A shared queue that can handle both L4S and traditional traffic, offering a balance between ultra-low latency for L4S flows and compatibility with non-L4S flows.'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/l4sQueueType
      externalDocs:
        description: For more details, refer to the L4S standard.
        url: https://datatracker.ietf.org/doc/rfc9330/
    serviceClass:
      type: string
      description: 'NOTE: serviceClass is experimental and could change or be removed in a future release. The name of a Service Class, representing a QoS Profile designed to provide optimized behavior for a specific application type. While DSCP values are commonly associated with Service Classes, their use may vary across network segments and may not be applied throughout the entire end-to-end QoS session. This aligns with the serviceClass concept used in HomeDevicesQoQ for consistent terminology. Service classes define specific QoS behaviors that map to DSCP (Differentiated Services Code Point) values or Microsoft QoS traffic types. The supported mappings are: 1. Values aligned with the [RFC4594](https://datatracker.ietf.org/doc/html/rfc4594) guidelines for differentiated traffic classes. 2. Microsoft [QOS_TRAFFIC_TYPE](https://learn.microsoft.com/en-us/windows/win32/api/qos2/ne-qos2-qos_traffic_type) values for Windows developers. Supported Service Classes: | Service Class Name | DSCP Name | DSCP value (decimal) | DCSP value (binary) | Microsoft Value | Application Examples | |-----------------------|-----------|----------------------|---------------------|-----------------|----------------------------------------------------------------------| | Microsoft Voice | CS7 | 56 | 111000 | 4,5 | Microsoft QOSTrafficTypeVoice and QOSTrafficTypeControl | | Microsoft Audio/Video | CS5 | 40 | 101000 | 2,3 | Microsoft QOSTrafficTypeExcellentEffort and QOSTrafficTypeAudioVideo | | Real-Time Interactive | CS4 | 32 | 100000 | | Video conferencing and Interactive gaming | | Multimedia Streaming | AF31 | 26 | 011010 | | Streaming video and audio on demand | | Broadcast Video | CS3 | 24 | 011000 | | Broadcast TV & live events | | Low-Latency Data | AF21 | 18 | 010010 | | Client/server transactions Web-based ordering | | High-Throughput Data | AF11 | 10 | 001010 | | Store and forward applications | | Low-Priority Data | CS1 | 8 | 001000 | 1 | Any flow that has no BW assurance - also: | | | | | | | Microsoft QOSTrafficTypeBackground | | Standard | DF(CS0) | 0 | 000000 | 0 | Undifferentiated applications - also: | | | | | | | Microsoft QOSTrafficTypeBestEffort |'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/qos-profiles.yaml#/components/schemas/QosProfile/properties/serviceClass
      enum:
      - microsoft_voice
      - microsoft_audio_video
      - real_time_interactive
      - multimedia_streaming
      - broadcast_video
      - low_latency_data
      - high_throughput_data
      - low_priority_data
      - standard
      examples:
      - real_time_interactive
  type: object
  description: Data type with attributes of a QosProfile (CAMARA qos-profiles 1.1.0, QualityOnDemand release r3.2, OpenAPI component QosProfile; field names kept verbatim.)
  required:
  - id
  - type
  - name
  - status
  x-version: 0.0.1
  x-model-tags: CAMARA,QualityOnDemand,QoS,Telecom,NetworkAPI
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/QosProfile/schema.json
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

#### QosProfile NGSI-v2 key-values Example

Here is an example of a QosProfile in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QosProfile:QOS_L",
  "type": "QosProfile",
  "name": "QOS_L",
  "description": "QoS profile for live video uplink from city events",
  "status": "ACTIVE",
  "countryAvailability": [
    {
      "countryName": "ES"
    }
  ],
  "targetMinUpstreamRate": {
    "value": 10,
    "unit": "Mbps"
  },
  "maxUpstreamRate": {
    "value": 50,
    "unit": "Mbps"
  },
  "maxUpstreamBurstRate": {
    "value": 100,
    "unit": "Mbps"
  },
  "targetMinDownstreamRate": {
    "value": 5,
    "unit": "Mbps"
  },
  "maxDownstreamRate": {
    "value": 20,
    "unit": "Mbps"
  },
  "maxDownstreamBurstRate": {
    "value": 40,
    "unit": "Mbps"
  },
  "minDuration": {
    "value": 60,
    "unit": "Seconds"
  },
  "maxDuration": {
    "value": 24,
    "unit": "Hours"
  },
  "priority": 20,
  "packetDelayBudget": {
    "value": 50,
    "unit": "Milliseconds"
  },
  "jitter": {
    "value": 10,
    "unit": "Milliseconds"
  },
  "packetErrorLossRate": 3,
  "source": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA qos-profiles 1.1.0, Apache-2.0, CAMARA Project (Linux Foundation)."
}
```

</details>

#### QosProfile NGSI-v2 normalized Example

Here is an example of a QosProfile in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QosProfile:QOS_L",
  "type": "QosProfile",
  "name": {
    "type": "Text",
    "value": "QOS_L"
  },
  "description": {
    "type": "Text",
    "value": "QoS profile for live video uplink from city events"
  },
  "status": {
    "type": "Text",
    "value": "ACTIVE"
  },
  "countryAvailability": {
    "type": "StructuredValue",
    "value": [
      {
        "countryName": "ES"
      }
    ]
  },
  "targetMinUpstreamRate": {
    "type": "StructuredValue",
    "value": {
      "value": 10,
      "unit": "Mbps"
    }
  },
  "maxUpstreamRate": {
    "type": "StructuredValue",
    "value": {
      "value": 50,
      "unit": "Mbps"
    }
  },
  "maxUpstreamBurstRate": {
    "type": "StructuredValue",
    "value": {
      "value": 100,
      "unit": "Mbps"
    }
  },
  "targetMinDownstreamRate": {
    "type": "StructuredValue",
    "value": {
      "value": 5,
      "unit": "Mbps"
    }
  },
  "maxDownstreamRate": {
    "type": "StructuredValue",
    "value": {
      "value": 20,
      "unit": "Mbps"
    }
  },
  "maxDownstreamBurstRate": {
    "type": "StructuredValue",
    "value": {
      "value": 40,
      "unit": "Mbps"
    }
  },
  "minDuration": {
    "type": "StructuredValue",
    "value": {
      "value": 60,
      "unit": "Seconds"
    }
  },
  "maxDuration": {
    "type": "StructuredValue",
    "value": {
      "value": 24,
      "unit": "Hours"
    }
  },
  "priority": {
    "type": "Number",
    "value": 20
  },
  "packetDelayBudget": {
    "type": "StructuredValue",
    "value": {
      "value": 50,
      "unit": "Milliseconds"
    }
  },
  "jitter": {
    "type": "StructuredValue",
    "value": {
      "value": 10,
      "unit": "Milliseconds"
    }
  },
  "packetErrorLossRate": {
    "type": "Number",
    "value": 3
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA qos-profiles 1.1.0, Apache-2.0, CAMARA Project (Linux Foundation)."
  }
}
```

</details>

#### QosProfile NGSI-LD key-values Example

Here is an example of a QosProfile in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QosProfile:QOS_L",
  "type": "QosProfile",
  "name": "QOS_L",
  "description": "QoS profile for live video uplink from city events",
  "status": "ACTIVE",
  "countryAvailability": [
    {
      "countryName": "ES"
    }
  ],
  "targetMinUpstreamRate": {
    "value": 10,
    "unit": "Mbps"
  },
  "maxUpstreamRate": {
    "value": 50,
    "unit": "Mbps"
  },
  "maxUpstreamBurstRate": {
    "value": 100,
    "unit": "Mbps"
  },
  "targetMinDownstreamRate": {
    "value": 5,
    "unit": "Mbps"
  },
  "maxDownstreamRate": {
    "value": 20,
    "unit": "Mbps"
  },
  "maxDownstreamBurstRate": {
    "value": 40,
    "unit": "Mbps"
  },
  "minDuration": {
    "value": 60,
    "unit": "Seconds"
  },
  "maxDuration": {
    "value": 24,
    "unit": "Hours"
  },
  "priority": 20,
  "packetDelayBudget": {
    "value": 50,
    "unit": "Milliseconds"
  },
  "jitter": {
    "value": 10,
    "unit": "Milliseconds"
  },
  "packetErrorLossRate": 3,
  "source": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA qos-profiles 1.1.0, Apache-2.0, CAMARA Project (Linux Foundation).",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/QosProfile/context.jsonld"
  ]
}
```

</details>

#### QosProfile NGSI-LD normalized Example

Here is an example of a QosProfile in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QosProfile:QOS_L",
  "type": "QosProfile",
  "name": {
    "type": "Property",
    "value": "QOS_L"
  },
  "description": {
    "type": "Property",
    "value": "QoS profile for live video uplink from city events"
  },
  "status": {
    "type": "Property",
    "value": "ACTIVE"
  },
  "countryAvailability": {
    "type": "Property",
    "value": [
      {
        "countryName": "ES"
      }
    ]
  },
  "targetMinUpstreamRate": {
    "type": "Property",
    "value": {
      "value": 10,
      "unit": "Mbps"
    }
  },
  "maxUpstreamRate": {
    "type": "Property",
    "value": {
      "value": 50,
      "unit": "Mbps"
    }
  },
  "maxUpstreamBurstRate": {
    "type": "Property",
    "value": {
      "value": 100,
      "unit": "Mbps"
    }
  },
  "targetMinDownstreamRate": {
    "type": "Property",
    "value": {
      "value": 5,
      "unit": "Mbps"
    }
  },
  "maxDownstreamRate": {
    "type": "Property",
    "value": {
      "value": 20,
      "unit": "Mbps"
    }
  },
  "maxDownstreamBurstRate": {
    "type": "Property",
    "value": {
      "value": 40,
      "unit": "Mbps"
    }
  },
  "minDuration": {
    "type": "Property",
    "value": {
      "value": 60,
      "unit": "Seconds"
    }
  },
  "maxDuration": {
    "type": "Property",
    "value": {
      "value": 24,
      "unit": "Hours"
    }
  },
  "priority": {
    "type": "Property",
    "value": 20
  },
  "packetDelayBudget": {
    "type": "Property",
    "value": {
      "value": 50,
      "unit": "Milliseconds"
    }
  },
  "jitter": {
    "type": "Property",
    "value": {
      "value": 10,
      "unit": "Milliseconds"
    }
  },
  "packetErrorLossRate": {
    "type": "Property",
    "value": 3
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA qos-profiles 1.1.0, Apache-2.0, CAMARA Project (Linux Foundation)."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/QosProfile/context.jsonld"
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

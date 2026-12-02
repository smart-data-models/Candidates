<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SessionInfo
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Session related information returned in responses. Note that the device object is defined as optional and will only to be returned if provided in createSession. If more than one type of device identifier was provided, only one identifier will be returned (at implementation choice and with the original value provided in createSession). Please note that IP addresses of devices can change and get reused, so the original values may no longer identify the same device. They identified the device at the time of session creation. (CAMARA quality-on-demand 1.1.0, QualityOnDemand release r3.2, OpenAPI component SessionInfo; field names kept verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:SessionInfo:&lt;sessionId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SessionInfo'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `device[object]`: Disambiguates the device to which the session applies when multiple device identifiers were provided. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/0/properties/device](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/0/properties/device)
  - `phoneNumber[string]`: A public identifier addressing a telephone subscription. In mobile networks it corresponds to the MSISDN (Mobile Station International Subscriber Directory Number). In order to be globally unique it has to be formatted in international format, according to E.164 standard, prefixed with '+'.
  - `networkAccessIdentifier[string]`: A public identifier addressing a subscription in a mobile network. In 3GPP terminology, it corresponds to the GPSI formatted with the External Identifier ({Local Identifier}@{Domain Identifier}). Unlike the telephone number, the network access identifier is not subjected to portability ruling in force, and is individually managed by each operator.
  - `ipv4Address[object]`: The device should be identified by either the public (observed) IP address and port as seen by the application server, or the private (local) and any public (observed) IP addresses in use by the device (this information can be obtained by various means, for example from some DNS servers). If the allocated and observed IP addresses are the same (i.e. NAT is not in use) then the same address should be specified for both publicAddress and privateAddress. If NAT64 is in use, the device should be identified by its publicAddress and publicPort, or separately by its allocated IPv6 address (field ipv6Address of the Device object) In all cases, publicAddress must be specified, along with at least one of either privateAddress or publicPort, dependent upon which is known. In general, mobile devices cannot be identified by their public IPv4 address alone.
  - `ipv6Address[ipv6]`: The device should be identified by the observed IPv6 address, or by any single IPv6 address from within the subnet allocated to the device (e.g. adding ::0 to the /64 prefix). The session shall apply to all IP flows between the device subnet and the specified application server, unless further restricted by the optional parameters devicePorts or applicationServerPorts.
- `applicationServer[object]`: A server hosting backend applications to deliver some business logic to clients. The developer can choose to provide the below specified device identifiers: * `ipv4Address` * `ipv6Address`. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/applicationServer](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/applicationServer)
  - `ipv4Address[string]`: IPv4 address may be specified in form &lt;address/mask&gt; as: - address - an IPv4 number in dotted-quad form 1.2.3.4. Only this exact IP number will match the flow control rule. - address/mask - an IP number as above with a mask width of the form 1.2.3.4/24. In this case, all IP numbers from 1.2.3.0 to 1.2.3.255 will match. The bit width MUST be valid for the IP version.
  - `ipv6Address[string]`: IPv6 address may be specified in form &lt;address/mask&gt; as: - address - The /128 subnet is optional for single addresses: - 2001:db8:85a3:8d3:1319:8a2e:370:7344 - 2001:db8:85a3:8d3:1319:8a2e:370:7344/128 - address/mask - an IP v6 number with a mask: - 2001:db8:85a3:8d3::0/64 - 2001:db8:85a3:8d3::/64
- `devicePorts[object]`: The ports used locally by the device for flows to which the requested QoS profile should apply. If omitted, then the qosProfile will apply to all flows between the device and the specified application server address and ports. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/devicePorts](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/devicePorts)
  - `ranges[array]`: Range of TCP or UDP ports
  - `ports[array]`: Array of TCP or UDP ports
- `applicationServerPorts[object]`: A list of single ports or port ranges on the application server. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/applicationServerPorts](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/applicationServerPorts)
  - `ranges[array]`: Range of TCP or UDP ports
  - `ports[array]`: Array of TCP or UDP ports
- `qosProfile[uri]`: A unique name for identifying a specific QoS profile. This may follow different formats depending on the API provider implementation. Some options addresses: - A UUID style string - Support for predefined profiles QOS_S, QOS_M, QOS_L, and QOS_E - A searchable descriptive name The set of QoS Profiles that an API provider is offering may be retrieved by means of the QoS Profile API (qos-profile) or agreed on onboarding time. In CAMARA the value is the QoS profile name; here it is the id of the QosProfile entity (urn:ngsi-ld:QosProfile:&lt;name&gt;). Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/qosProfile](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/qosProfile)
- `sink[uri]`: The address to which events about all status changes of the session (e.g. session termination) shall be delivered using the selected protocol. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/sink](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/sink)
- `sessionId[uuid]`: Session ID in UUID format. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/sessionId](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/sessionId)
- `duration[int32]`: Session duration in seconds. Implementations can grant the requested session duration or set a different duration, based on network policies or conditions. - When `qosStatus` is REQUESTED, the value is the duration to be scheduled, granted by the implementation. - When `qosStatus` is AVAILABLE, the value is the overall duration since `startedAt. When the session is extended, the value is the new overall duration of the session. - When `qosStatus` is UNAVAILABLE, the value is the overall effective duration since `startedAt` until the session was terminated. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/duration](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/duration)
- `startedAt[date-time]`: Date and time when the QoS status became AVAILABLE. Not to be returned when `qosStatus` is REQUESTED. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/startedAt](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/startedAt)
- `expiresAt[date-time]`: Date and time of the QoS session expiration. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone. - When `qosStatus` is AVAILABLE, it is the limit time when the session is scheduled to finnish, if not terminated by other means. - When `qosStatus` is UNAVAILABLE, it is the time when the session was terminated. - Not to be returned when `qosStatus` is REQUESTED. When the session is extended, the value is the new expiration time of the session. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/expiresAt](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/expiresAt)
- `qosStatus[string]`: The current status of the requested QoS session. The status can be one of the following: * `REQUESTED` - QoS has been requested by creating a session * `AVAILABLE` - The requested QoS has been provided by the network * `UNAVAILABLE` - The requested QoS cannot be provided by the network due to some reason. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/qosStatus](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/qosStatus)
- `statusInfo[string]`: Reason for the new `qosStatus`. Currently `statusInfo` is only applicable when `qosStatus` is 'UNAVAILABLE'. * `DURATION_EXPIRED` - Session terminated due to requested duration expired * `NETWORK_TERMINATED` - Network terminated the session before the requested duration expired * `DELETE_REQUESTED`- User requested the deletion of the session before the requested duration expired. Model: [https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/statusInfo](https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/statusInfo)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `applicationServer`
- `duration`
- `id`
- `qosProfile`
- `qosStatus`
- `sessionId`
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
SessionInfo:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:SessionInfo:<sessionId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - SessionInfo
      description: NGSI-LD Entity type. It must be equal to 'SessionInfo'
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
    device:
      description: Disambiguates the device to which the session applies when multiple device identifiers were provided
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/0/properties/device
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
              - 203.0.113.0
            privateAddress:
              description: A single IPv4 address with no subnet mask
              type: string
              format: ipv4
              examples:
              - 203.0.113.0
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
          - publicAddress: 203.0.113.0
            publicPort: 59765
        ipv6Address:
          description: The device should be identified by the observed IPv6 address, or by any single IPv6 address from within the subnet allocated to the device (e.g. adding ::0 to the /64 prefix). The session shall apply to all IP flows between the device subnet and the specified application server, unless further restricted by the optional parameters devicePorts or applicationServerPorts.
          type: string
          format: ipv6
          examples:
          - 2001:db8:85a3:8d3:1319:8a2e:370:7344
      minProperties: 1
      maxProperties: 1
      examples:
      - phoneNumber: '+123456789'
    applicationServer:
      description: 'A server hosting backend applications to deliver some business logic to clients. The developer can choose to provide the below specified device identifiers: * `ipv4Address` * `ipv6Address`'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/applicationServer
      type: object
      properties:
        ipv4Address:
          type: string
          examples:
          - 198.51.100.0/24
          description: 'IPv4 address may be specified in form <address/mask> as: - address - an IPv4 number in dotted-quad form 1.2.3.4. Only this exact IP number will match the flow control rule. - address/mask - an IP number as above with a mask width of the form 1.2.3.4/24. In this case, all IP numbers from 1.2.3.0 to 1.2.3.255 will match. The bit width MUST be valid for the IP version.'
        ipv6Address:
          type: string
          examples:
          - 2001:db8:85a3:8d3:1319:8a2e:370:7344
          description: 'IPv6 address may be specified in form <address/mask> as: - address - The /128 subnet is optional for single addresses: - 2001:db8:85a3:8d3:1319:8a2e:370:7344 - 2001:db8:85a3:8d3:1319:8a2e:370:7344/128 - address/mask - an IP v6 number with a mask: - 2001:db8:85a3:8d3::0/64 - 2001:db8:85a3:8d3::/64'
      minProperties: 1
    devicePorts:
      description: The ports used locally by the device for flows to which the requested QoS profile should apply. If omitted, then the qosProfile will apply to all flows between the device and the specified application server address and ports
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/devicePorts
      type: object
      minProperties: 1
      properties:
        ranges:
          description: Range of TCP or UDP ports
          type: array
          minItems: 1
          items:
            type: object
            required:
            - from
            - to
            properties:
              from:
                description: TCP or UDP port number
                type: integer
                minimum: 0
                maximum: 65535
              to:
                description: TCP or UDP port number
                type: integer
                minimum: 0
                maximum: 65535
        ports:
          description: Array of TCP or UDP ports
          type: array
          minItems: 1
          items:
            description: TCP or UDP port number
            type: integer
            minimum: 0
            maximum: 65535
      examples:
      - ranges:
        - from: 5010
          to: 5020
        ports:
        - 5060
        - 5070
    applicationServerPorts:
      description: A list of single ports or port ranges on the application server
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/applicationServerPorts
      type: object
      minProperties: 1
      properties:
        ranges:
          description: Range of TCP or UDP ports
          type: array
          minItems: 1
          items:
            type: object
            required:
            - from
            - to
            properties:
              from:
                description: TCP or UDP port number
                type: integer
                minimum: 0
                maximum: 65535
              to:
                description: TCP or UDP port number
                type: integer
                minimum: 0
                maximum: 65535
        ports:
          description: Array of TCP or UDP ports
          type: array
          minItems: 1
          items:
            description: TCP or UDP port number
            type: integer
            minimum: 0
            maximum: 65535
      examples:
      - ranges:
        - from: 5010
          to: 5020
        ports:
        - 5060
        - 5070
    qosProfile:
      type: string
      format: uri
      description: 'A unique name for identifying a specific QoS profile. This may follow different formats depending on the API provider implementation. Some options addresses: - A UUID style string - Support for predefined profiles QOS_S, QOS_M, QOS_L, and QOS_E - A searchable descriptive name The set of QoS Profiles that an API provider is offering may be retrieved by means of the QoS Profile API (qos-profile) or agreed on onboarding time. In CAMARA the value is the QoS profile name; here it is the id of the QosProfile entity (urn:ngsi-ld:QosProfile:<name>).'
      x-ngsi:
        type: Relationship
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/qosProfile
    sink:
      type: string
      format: uri
      pattern: ^https:\/\/.+$
      description: The address to which events about all status changes of the session (e.g. session termination) shall be delivered using the selected protocol.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/BaseSessionInfo/properties/sink
      examples:
      - https://endpoint.example.com/sink
    sessionId:
      description: Session ID in UUID format
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/sessionId
      type: string
      format: uuid
    duration:
      description: Session duration in seconds. Implementations can grant the requested session duration or set a different duration, based on network policies or conditions. - When `qosStatus` is REQUESTED, the value is the duration to be scheduled, granted by the implementation. - When `qosStatus` is AVAILABLE, the value is the overall duration since `startedAt. When the session is extended, the value is the new overall duration of the session. - When `qosStatus` is UNAVAILABLE, the value is the overall effective duration since `startedAt` until the session was terminated.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/duration
      type: integer
      format: int32
      minimum: 1
      examples:
      - 3600
    startedAt:
      description: Date and time when the QoS status became AVAILABLE. Not to be returned when `qosStatus` is REQUESTED. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/startedAt
      type: string
      format: date-time
      examples:
      - '2024-06-01T12:00:00Z'
    expiresAt:
      description: Date and time of the QoS session expiration. It must follow [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6) and must have time zone. - When `qosStatus` is AVAILABLE, it is the limit time when the session is scheduled to finnish, if not terminated by other means. - When `qosStatus` is UNAVAILABLE, it is the time when the session was terminated. - Not to be returned when `qosStatus` is REQUESTED. When the session is extended, the value is the new expiration time of the session.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/expiresAt
      type: string
      format: date-time
      examples:
      - '2024-06-01T13:00:00Z'
    qosStatus:
      description: 'The current status of the requested QoS session. The status can be one of the following: * `REQUESTED` - QoS has been requested by creating a session * `AVAILABLE` - The requested QoS has been provided by the network * `UNAVAILABLE` - The requested QoS cannot be provided by the network due to some reason'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/qosStatus
      type: string
      enum:
      - REQUESTED
      - AVAILABLE
      - UNAVAILABLE
    statusInfo:
      description: Reason for the new `qosStatus`. Currently `statusInfo` is only applicable when `qosStatus` is 'UNAVAILABLE'. * `DURATION_EXPIRED` - Session terminated due to requested duration expired * `NETWORK_TERMINATED` - Network terminated the session before the requested duration expired * `DELETE_REQUESTED`- User requested the deletion of the session before the requested duration expired
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/camaraproject/QualityOnDemand/r3.2/code/API_definitions/quality-on-demand.yaml#/components/schemas/SessionInfo/allOf/2/properties/statusInfo
      type: string
      enum:
      - DURATION_EXPIRED
      - NETWORK_TERMINATED
      - DELETE_REQUESTED
  type: object
  description: Session related information returned in responses. Note that the device object is defined as optional and will only to be returned if provided in createSession. If more than one type of device identifier was provided, only one identifier will be returned (at implementation choice and with the original value provided in createSession). Please note that IP addresses of devices can change and get reused, so the original values may no longer identify the same device. They identified the device at the time of session creation. (CAMARA quality-on-demand 1.1.0, QualityOnDemand release r3.2, OpenAPI component SessionInfo; field names kept verbatim.)
  required:
  - id
  - type
  - applicationServer
  - qosProfile
  - sessionId
  - duration
  - qosStatus
  x-version: 0.0.1
  x-model-tags: CAMARA,QualityOnDemand,QoS,Telecom,NetworkAPI
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/SessionInfo/schema.json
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

#### SessionInfo NGSI-v2 key-values Example

Here is an example of a SessionInfo in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SessionInfo:3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "type": "SessionInfo",
  "sessionId": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "device": {
    "ipv4Address": {
      "publicAddress": "203.0.113.24",
      "publicPort": 59765
    }
  },
  "applicationServer": {
    "ipv4Address": "198.51.100.0/24"
  },
  "applicationServerPorts": {
    "ports": [
      443
    ]
  },
  "qosProfile": "urn:ngsi-ld:QosProfile:QOS_L",
  "sink": "https://endpoint.example.com/sink",
  "duration": 7200,
  "startedAt": "2026-11-07T18:00:00Z",
  "expiresAt": "2026-11-07T20:00:00Z",
  "qosStatus": "AVAILABLE",
  "source": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA quality-on-demand 1.1.0, Apache-2.0, CAMARA Project (Linux Foundation)."
}
```

</details>

#### SessionInfo NGSI-v2 normalized Example

Here is an example of a SessionInfo in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SessionInfo:3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "type": "SessionInfo",
  "sessionId": {
    "type": "Text",
    "value": "3fa85f64-5717-4562-b3fc-2c963f66afa6"
  },
  "device": {
    "type": "StructuredValue",
    "value": {
      "ipv4Address": {
        "publicAddress": "203.0.113.24",
        "publicPort": 59765
      }
    }
  },
  "applicationServer": {
    "type": "StructuredValue",
    "value": {
      "ipv4Address": "198.51.100.0/24"
    }
  },
  "applicationServerPorts": {
    "type": "StructuredValue",
    "value": {
      "ports": [
        443
      ]
    }
  },
  "qosProfile": {
    "type": "URL",
    "value": "urn:ngsi-ld:QosProfile:QOS_L"
  },
  "sink": {
    "type": "URL",
    "value": "https://endpoint.example.com/sink"
  },
  "duration": {
    "type": "Number",
    "value": 7200
  },
  "startedAt": {
    "type": "DateTime",
    "value": "2026-11-07T18:00:00Z"
  },
  "expiresAt": {
    "type": "DateTime",
    "value": "2026-11-07T20:00:00Z"
  },
  "qosStatus": {
    "type": "Text",
    "value": "AVAILABLE"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA quality-on-demand 1.1.0, Apache-2.0, CAMARA Project (Linux Foundation)."
  }
}
```

</details>

#### SessionInfo NGSI-LD key-values Example

Here is an example of a SessionInfo in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SessionInfo:3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "type": "SessionInfo",
  "sessionId": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "device": {
    "ipv4Address": {
      "publicAddress": "203.0.113.24",
      "publicPort": 59765
    }
  },
  "applicationServer": {
    "ipv4Address": "198.51.100.0/24"
  },
  "applicationServerPorts": {
    "ports": [
      443
    ]
  },
  "qosProfile": "urn:ngsi-ld:QosProfile:QOS_L",
  "sink": "https://endpoint.example.com/sink",
  "duration": 7200,
  "startedAt": "2026-11-07T18:00:00Z",
  "expiresAt": "2026-11-07T20:00:00Z",
  "qosStatus": "AVAILABLE",
  "source": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA quality-on-demand 1.1.0, Apache-2.0, CAMARA Project (Linux Foundation).",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/SessionInfo/context.jsonld"
  ]
}
```

</details>

#### SessionInfo NGSI-LD normalized Example

Here is an example of a SessionInfo in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SessionInfo:3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "type": "SessionInfo",
  "sessionId": {
    "type": "Property",
    "value": "3fa85f64-5717-4562-b3fc-2c963f66afa6"
  },
  "device": {
    "type": "Property",
    "value": {
      "ipv4Address": {
        "publicAddress": "203.0.113.24",
        "publicPort": 59765
      }
    }
  },
  "applicationServer": {
    "type": "Property",
    "value": {
      "ipv4Address": "198.51.100.0/24"
    }
  },
  "applicationServerPorts": {
    "type": "Property",
    "value": {
      "ports": [
        443
      ]
    }
  },
  "qosProfile": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:QosProfile:QOS_L"
  },
  "sink": {
    "type": "Property",
    "value": "https://endpoint.example.com/sink"
  },
  "duration": {
    "type": "Property",
    "value": 7200
  },
  "startedAt": {
    "type": "Property",
    "value": "2026-11-07T18:00:00Z"
  },
  "expiresAt": {
    "type": "Property",
    "value": "2026-11-07T20:00:00Z"
  },
  "qosStatus": {
    "type": "Property",
    "value": "AVAILABLE"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (CAMARA publishes no open data; operators expose these APIs only to registered API consumers). Device identifiers are the CAMARA specification's own example values (phone number +123456789) or documentation addresses (RFC 5737 / RFC 3849); the Madrid scenario, times and figures are invented. Structure: CAMARA quality-on-demand 1.1.0, Apache-2.0, CAMARA Project (Linux Foundation)."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/camara-apis/models/SessionInfo/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: IotManagementEvent
==========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Generic IotManagementEvent structure used to define commonalities between sub concepts of PartyIotManagementEvent and Financial IotManagementEvent. (TM Forum TMF908 IoT Device Management 4.0.0, Swagger definition IotManagementEvent; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:IotManagementEvent:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'IotManagementEvent'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `correlationId[string]`: The correlation id for this event. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/correlationId](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/correlationId)
- `description[string]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/description.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/description.)
- `domain[string]`: The domain of the event. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/domain](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/domain)
- `eventId[string]`: The identifier of the notification. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/eventId](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/eventId)
- `eventTime[date-time]`: Time of the event occurrence. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/eventTime](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/eventTime)
- `eventType[string]`: The type of the notification. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/eventType](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/eventType)
- `priority[string]`: A priority. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/priority](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/priority)
- `timeOcurred[date-time]`: The time the event occured. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/timeOcurred](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/timeOcurred)
- `title[string]`: The title of the event. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/title](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/title)
- `event[*]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/event.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/event.)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/@baseType](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/@schemaLocation](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'IotManagementEvent' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/@type](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/@type)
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
IotManagementEvent:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:IotManagementEvent:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - IotManagementEvent
      description: NGSI-LD Entity type. It must be equal to 'IotManagementEvent'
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
    correlationId:
      type: string
      description: The correlation id for this event.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/correlationId
    description:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/description.
    domain:
      type: string
      description: The domain of the event.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/domain
    eventId:
      type: string
      description: The identifier of the notification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/eventId
    eventTime:
      type: string
      format: date-time
      description: Time of the event occurrence.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/eventTime
    eventType:
      type: string
      description: The type of the notification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/eventType
    priority:
      type: string
      description: A priority.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/priority
    timeOcurred:
      type: string
      format: date-time
      description: The time the event occured.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/timeOcurred
    title:
      type: string
      description: The title of the event.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/title
    event:
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/event.
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''IotManagementEvent'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotManagementEvent/properties/@type
  type: object
  description: Generic IotManagementEvent structure used to define commonalities between sub concepts of PartyIotManagementEvent and Financial IotManagementEvent. (TM Forum TMF908 IoT Device Management 4.0.0, Swagger definition IotManagementEvent; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IotManagementEvent/schema.json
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

#### IotManagementEvent NGSI-v2 key-values Example

Here is an example of a IotManagementEvent in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotManagementEvent:09870fc3-0000-4000-8000-5616b92094b1",
  "type": "IotManagementEvent",
  "tmfType": "IotManagementEvent",
  "correlationId": "example correlationId",
  "description": "Illustrative IotManagementEvent (synthetic example generated from the TMF908 schema).",
  "domain": "example domain",
  "eventId": "example eventId",
  "eventTime": "2026-01-15T10:00:00Z",
  "eventType": "example eventType",
  "priority": "example priority",
  "timeOcurred": "2026-01-15T10:00:00Z",
  "title": "example title",
  "source": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for IotManagementEvent); values are placeholders, not real data."
}
```

</details>

#### IotManagementEvent NGSI-v2 normalized Example

Here is an example of a IotManagementEvent in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotManagementEvent:09870fc3-0000-4000-8000-5616b92094b1",
  "type": "IotManagementEvent",
  "tmfType": {
    "type": "Text",
    "value": "IotManagementEvent"
  },
  "correlationId": {
    "type": "Text",
    "value": "example correlationId"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative IotManagementEvent (synthetic example generated from the TMF908 schema)."
  },
  "domain": {
    "type": "Text",
    "value": "example domain"
  },
  "eventId": {
    "type": "Text",
    "value": "example eventId"
  },
  "eventTime": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "eventType": {
    "type": "Text",
    "value": "example eventType"
  },
  "priority": {
    "type": "Text",
    "value": "example priority"
  },
  "timeOcurred": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "title": {
    "type": "Text",
    "value": "example title"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for IotManagementEvent); values are placeholders, not real data."
  }
}
```

</details>

#### IotManagementEvent NGSI-LD key-values Example

Here is an example of a IotManagementEvent in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotManagementEvent:09870fc3-0000-4000-8000-5616b92094b1",
  "type": "IotManagementEvent",
  "tmfType": "IotManagementEvent",
  "correlationId": "example correlationId",
  "description": "Illustrative IotManagementEvent (synthetic example generated from the TMF908 schema).",
  "domain": "example domain",
  "eventId": "example eventId",
  "eventTime": "2026-01-15T10:00:00Z",
  "eventType": "example eventType",
  "priority": "example priority",
  "timeOcurred": "2026-01-15T10:00:00Z",
  "title": "example title",
  "source": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for IotManagementEvent); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IotManagementEvent/context.jsonld"
  ]
}
```

</details>

#### IotManagementEvent NGSI-LD normalized Example

Here is an example of a IotManagementEvent in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotManagementEvent:09870fc3-0000-4000-8000-5616b92094b1",
  "type": "IotManagementEvent",
  "tmfType": {
    "type": "Property",
    "value": "IotManagementEvent"
  },
  "correlationId": {
    "type": "Property",
    "value": "example correlationId"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative IotManagementEvent (synthetic example generated from the TMF908 schema)."
  },
  "domain": {
    "type": "Property",
    "value": "example domain"
  },
  "eventId": {
    "type": "Property",
    "value": "example eventId"
  },
  "eventTime": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "eventType": {
    "type": "Property",
    "value": "example eventType"
  },
  "priority": {
    "type": "Property",
    "value": "example priority"
  },
  "timeOcurred": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "title": {
    "type": "Property",
    "value": "example title"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for IotManagementEvent); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IotManagementEvent/context.jsonld"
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

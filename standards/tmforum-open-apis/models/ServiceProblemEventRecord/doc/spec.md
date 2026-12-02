<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ServiceProblemEventRecord
=================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **ServiceProblemEventRecord is a record of an event (related to a service problem) received from another system. It is a system-generated record that captures events related to a ServiceProblem, such as status changes, updates, acknowledgements, or resolution activities. It is not created directly by API consumers and serves as an audit and traceability mechanism for problem management activities. (TM Forum TMF656 Service Problem Management 5.1.0, OpenAPI component ServiceProblemEventRecord; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ServiceProblemEventRecord:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ServiceProblemEventRecord'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ServiceProblemEventRecord' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceProblemEventRecord:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `eventTime[date-time]`: Time at which the event occurred. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/eventTime](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/eventTime)
- `eventType[string]`: Type of the recorded event. This is one of the event types of Service Problem. Example: ServiceProblemCreateEvent, ServiceProblemStateChangeEvent. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/eventType](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/eventType)
- `recordTime[date-time]`: Time at which the record was created. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/recordTime](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/recordTime)
- `serviceProblem[uri]`: In TMF this is a ServiceProblemRef object; here the NGSI-LD id of the referenced ServiceProblem entity (urn:ngsi-ld:ServiceProblem:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/serviceProblem](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/serviceProblem)
- `notification[object]`: A notification from the possible Events for Service Problem (such as creation, status change, information required, change). Model: [https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/notification](https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/notification)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `tmfType`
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
ServiceProblemEventRecord:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ServiceProblemEventRecord:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ServiceProblemEventRecord
      description: NGSI-LD Entity type. It must be equal to 'ServiceProblemEventRecord'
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
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ServiceProblemEventRecord'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceProblemEventRecord:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id
    eventTime:
      type: string
      format: date-time
      description: Time at which the event occurred
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/eventTime
    eventType:
      type: string
      description: 'Type of the recorded event. This is one of the event types of Service Problem. Example: ServiceProblemCreateEvent, ServiceProblemStateChangeEvent'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/eventType
    recordTime:
      type: string
      format: date-time
      description: Time at which the record was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/recordTime
    serviceProblem:
      type: string
      format: uri
      description: In TMF this is a ServiceProblemRef object; here the NGSI-LD id of the referenced ServiceProblem entity (urn:ngsi-ld:ServiceProblem:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/serviceProblem
    notification:
      type: object
      description: A notification from the possible Events for Service Problem (such as creation, status change, information required, change).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF656_ServiceProblemManagement/blob/v5.1.0/TMF656-Service_Problem_Management-v5.1.0.oas.yaml#/components/schemas/ServiceProblemEventRecord/properties/notification
      anyOf:
      - description: ServiceProblemCreateEvent generic structure
        allOf:
        - description: event with common attributes.
          allOf:
          - $ref: '#/$defs/Extensible'
          - href:
              type: string
              description: Hyperlink reference
            id:
              type: string
              description: unique identifier
            correlationId:
              type: string
              description: The correlation id for this event.
            domain:
              type: string
              description: The domain of the event.
            title:
              type: string
              description: The title of the event.
            description:
              type: string
              description: An explanation of the event.
            priority:
              type: string
              description: A priority.
            timeOccurred:
              type: string
              format: date-time
              description: The time the event occurred.
            source:
              $ref: '#/$defs/EntityRef'
            reportingSystem:
              $ref: '#/$defs/EntityRef'
            relatedParty:
              type: array
              description: Collection of related parties
              items:
                $ref: '#/$defs/RelatedPartyRefOrPartyRoleRef'
            analyticCharacteristic:
              type: array
              description: Collection of analytic characteristics
              items:
                $ref: '#/$defs/Characteristic'
            eventId:
              type: string
              description: The identifier of the notification.
            eventTime:
              type: string
              format: date-time
              description: Time of the event occurrence.
            eventType:
              type: string
              description: The type of the notification.
            event:
              description: The event linked to the involved resource object
              type: object
        - event:
            type: object
            description: ServiceProblemCreateEventPayload generic structure
            properties:
              serviceProblem:
                $ref: '#/$defs/ServiceProblem'
            required:
            - serviceProblem
      - description: ServiceProblemInformationRequiredEvent generic structure
        allOf:
        - description: event with common attributes.
          allOf:
          - $ref: '#/$defs/Extensible'
          - href:
              type: string
              description: Hyperlink reference
            id:
              type: string
              description: unique identifier
            correlationId:
              type: string
              description: The correlation id for this event.
            domain:
              type: string
              description: The domain of the event.
            title:
              type: string
              description: The title of the event.
            description:
              type: string
              description: An explanation of the event.
            priority:
              type: string
              description: A priority.
            timeOccurred:
              type: string
              format: date-time
              description: The time the event occurred.
            source:
              $ref: '#/$defs/EntityRef'
            reportingSystem:
              $ref: '#/$defs/EntityRef'
            relatedParty:
              type: array
              description: Collection of related parties
              items:
                $ref: '#/$defs/RelatedPartyRefOrPartyRoleRef'
            analyticCharacteristic:
              type: array
              description: Collection of analytic characteristics
              items:
                $ref: '#/$defs/Characteristic'
            eventId:
              type: string
              description: The identifier of the notification.
            eventTime:
              type: string
              format: date-time
              description: Time of the event occurrence.
            eventType:
              type: string
              description: The type of the notification.
            event:
              description: The event linked to the involved resource object
              type: object
        - event:
            type: object
            description: ServiceProblemInformationRequiredEventPayload generic structure
            properties:
              serviceProblem:
                $ref: '#/$defs/ServiceProblemRef'
              informationRequired:
                $ref: '#/$defs/InformationRequiredArray'
            required:
            - serviceProblem
            - informationRequired
      - description: ServiceProblemStateChangeEvent generic structure
        allOf:
        - description: event with common attributes.
          allOf:
          - $ref: '#/$defs/Extensible'
          - href:
              type: string
              description: Hyperlink reference
            id:
              type: string
              description: unique identifier
            correlationId:
              type: string
              description: The correlation id for this event.
            domain:
              type: string
              description: The domain of the event.
            title:
              type: string
              description: The title of the event.
            description:
              type: string
              description: An explanation of the event.
            priority:
              type: string
              description: A priority.
            timeOccurred:
              type: string
              format: date-time
              description: The time the event occurred.
            source:
              $ref: '#/$defs/EntityRef'
            reportingSystem:
              $ref: '#/$defs/EntityRef'
            relatedParty:
              type: array
              description: Collection of related parties
              items:
                $ref: '#/$defs/RelatedPartyRefOrPartyRoleRef'
            analyticCharacteristic:
              type: array
              description: Collection of analytic characteristics
              items:
                $ref: '#/$defs/Characteristic'
            eventId:
              type: string
              description: The identifier of the notification.
            eventTime:
              type: string
              format: date-time
              description: Time of the event occurrence.
            eventType:
              type: string
              description: The type of the notification.
            event:
              description: The event linked to the involved resource object
              type: object
        - event:
            type: object
            description: ServiceProblemStateChangeEventPayload generic structure
            properties:
              serviceProblem:
                $ref: '#/$defs/ServiceProblem_EVO'
            required:
            - serviceProblem
      - description: ServiceProblemAttributeValueChangeEvent generic structure
        allOf:
        - description: event with common attributes.
          allOf:
          - $ref: '#/$defs/Extensible'
          - href:
              type: string
              description: Hyperlink reference
            id:
              type: string
              description: unique identifier
            correlationId:
              type: string
              description: The correlation id for this event.
            domain:
              type: string
              description: The domain of the event.
            title:
              type: string
              description: The title of the event.
            description:
              type: string
              description: An explanation of the event.
            priority:
              type: string
              description: A priority.
            timeOccurred:
              type: string
              format: date-time
              description: The time the event occurred.
            source:
              $ref: '#/$defs/EntityRef'
            reportingSystem:
              $ref: '#/$defs/EntityRef'
            relatedParty:
              type: array
              description: Collection of related parties
              items:
                $ref: '#/$defs/RelatedPartyRefOrPartyRoleRef'
            analyticCharacteristic:
              type: array
              description: Collection of analytic characteristics
              items:
                $ref: '#/$defs/Characteristic'
            eventId:
              type: string
              description: The identifier of the notification.
            eventTime:
              type: string
              format: date-time
              description: Time of the event occurrence.
            eventType:
              type: string
              description: The type of the notification.
            event:
              description: The event linked to the involved resource object
              type: object
        - event:
            type: object
            description: ServiceProblemAttributeValueChangeEventPayload generic structure
            properties:
              serviceProblem:
                $ref: '#/$defs/ServiceProblem_EVO'
            required:
            - serviceProblem
      - description: ServiceProblemDeleteEvent generic structure
        allOf:
        - description: event with common attributes.
          allOf:
          - $ref: '#/$defs/Extensible'
          - href:
              type: string
              description: Hyperlink reference
            id:
              type: string
              description: unique identifier
            correlationId:
              type: string
              description: The correlation id for this event.
            domain:
              type: string
              description: The domain of the event.
            title:
              type: string
              description: The title of the event.
            description:
              type: string
              description: An explanation of the event.
            priority:
              type: string
              description: A priority.
            timeOccurred:
              type: string
              format: date-time
              description: The time the event occurred.
            source:
              $ref: '#/$defs/EntityRef'
            reportingSystem:
              $ref: '#/$defs/EntityRef'
            relatedParty:
              type: array
              description: Collection of related parties
              items:
                $ref: '#/$defs/RelatedPartyRefOrPartyRoleRef'
            analyticCharacteristic:
              type: array
              description: Collection of analytic characteristics
              items:
                $ref: '#/$defs/Characteristic'
            eventId:
              type: string
              description: The identifier of the notification.
            eventTime:
              type: string
              format: date-time
              description: Time of the event occurrence.
            eventType:
              type: string
              description: The type of the notification.
            event:
              description: The event linked to the involved resource object
              type: object
        - event:
            type: object
            description: ServiceProblemDeleteEventPayload generic structure
            properties:
              serviceProblem:
                $ref: '#/$defs/ServiceProblem_EVO'
            required:
            - serviceProblem
  type: object
  description: ServiceProblemEventRecord is a record of an event (related to a service problem) received from another system. It is a system-generated record that captures events related to a ServiceProblem, such as status changes, updates, acknowledgements, or resolution activities. It is not created directly by API consumers and serves as an audit and traceability mechanism for problem management activities. (TM Forum TMF656 Service Problem Management 5.1.0, OpenAPI component ServiceProblemEventRecord; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceProblemEventRecord/schema.json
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

#### ServiceProblemEventRecord NGSI-v2 key-values Example

Here is an example of a ServiceProblemEventRecord in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceProblemEventRecord:42",
  "type": "ServiceProblemEventRecord",
  "tmfId": "42",
  "recordTime": "2016-08-08T10:45:30.0Z",
  "eventType": "ServiceProblemCreateEvent",
  "eventTime": "2016-08-08T10:45:25.0Z",
  "notification": {
    "eventType": "ServiceProblemCreateEvent",
    "eventTime": "2024-10-30T10:45:25.0Z",
    "eventId": "92775",
    "event": {
      "serviceProblem": {
        "id": "sp_001",
        "href": "https://mycsp.com:8080/tmf-api/serviceProblemManagement/v5/serviceProblem/sp_001",
        "category": "serviceProvider.declared",
        "priority": 1,
        "description": "Internet connection error",
        "creationDate": "2024-10-28T09:00:00.000Z",
        "lastUpdate": "2024-10-29T12:00:00.361Z",
        "statusChangeDate": "2024-10-29T12:00:00.361Z",
        "reason": "unknown",
        "status": "acknowledged",
        "originatorParty": {
          "role": "ServiceProvider",
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "partyOrPartyRole": {
            "id": "SP_00001",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/party/SP_00001",
            "name": "ABCompany",
            "@type": "PartyRef",
            "@referredType": "Organization"
          }
        },
        "affectedService": [
          {
            "id": "SP00001_Service_001",
            "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/SP00001_Service_001",
            "@type": "ServiceRef",
            "@referredType": "Service"
          }
        ],
        "@type": "ServiceProblem"
      }
    },
    "@type": "ServiceProblemCreateEvent"
  },
  "serviceProblem": "urn:ngsi-ld:ServiceProblem:sp_001",
  "tmfType": "ServiceProblemEventRecord",
  "source": "Adapted from the example payload 'ServiceProblemEventRecord_retrieve_example_response' of the TMF656 Service Problem Management 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ServiceProblemEventRecord NGSI-v2 normalized Example

Here is an example of a ServiceProblemEventRecord in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceProblemEventRecord:42",
  "type": "ServiceProblemEventRecord",
  "tmfId": {
    "type": "Text",
    "value": "42"
  },
  "recordTime": {
    "type": "DateTime",
    "value": "2016-08-08T10:45:30.0Z"
  },
  "eventType": {
    "type": "Text",
    "value": "ServiceProblemCreateEvent"
  },
  "eventTime": {
    "type": "DateTime",
    "value": "2016-08-08T10:45:25.0Z"
  },
  "notification": {
    "type": "StructuredValue",
    "value": {
      "eventType": "ServiceProblemCreateEvent",
      "eventTime": "2024-10-30T10:45:25.0Z",
      "eventId": "92775",
      "event": {
        "serviceProblem": {
          "id": "sp_001",
          "href": "https://mycsp.com:8080/tmf-api/serviceProblemManagement/v5/serviceProblem/sp_001",
          "category": "serviceProvider.declared",
          "priority": 1,
          "description": "Internet connection error",
          "creationDate": "2024-10-28T09:00:00.000Z",
          "lastUpdate": "2024-10-29T12:00:00.361Z",
          "statusChangeDate": "2024-10-29T12:00:00.361Z",
          "reason": "unknown",
          "status": "acknowledged",
          "originatorParty": {
            "role": "ServiceProvider",
            "@type": "RelatedPartyRefOrPartyRoleRef",
            "partyOrPartyRole": {
              "id": "SP_00001",
              "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/party/SP_00001",
              "name": "ABCompany",
              "@type": "PartyRef",
              "@referredType": "Organization"
            }
          },
          "affectedService": [
            {
              "id": "SP00001_Service_001",
              "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/SP00001_Service_001",
              "@type": "ServiceRef",
              "@referredType": "Service"
            }
          ],
          "@type": "ServiceProblem"
        }
      },
      "@type": "ServiceProblemCreateEvent"
    }
  },
  "serviceProblem": {
    "type": "URL",
    "value": "urn:ngsi-ld:ServiceProblem:sp_001"
  },
  "tmfType": {
    "type": "Text",
    "value": "ServiceProblemEventRecord"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'ServiceProblemEventRecord_retrieve_example_response' of the TMF656 Service Problem Management 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ServiceProblemEventRecord NGSI-LD key-values Example

Here is an example of a ServiceProblemEventRecord in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceProblemEventRecord:42",
  "type": "ServiceProblemEventRecord",
  "tmfId": "42",
  "recordTime": "2016-08-08T10:45:30.0Z",
  "eventType": "ServiceProblemCreateEvent",
  "eventTime": "2016-08-08T10:45:25.0Z",
  "notification": {
    "eventType": "ServiceProblemCreateEvent",
    "eventTime": "2024-10-30T10:45:25.0Z",
    "eventId": "92775",
    "event": {
      "serviceProblem": {
        "id": "sp_001",
        "href": "https://mycsp.com:8080/tmf-api/serviceProblemManagement/v5/serviceProblem/sp_001",
        "category": "serviceProvider.declared",
        "priority": 1,
        "description": "Internet connection error",
        "creationDate": "2024-10-28T09:00:00.000Z",
        "lastUpdate": "2024-10-29T12:00:00.361Z",
        "statusChangeDate": "2024-10-29T12:00:00.361Z",
        "reason": "unknown",
        "status": "acknowledged",
        "originatorParty": {
          "role": "ServiceProvider",
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "partyOrPartyRole": {
            "id": "SP_00001",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/party/SP_00001",
            "name": "ABCompany",
            "@type": "PartyRef",
            "@referredType": "Organization"
          }
        },
        "affectedService": [
          {
            "id": "SP00001_Service_001",
            "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/SP00001_Service_001",
            "@type": "ServiceRef",
            "@referredType": "Service"
          }
        ],
        "@type": "ServiceProblem"
      }
    },
    "@type": "ServiceProblemCreateEvent"
  },
  "serviceProblem": "urn:ngsi-ld:ServiceProblem:sp_001",
  "tmfType": "ServiceProblemEventRecord",
  "source": "Adapted from the example payload 'ServiceProblemEventRecord_retrieve_example_response' of the TMF656 Service Problem Management 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceProblemEventRecord/context.jsonld"
  ]
}
```

</details>

#### ServiceProblemEventRecord NGSI-LD normalized Example

Here is an example of a ServiceProblemEventRecord in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceProblemEventRecord:42",
  "type": "ServiceProblemEventRecord",
  "tmfId": {
    "type": "Property",
    "value": "42"
  },
  "recordTime": {
    "type": "Property",
    "value": "2016-08-08T10:45:30.0Z"
  },
  "eventType": {
    "type": "Property",
    "value": "ServiceProblemCreateEvent"
  },
  "eventTime": {
    "type": "Property",
    "value": "2016-08-08T10:45:25.0Z"
  },
  "notification": {
    "type": "Property",
    "value": {
      "eventType": "ServiceProblemCreateEvent",
      "eventTime": "2024-10-30T10:45:25.0Z",
      "eventId": "92775",
      "event": {
        "serviceProblem": {
          "id": "sp_001",
          "href": "https://mycsp.com:8080/tmf-api/serviceProblemManagement/v5/serviceProblem/sp_001",
          "category": "serviceProvider.declared",
          "priority": 1,
          "description": "Internet connection error",
          "creationDate": "2024-10-28T09:00:00.000Z",
          "lastUpdate": "2024-10-29T12:00:00.361Z",
          "statusChangeDate": "2024-10-29T12:00:00.361Z",
          "reason": "unknown",
          "status": "acknowledged",
          "originatorParty": {
            "role": "ServiceProvider",
            "@type": "RelatedPartyRefOrPartyRoleRef",
            "partyOrPartyRole": {
              "id": "SP_00001",
              "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/party/SP_00001",
              "name": "ABCompany",
              "@type": "PartyRef",
              "@referredType": "Organization"
            }
          },
          "affectedService": [
            {
              "id": "SP00001_Service_001",
              "href": "https://mycsp.com:8080/tmf-api/serviceInventory/v5/service/SP00001_Service_001",
              "@type": "ServiceRef",
              "@referredType": "Service"
            }
          ],
          "@type": "ServiceProblem"
        }
      },
      "@type": "ServiceProblemCreateEvent"
    }
  },
  "serviceProblem": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ServiceProblem:sp_001"
  },
  "tmfType": {
    "type": "Property",
    "value": "ServiceProblemEventRecord"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'ServiceProblemEventRecord_retrieve_example_response' of the TMF656 Service Problem Management 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceProblemEventRecord/context.jsonld"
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

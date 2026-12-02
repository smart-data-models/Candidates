<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Event
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **event with common attributes. (TM Forum TMF688 Event Streaming API 4.0.0, Swagger definition Event; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Event:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Event'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `correlationId[string]`: The correlation id for this event. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/correlationId](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/correlationId)
- `description[string]`: An explnatory of the event. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/description](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/description)
- `domain[string]`: The domain of the event. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/domain](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/domain)
- `eventId[string]`: The identifier of the notification. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/eventId](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/eventId)
- `eventTime[date-time]`: Time of the event occurrence. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/eventTime](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/eventTime)
- `eventType[string]`: The type of the notification. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/eventType](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/eventType)
- `priority[string]`: A priority. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/priority](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/priority)
- `timeOcurred[date-time]`: The time the event occured. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/timeOcurred](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/timeOcurred)
- `title[string]`: The title of the event. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/title](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/title)
- `analyticCharacteristic[array]`: Describes a given characteristic of an object or entity through a name/value pair. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/analyticCharacteristic](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/analyticCharacteristic)
- `event[*]`: The event linked to the involved resource object. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/event](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/event)
- `relatedParty[array]`: Related Entity reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/relatedParty](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/relatedParty)
- `reportingSystem[object]`: Reporting System described by EntityRef. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/reportingSystem](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/reportingSystem)
  - `id[string]`: Unique identifier of a related entity.
  - `href[string]`: Reference of the related entity.
  - `name[string]`: Name of the related entity.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `tmfSource[object]`: Renamed from TMF 'source' (clash with the Smart Data Models common attribute 'source'). Source Entity described by EntityRef. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/source](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/source)
  - `id[string]`: Unique identifier of a related entity.
  - `href[string]`: Reference of the related entity.
  - `name[string]`: Name of the related entity.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/@baseType](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/@schemaLocation](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Event' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/@type](https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/@type)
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
Event:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Event:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Event
      description: NGSI-LD Entity type. It must be equal to 'Event'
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
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/correlationId
    description:
      type: string
      description: An explnatory of the event.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/description
    domain:
      type: string
      description: The domain of the event.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/domain
    eventId:
      type: string
      description: The identifier of the notification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/eventId
    eventTime:
      type: string
      format: date-time
      description: Time of the event occurrence.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/eventTime
    eventType:
      type: string
      description: The type of the notification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/eventType
    priority:
      type: string
      description: A priority.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/priority
    timeOcurred:
      type: string
      format: date-time
      description: The time the event occured.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/timeOcurred
    title:
      type: string
      description: The title of the event.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/title
    analyticCharacteristic:
      type: array
      items:
        type: object
        description: Describes a given characteristic of an object or entity through a name/value pair.
        required:
        - name
        - value
        properties:
          id:
            type: string
            description: Unique identifier of the characteristic
          name:
            type: string
            description: Name of the characteristic
          valueType:
            type: string
            description: Data type of the value of the characteristic
          characteristicRelationship:
            type: array
            items:
              type: object
              description: Another Characteristic that is related to the current Characteristic;
              properties:
                id:
                  type: string
                  description: Unique identifier of the characteristic
                relationshipType:
                  type: string
                  description: The type of relationship
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
          value:
            description: The value of the characteristic
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: Describes a given characteristic of an object or entity through a name/value pair.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/analyticCharacteristic
    event:
      description: The event linked to the involved resource object
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/event
    relatedParty:
      type: array
      items:
        type: object
        description: Related Entity reference. A related party defines party or party role linked to a specific entity.
        required:
        - '@referredType'
        - id
        properties:
          id:
            type: string
            description: Unique identifier of a related entity.
          href:
            type: string
            description: Reference of the related entity.
          name:
            type: string
            description: Name of the related entity.
          role:
            type: string
            description: Role played by the related party
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: Related Entity reference. A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/relatedParty
    reportingSystem:
      type: object
      description: Reporting System described by EntityRef
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/reportingSystem
      properties:
        id:
          type: string
          description: Unique identifier of a related entity.
        href:
          type: string
          description: Reference of the related entity.
        name:
          type: string
          description: Name of the related entity.
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          type: string
          description: When sub-classing, this defines the sub-class entity name
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
      required:
      - id
    tmfSource:
      type: object
      description: Renamed from TMF 'source' (clash with the Smart Data Models common attribute 'source'). Source Entity described by EntityRef
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/source
      properties:
        id:
          type: string
          description: Unique identifier of a related entity.
        href:
          type: string
          description: Reference of the related entity.
        name:
          type: string
          description: Name of the related entity.
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          type: string
          description: When sub-classing, this defines the sub-class entity name
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
      required:
      - id
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Event'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF688-Event/blob/a88d5266404d6b1f38504a9bdc149d636ccf4ab2/TMF688-Event-v4.0.0.swagger.json#/definitions/Event/properties/@type
  type: object
  description: event with common attributes. (TM Forum TMF688 Event Streaming API 4.0.0, Swagger definition Event; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Event/schema.json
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

#### Event NGSI-v2 key-values Example

Here is an example of a Event in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Event:a4ecfc70-0000-4000-8000-574394990cf1",
  "type": "Event",
  "tmfType": "Event",
  "correlationId": "example correlationId",
  "description": "Illustrative Event (synthetic example generated from the TMF688 schema).",
  "domain": "example domain",
  "eventId": "example eventId",
  "eventTime": "2026-01-15T10:00:00Z",
  "eventType": "example eventType",
  "priority": "example priority",
  "timeOcurred": "2026-01-15T10:00:00Z",
  "title": "example title",
  "source": "Synthetic example generated from the TMF688 Event Streaming API 4.0.0 Swagger schema (the specification has no example payload for Event); values are placeholders, not real data."
}
```

</details>

#### Event NGSI-v2 normalized Example

Here is an example of a Event in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Event:a4ecfc70-0000-4000-8000-574394990cf1",
  "type": "Event",
  "tmfType": {
    "type": "Text",
    "value": "Event"
  },
  "correlationId": {
    "type": "Text",
    "value": "example correlationId"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative Event (synthetic example generated from the TMF688 schema)."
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
    "value": "Synthetic example generated from the TMF688 Event Streaming API 4.0.0 Swagger schema (the specification has no example payload for Event); values are placeholders, not real data."
  }
}
```

</details>

#### Event NGSI-LD key-values Example

Here is an example of a Event in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Event:a4ecfc70-0000-4000-8000-574394990cf1",
  "type": "Event",
  "tmfType": "Event",
  "correlationId": "example correlationId",
  "description": "Illustrative Event (synthetic example generated from the TMF688 schema).",
  "domain": "example domain",
  "eventId": "example eventId",
  "eventTime": "2026-01-15T10:00:00Z",
  "eventType": "example eventType",
  "priority": "example priority",
  "timeOcurred": "2026-01-15T10:00:00Z",
  "title": "example title",
  "source": "Synthetic example generated from the TMF688 Event Streaming API 4.0.0 Swagger schema (the specification has no example payload for Event); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Event/context.jsonld"
  ]
}
```

</details>

#### Event NGSI-LD normalized Example

Here is an example of a Event in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Event:a4ecfc70-0000-4000-8000-574394990cf1",
  "type": "Event",
  "tmfType": {
    "type": "Property",
    "value": "Event"
  },
  "correlationId": {
    "type": "Property",
    "value": "example correlationId"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative Event (synthetic example generated from the TMF688 schema)."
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
    "value": "Synthetic example generated from the TMF688 Event Streaming API 4.0.0 Swagger schema (the specification has no example payload for Event); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Event/context.jsonld"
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

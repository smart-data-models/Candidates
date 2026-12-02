<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ThresholdJob
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The Threshold Job is the operational entity to execute a threshold (a set of threshold rules). As part of the definition of a Threshold Job, a scope of monitored objects is provided and a schedule for the threshold evaluation is determined. (TM Forum TMF649 Performance Thresholding 5.0.0, OpenAPI component ThresholdJob; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ThresholdJob:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ThresholdJob'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ThresholdJob' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ThresholdJob:&lt;tmfId&gt;. Unique identifier of the Threshold Job, used to reference and manage it within the Threshold Management system. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/id](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/id)
- `adminState[string]`: Enumeration of administrative states of a resource. Possible values indicate whether the resource is locked, unlocked, or shutting down. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/adminState](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/adminState)
- `creationDate[date-time]`: Timestamp indicating when the Threshold Job was originally created in the Performance Management system. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/creationDate](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/creationDate)
- `executionState[string]`: The current runtime state of the Threshold Job. Supported states: 'Active' - The job is currently active and executing threshold evaluation. 'Suspended' - The job is temporarily stopped but can be resumed. 'Failed' - The job stopped due to a failure. 'Completed' - The job has finished its execution successfully and is no longer active. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/executionState](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/executionState)
- `granularity[string]`: Defines the evaluation granularity of the Threshold Job (e.g., G_5MN, G_15MN, G_30MN, G_1H). It specifies the periodic time interval at which KPIs are assessed against threshold rules. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/granularity](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/granularity)
- `jobPriority[int32]`: Relative priority level assigned to the Threshold Job. Higher priority jobs may be executed or scheduled ahead of lower priority jobs. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/jobPriority](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/jobPriority)
- `lastUpdate[date-time]`: Timestamp of the most recent update or modification to the Threshold Job definition. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/lastUpdate](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/lastUpdate)
- `monitoredObjectsCriteria[array]`: Criteria that define the scope of monitored objects (resources, services, or customers) to which the Threshold Job applies. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/monitoredObjectsCriteria](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/monitoredObjectsCriteria)
- `performanceThreshold[uri]`: In TMF this is a ThresholdRef object; here the NGSI-LD id of the referenced Threshold entity (urn:ngsi-ld:Threshold:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/performanceThreshold](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/performanceThreshold)
- `scheduleDefinition[*]`: The schedule definition for running jobs. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/scheduleDefinition](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/scheduleDefinition)
- `trackingRecord[string]`: Optional field to store tracking or correlation information related to the Threshold Job (e.g., audit trails, external references, or operator notes). Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/trackingRecord](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/trackingRecord)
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
ThresholdJob:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ThresholdJob:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ThresholdJob
      description: NGSI-LD Entity type. It must be equal to 'ThresholdJob'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ThresholdJob'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ThresholdJob:<tmfId>. Unique identifier of the Threshold Job, used to reference and manage it within the Threshold Management system.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/id
    adminState:
      enum:
      - LOCKED
      - UNLOCKED
      - SHUTTING_DOWN
      type: string
      description: Enumeration of administrative states of a resource. Possible values indicate whether the resource is locked, unlocked, or shutting down.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/adminState
    creationDate:
      type: string
      format: date-time
      description: Timestamp indicating when the Threshold Job was originally created in the Performance Management system.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/creationDate
    executionState:
      type: string
      description: 'The current runtime state of the Threshold Job. Supported states: ''Active'' - The job is currently active and executing threshold evaluation. ''Suspended'' - The job is temporarily stopped but can be resumed. ''Failed'' - The job stopped due to a failure. ''Completed'' - The job has finished its execution successfully and is no longer active.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/executionState
    granularity:
      type: string
      description: Defines the evaluation granularity of the Threshold Job (e.g., G_5MN, G_15MN, G_30MN, G_1H). It specifies the periodic time interval at which KPIs are assessed against threshold rules.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/granularity
    jobPriority:
      type: integer
      format: int32
      description: Relative priority level assigned to the Threshold Job. Higher priority jobs may be executed or scheduled ahead of lower priority jobs.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/jobPriority
    lastUpdate:
      type: string
      format: date-time
      description: Timestamp of the most recent update or modification to the Threshold Job definition.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/lastUpdate
    monitoredObjectsCriteria:
      type: array
      items:
        type: object
        description: Monitored objects are specified by the MonitoredObjectsCriteria.
        properties:
          monitoredObjectFilter:
            description: A filter that can be used in conjunction with the monitored object class for specifying the set of instances that are referenced
            type: string
      description: Criteria that define the scope of monitored objects (resources, services, or customers) to which the Threshold Job applies.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/monitoredObjectsCriteria
    performanceThreshold:
      type: string
      format: uri
      description: In TMF this is a ThresholdRef object; here the NGSI-LD id of the referenced Threshold entity (urn:ngsi-ld:Threshold:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/performanceThreshold
    scheduleDefinition:
      allOf:
      - '@type':
          type: string
          description: When sub-classing, this defines the sub-class Extensible name
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
      - id:
          type: string
          description: Identifier of the schedule definition, it should be locally unique
        validFor:
          type: object
          description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
          properties:
            startDateTime:
              description: Start of the time period, using IETC-RFC-3339 format
              type: string
              format: date-time
              examples:
              - '1985-04-12T23:20:50.52Z'
            endDateTime:
              description: End of the time period, using IETC-RFC-3339 format
              type: string
              format: date-time
              examples:
              - '1985-04-12T23:20:50.52Z'
        recurringFrequency:
          description: 'A recurring frequency to run a job within day that is included in schedule definition, for example: every 5 minutes, 15 minute, 30 minutes, 1 hour'
          type: string
        excludedDate:
          description: A list of specific dates that should be excluded from the Schedule Definition.
          type: array
          items:
            type: string
            format: date-time
        scheduleDefinitionHourRange:
          description: A list of time ranges within a specific day that the schedule will be active on, for example 08:00-12:00, 16:00-19:00.
          type: array
          items:
            type: object
            description: Represents a range of hours within a single day. The range can have only a start time, only an end time, or both. Times must be specified in 24-hour HH:mm format.
            properties:
              startHour:
                description: The beginning of the hour range, expressed in 24-hour HH:mm format (e.g., 09:00 for 9 AM, 17:30 for 5:30 PM).
                type: string
                pattern: ^([01]\d|2[0-3]):([0-5]\d)$
                examples:
                - 09:00
              endHour:
                description: The end of the hour range, expressed in 24-hour HH:mm format (e.g., 12:00 for noon, 23:59 for one minute before midnight).
                type: string
                pattern: ^([01]\d|2[0-3]):([0-5]\d)$
                examples:
                - '12:00'
        weeklyScheduleDefinition:
          description: The weekly schedule is used to define a schedule that is based on the days of the week, e.g. a schedule that will be active only on Monday and Tuesday.
          type: array
          items:
            allOf:
            - '@type':
                type: string
                description: When sub-classing, this defines the sub-class Extensible name
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
            - days:
                type: array
                items:
                  type: integer
                  minimum: 1
                  maximum: 7
                uniqueItems: true
                description: List of days in the week on which recurrence occurs.
        monthlyScheduleDayOfMonthDefinition:
          description: The schedule definition for running the threshold job
          type: array
          items:
            type: string
            format: date-time
        monthlyScheduleDayOfWeekDefinition:
          allOf:
          - type: object
            description: Base Extensible schema for use in TMForum Open-APIs - When used for in a schema it means that the Entity described by the schema MUST be extended with the @type
            properties:
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class Extensible name
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
            required:
            - '@type'
          - type: object
            properties:
              dayOfMonthRecurrence:
                type: array
                items:
                  allOf:
                  - $ref: '#/$defs/Extensible'
                  - days:
                      type: array
                      items: {}
                      uniqueItems: true
                      description: List of days in the month on which recurrence occurs.
              recurringDaySequence:
                type: string
        dateScheduleDefinition:
          description: The date schedule is used to define a schedule that is based on specific dates and times. Each value must be a valid IETF RFC 3339 date-time string (e.g., '2015-12-31T23:59:59Z', '2013-02-28T09:00:00-05:00').
          type: array
          items:
            type: string
            format: date-time
          examples:
          - - '2015-12-31T23:59:59Z'
            - '2013-02-28T09:00:00-05:00'
      description: The schedule definition for running jobs.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/scheduleDefinition
    trackingRecord:
      type: string
      description: Optional field to store tracking or correlation information related to the Threshold Job (e.g., audit trails, external references, or operator notes).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdJob/properties/trackingRecord
  type: object
  description: The Threshold Job is the operational entity to execute a threshold (a set of threshold rules). As part of the definition of a Threshold Job, a scope of monitored objects is provided and a schedule for the threshold evaluation is determined. (TM Forum TMF649 Performance Thresholding 5.0.0, OpenAPI component ThresholdJob; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ThresholdJob/schema.json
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

#### ThresholdJob NGSI-v2 key-values Example

Here is an example of a ThresholdJob in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ThresholdJob:3a34f89-0046-tjb-01",
  "type": "ThresholdJob",
  "tmfType": "ThresholdJob",
  "adminState": "LOCKED",
  "creationDate": "2025-02-12T06:37:22Z",
  "executionState": "Active",
  "granularity": "G_30MN",
  "tmfId": "3a34f89-0046-tjb-01",
  "jobPriority": 610,
  "lastUpdate": "2025-02-12T06:37:22Z",
  "monitoredObjectsCriteria": [
    {
      "monitoredObjectFilter": "nodeName=Router01"
    }
  ],
  "performanceThreshold": "urn:ngsi-ld:Threshold:f3a34f89-0046-pfth-01",
  "scheduleDefinition": {
    "@type": "ScheduleDefinition",
    "@baseType": "ScheduleDefinition",
    "@schemaLocation": "/schema-registry/v5/ScheduleDefinition.yaml",
    "id": "f3a34f89-0046-sd-01",
    "validFor": {
      "startDateTime": "2025-04-01T06:37:22Z",
      "endDateTime": "2025-04-15T06:37:22Z"
    },
    "recurringFrequency": "every 5 minutes",
    "excludedDate": [
      "2025-02-12T06:37:22Z"
    ],
    "scheduleDefinitionHourRange": [
      {
        "startHour": "09:00",
        "endHour": "17:30"
      }
    ],
    "weeklyScheduleDefinition": [],
    "monthlyScheduleDayOfMonthDefinition": [
      "2025-04-01T06:37:22Z",
      "2025-02-15T06:37:22Z"
    ],
    "monthlyScheduleDayOfWeekDefinition": {
      "@type": "MonthlyScheduleDayOfWeekDefinition",
      "@baseType": "MonthlyScheduleDayOfWeekDefinition",
      "@schemaLocation": "/schema-registry/v5/MonthlyScheduleDayOfWeekDefinition.yaml",
      "dayOfMonthRecurrence": [
        {
          "@type": "DayOfMonthRecurrence",
          "@baseType": "DayOfMonthRecurrence",
          "@schemaLocation": "/schema-registry/v5/DayOfMonthRecurrence.yaml"
        }
      ],
      "recurringDaySequence": "FirstWeekOfMonth"
    }
  },
  "trackingRecord": "Router01_PacketDropRate_ThresholdMonitoring_ExecutionLog",
  "source": "Adapted from the example payload 'ThresholdJobGet200ApplicationJson_response' of the TMF649 Performance Thresholding 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ThresholdJob NGSI-v2 normalized Example

Here is an example of a ThresholdJob in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ThresholdJob:3a34f89-0046-tjb-01",
  "type": "ThresholdJob",
  "tmfType": {
    "type": "Text",
    "value": "ThresholdJob"
  },
  "adminState": {
    "type": "Text",
    "value": "LOCKED"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2025-02-12T06:37:22Z"
  },
  "executionState": {
    "type": "Text",
    "value": "Active"
  },
  "granularity": {
    "type": "Text",
    "value": "G_30MN"
  },
  "tmfId": {
    "type": "Text",
    "value": "3a34f89-0046-tjb-01"
  },
  "jobPriority": {
    "type": "Number",
    "value": 610
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2025-02-12T06:37:22Z"
  },
  "monitoredObjectsCriteria": {
    "type": "StructuredValue",
    "value": [
      {
        "monitoredObjectFilter": "nodeName=Router01"
      }
    ]
  },
  "performanceThreshold": {
    "type": "URL",
    "value": "urn:ngsi-ld:Threshold:f3a34f89-0046-pfth-01"
  },
  "scheduleDefinition": {
    "type": "StructuredValue",
    "value": {
      "@type": "ScheduleDefinition",
      "@baseType": "ScheduleDefinition",
      "@schemaLocation": "/schema-registry/v5/ScheduleDefinition.yaml",
      "id": "f3a34f89-0046-sd-01",
      "validFor": {
        "startDateTime": "2025-04-01T06:37:22Z",
        "endDateTime": "2025-04-15T06:37:22Z"
      },
      "recurringFrequency": "every 5 minutes",
      "excludedDate": [
        "2025-02-12T06:37:22Z"
      ],
      "scheduleDefinitionHourRange": [
        {
          "startHour": "09:00",
          "endHour": "17:30"
        }
      ],
      "weeklyScheduleDefinition": [],
      "monthlyScheduleDayOfMonthDefinition": [
        "2025-04-01T06:37:22Z",
        "2025-02-15T06:37:22Z"
      ],
      "monthlyScheduleDayOfWeekDefinition": {
        "@type": "MonthlyScheduleDayOfWeekDefinition",
        "@baseType": "MonthlyScheduleDayOfWeekDefinition",
        "@schemaLocation": "/schema-registry/v5/MonthlyScheduleDayOfWeekDefinition.yaml",
        "dayOfMonthRecurrence": [
          {
            "@type": "DayOfMonthRecurrence",
            "@baseType": "DayOfMonthRecurrence",
            "@schemaLocation": "/schema-registry/v5/DayOfMonthRecurrence.yaml"
          }
        ],
        "recurringDaySequence": "FirstWeekOfMonth"
      }
    }
  },
  "trackingRecord": {
    "type": "Text",
    "value": "Router01_PacketDropRate_ThresholdMonitoring_ExecutionLog"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'ThresholdJobGet200ApplicationJson_response' of the TMF649 Performance Thresholding 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ThresholdJob NGSI-LD key-values Example

Here is an example of a ThresholdJob in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ThresholdJob:3a34f89-0046-tjb-01",
  "type": "ThresholdJob",
  "tmfType": "ThresholdJob",
  "adminState": "LOCKED",
  "creationDate": "2025-02-12T06:37:22Z",
  "executionState": "Active",
  "granularity": "G_30MN",
  "tmfId": "3a34f89-0046-tjb-01",
  "jobPriority": 610,
  "lastUpdate": "2025-02-12T06:37:22Z",
  "monitoredObjectsCriteria": [
    {
      "monitoredObjectFilter": "nodeName=Router01"
    }
  ],
  "performanceThreshold": "urn:ngsi-ld:Threshold:f3a34f89-0046-pfth-01",
  "scheduleDefinition": {
    "@type": "ScheduleDefinition",
    "@baseType": "ScheduleDefinition",
    "@schemaLocation": "/schema-registry/v5/ScheduleDefinition.yaml",
    "id": "f3a34f89-0046-sd-01",
    "validFor": {
      "startDateTime": "2025-04-01T06:37:22Z",
      "endDateTime": "2025-04-15T06:37:22Z"
    },
    "recurringFrequency": "every 5 minutes",
    "excludedDate": [
      "2025-02-12T06:37:22Z"
    ],
    "scheduleDefinitionHourRange": [
      {
        "startHour": "09:00",
        "endHour": "17:30"
      }
    ],
    "weeklyScheduleDefinition": [],
    "monthlyScheduleDayOfMonthDefinition": [
      "2025-04-01T06:37:22Z",
      "2025-02-15T06:37:22Z"
    ],
    "monthlyScheduleDayOfWeekDefinition": {
      "@type": "MonthlyScheduleDayOfWeekDefinition",
      "@baseType": "MonthlyScheduleDayOfWeekDefinition",
      "@schemaLocation": "/schema-registry/v5/MonthlyScheduleDayOfWeekDefinition.yaml",
      "dayOfMonthRecurrence": [
        {
          "@type": "DayOfMonthRecurrence",
          "@baseType": "DayOfMonthRecurrence",
          "@schemaLocation": "/schema-registry/v5/DayOfMonthRecurrence.yaml"
        }
      ],
      "recurringDaySequence": "FirstWeekOfMonth"
    }
  },
  "trackingRecord": "Router01_PacketDropRate_ThresholdMonitoring_ExecutionLog",
  "source": "Adapted from the example payload 'ThresholdJobGet200ApplicationJson_response' of the TMF649 Performance Thresholding 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ThresholdJob/context.jsonld"
  ]
}
```

</details>

#### ThresholdJob NGSI-LD normalized Example

Here is an example of a ThresholdJob in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ThresholdJob:3a34f89-0046-tjb-01",
  "type": "ThresholdJob",
  "tmfType": {
    "type": "Property",
    "value": "ThresholdJob"
  },
  "adminState": {
    "type": "Property",
    "value": "LOCKED"
  },
  "creationDate": {
    "type": "Property",
    "value": "2025-02-12T06:37:22Z"
  },
  "executionState": {
    "type": "Property",
    "value": "Active"
  },
  "granularity": {
    "type": "Property",
    "value": "G_30MN"
  },
  "tmfId": {
    "type": "Property",
    "value": "3a34f89-0046-tjb-01"
  },
  "jobPriority": {
    "type": "Property",
    "value": 610
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2025-02-12T06:37:22Z"
  },
  "monitoredObjectsCriteria": {
    "type": "Property",
    "value": [
      {
        "monitoredObjectFilter": "nodeName=Router01"
      }
    ]
  },
  "performanceThreshold": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Threshold:f3a34f89-0046-pfth-01"
  },
  "scheduleDefinition": {
    "type": "Property",
    "value": {
      "@type": "ScheduleDefinition",
      "@baseType": "ScheduleDefinition",
      "@schemaLocation": "/schema-registry/v5/ScheduleDefinition.yaml",
      "id": "f3a34f89-0046-sd-01",
      "validFor": {
        "startDateTime": "2025-04-01T06:37:22Z",
        "endDateTime": "2025-04-15T06:37:22Z"
      },
      "recurringFrequency": "every 5 minutes",
      "excludedDate": [
        "2025-02-12T06:37:22Z"
      ],
      "scheduleDefinitionHourRange": [
        {
          "startHour": "09:00",
          "endHour": "17:30"
        }
      ],
      "weeklyScheduleDefinition": [],
      "monthlyScheduleDayOfMonthDefinition": [
        "2025-04-01T06:37:22Z",
        "2025-02-15T06:37:22Z"
      ],
      "monthlyScheduleDayOfWeekDefinition": {
        "@type": "MonthlyScheduleDayOfWeekDefinition",
        "@baseType": "MonthlyScheduleDayOfWeekDefinition",
        "@schemaLocation": "/schema-registry/v5/MonthlyScheduleDayOfWeekDefinition.yaml",
        "dayOfMonthRecurrence": [
          {
            "@type": "DayOfMonthRecurrence",
            "@baseType": "DayOfMonthRecurrence",
            "@schemaLocation": "/schema-registry/v5/DayOfMonthRecurrence.yaml"
          }
        ],
        "recurringDaySequence": "FirstWeekOfMonth"
      }
    }
  },
  "trackingRecord": {
    "type": "Property",
    "value": "Router01_PacketDropRate_ThresholdMonitoring_ExecutionLog"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'ThresholdJobGet200ApplicationJson_response' of the TMF649 Performance Thresholding 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ThresholdJob/context.jsonld"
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

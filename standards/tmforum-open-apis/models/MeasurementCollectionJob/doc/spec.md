<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: MeasurementCollectionJob
================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Used to control the periodic collection of performance indicators, implemented as a sub-entity of the PM Measurement Job. (TM Forum TMF628 Performance 4.0.0, Swagger definition MeasurementCollectionJob; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:MeasurementCollectionJob:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'MeasurementCollectionJob'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:MeasurementCollectionJob:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/id](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/href](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/href)
- `consumingApplicationId[string]`: The identifier of the application that consumes performance indicators. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/consumingApplicationId](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/consumingApplicationId)
- `creationTime[date-time]`: The measurement job creation time. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/creationTime](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/creationTime)
- `jobId[string]`: The ID of the management job. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/jobId](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/jobId)
- `jobPriority[integer]`: The priority of the management job. The way the management application will use the JobPriority to schedule job execution is application specific and outside the scope. Integer, limited to a range of 1 to 10. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/jobPriority](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/jobPriority)
- `lastModifiedTime[date-time]`: The last time that a measurement job was modified. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/lastModifiedTime](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/lastModifiedTime)
- `outputFormat[string]`: . Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/outputFormat.](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/outputFormat.)
- `producingApplicationId[string]`: The identifier of the application that produces performance indicators. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/producingApplicationId](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/producingApplicationId)
- `adminState[string]`: This is enumeration for Administrative state. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/adminState](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/adminState)
- `executionState[string]`: Possible values for the state of the execution. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/executionState](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/executionState)
- `fileTransferData[array]`: . Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/fileTransferData.](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/fileTransferData.)
- `granularity[string]`: Sampling rate of the collection or production of performance indicators. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/granularity](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/granularity)
- `monitoredClassCriteria[object]`: Specifies a monitored object class (a string) in conjunction with a filter object. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/monitoredClassCriteria](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/monitoredClassCriteria)
  - `monitoredObjectClass[string]`: A monitored object class for specifying the set of instances that are referenced by a PM query.
  - `objectInstanceFilter[string]`: A filter that can be used in conjunction with the monitored object class for specifying the set of instances that are referenced by a PM query.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
- `monitoredInstancesCriteria[object]`: List of monitored instances. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/monitoredInstancesCriteria](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/monitoredInstancesCriteria)
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
- `performanceIndicatorGroupSpecification[array]`: . Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/performanceIndicatorGroupSpecification.](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/performanceIndicatorGroupSpecification.)
- `performanceIndicatorSpecification[array]`: A product to be created defined by value or existing defined by reference. The polymorphic attributes @type, @schemaLocation & @referredType are related to the product entity and not the RelatedProductRefOrValue class itself. In TMF this is an array of PerformanceIndicatorSpecificationRefOrValue objects; here the NGSI-LD ids of the referenced PerformanceIndicatorSpecification entities (urn:ngsi-ld:PerformanceIndicatorSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/performanceIndicatorSpecification](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/performanceIndicatorSpecification)
- `reportingPeriod[string]`: Possible values for the reporting period. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/reportingPeriod](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/reportingPeriod)
- `scheduleDefinition[object]`: The schedule definition for running jobs. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/scheduleDefinition](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/scheduleDefinition)
  - `recurringFrequency[string]`: A recurring frequency to run a job within day that is included in schedule definition, for example: every 5 minutes, 15 minute, 30 minutes, 1 hour
  - `scheduleDefinitionEndTime[date-time]`: The Endtime of the Schedule Definition. If the attribute is empty the Schedule run forever, not having a time constraint.
  - `scheduleDefinitionHourRange[string]`: A list of time ranges within a specific day that the schedule will be active on, for example 08:00-12:00, 16:00-19:00.
  - `scheduleDefinitionStartTime[date-time]`: The Start time of the Schedule Definition
  - `MonthlyScheduleDayOfWeekDefinition[object]`
  - `WeeklyScheduledDefinition[array]`: The weekly schedule is used to define a schedule that is based on the days of the week, e.g. a schedule that will be active only on Monday and Tuesday.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
- `trackingRecord[array]`: Tracking records allow the tracking of modifications on the problem. The tracking records should not be embedded in the problem to allow retrieving the problem without the tracking records. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/trackingRecord](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/trackingRecord)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/@baseType](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/@schemaLocation](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'MeasurementCollectionJob' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/@type](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `fileTransferData`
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
MeasurementCollectionJob:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:MeasurementCollectionJob:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - MeasurementCollectionJob
      description: NGSI-LD Entity type. It must be equal to 'MeasurementCollectionJob'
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
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:MeasurementCollectionJob:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/href
    consumingApplicationId:
      type: string
      description: The identifier of the application that consumes performance indicators.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/consumingApplicationId
    creationTime:
      type: string
      format: date-time
      description: The measurement job creation time.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/creationTime
    jobId:
      type: string
      description: The ID of the management job.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/jobId
    jobPriority:
      default: 5
      type: integer
      description: The priority of the management job. The way the management application will use the JobPriority to schedule job execution is application specific and outside the scope. Integer, limited to a range of 1 to 10.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/jobPriority
    lastModifiedTime:
      type: string
      format: date-time
      description: The last time that a measurement job was modified.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/lastModifiedTime
    outputFormat:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/outputFormat.
    producingApplicationId:
      type: string
      description: The identifier of the application that produces performance indicators.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/producingApplicationId
    adminState:
      type: string
      enum:
      - locked
      - unlocked
      description: This is enumeration for Administrative state
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/adminState
    executionState:
      type: string
      enum:
      - acknowledged
      - rejected
      - pending
      - inProgress
      - cancelled
      - completed
      - failed
      description: Possible values for the state of the execution
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/executionState
    fileTransferData:
      type: array
      items:
        type: object
        properties:
          fileFormat:
            type: string
          fileLocation:
            type: string
            format: uri
          transportProtocol:
            type: string
          compressionType:
            type: object
            description: File compression type.
            properties:
              compressionEnumType:
                type: string
                description: Enumeration of supported compressions. All extensions allowed.
                enum:
                - no_compression
                - gzip
                - vendor_ext
                - minor_ext
          packingType:
            type: object
            description: Specify if the output file(s) are to be packed.
            properties:
              packingEnumType:
                type: string
                description: Enumeration of supported packing/packaging. All extensions allowed.
                enum:
                - NO_PACKING
                - GZIP
                - TAR
                - VENDOR_EXT
                - MINOR_EXT
          retentionPeriod:
            type: object
            description: A time interval in a given unit of time
            properties:
              amount:
                type: integer
                description: Time interval (number of seconds, minutes, hours, etc.)
              units:
                type: string
                description: Unit of time (seconds, minutes, hours, etc.)
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
      minItems: 1
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/fileTransferData.
    granularity:
      type: string
      enum:
      - g_1mn
      - g_5mn
      - g_15mn
      - g_30mn
      - g_1h
      - g_24h
      - g_1m
      - g_1y
      - na
      description: Sampling rate of the collection or production of performance indicators.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/granularity
    monitoredClassCriteria:
      type: object
      description: Specifies a monitored object class (a string) in conjunction with a filter object.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/monitoredClassCriteria
      properties:
        monitoredObjectClass:
          type: string
          description: A monitored object class for specifying the set of instances that are referenced by a PM query.
        objectInstanceFilter:
          type: string
          description: A filter that can be used in conjunction with the monitored object class for specifying the set of instances that are referenced by a PM query.
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          type: string
          description: When sub-classing, this defines the sub-class Extensible name
    monitoredInstancesCriteria:
      type: object
      description: List of monitored instances
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/monitoredInstancesCriteria
      properties:
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          type: string
          description: When sub-classing, this defines the sub-class Extensible name
    performanceIndicatorGroupSpecification:
      type: array
      items:
        type: object
        required:
        - name
        - performanceIndicatorSpecification
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          name:
            type: string
            description: Name of Group specification
          performanceIndicatorSpecification:
            type: array
            items:
              type: object
              description: 'PerformanceIndicatorSpecification reference: A PerformanceIndicatorSpecification is a detailed description of a tangible or intangible object made available externally in the form of a PerformanceIndicatorSpecification to customers or other parties playing a party role.'
              properties:
                id:
                  type: string
                  description: unique identifier
                href:
                  type: string
                  format: uri
                  description: Hyperlink reference
                name:
                  type: string
                  description: Name of the related entity.
                version:
                  type: string
                  description: Version of the performance indicator specification
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class Extensible name
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
              required:
              - id
            minItems: 1
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/performanceIndicatorGroupSpecification.
    performanceIndicatorSpecification:
      type: array
      items:
        type: string
        format: uri
      description: A product to be created defined by value or existing defined by reference. The polymorphic attributes @type, @schemaLocation & @referredType are related to the product entity and not the RelatedProductRefOrValue class itself. In TMF this is an array of PerformanceIndicatorSpecificationRefOrValue objects; here the NGSI-LD ids of the referenced PerformanceIndicatorSpecification entities (urn:ngsi-ld:PerformanceIndicatorSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/performanceIndicatorSpecification
    reportingPeriod:
      type: string
      enum:
      - r_1mn
      - r_5mn
      - r_15mn
      - r_30mn
      - r_1h
      - r_24h
      - na
      description: Possible values for the reporting period
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/reportingPeriod
    scheduleDefinition:
      type: object
      description: The schedule definition for running jobs.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/scheduleDefinition
      properties:
        recurringFrequency:
          type: string
          description: 'A recurring frequency to run a job within day that is included in schedule definition, for example: every 5 minutes, 15 minute, 30 minutes, 1 hour'
        scheduleDefinitionEndTime:
          type: string
          format: date-time
          description: The Endtime of the Schedule Definition. If the attribute is empty the Schedule run forever, not having a time constraint.
        scheduleDefinitionHourRange:
          type: string
          description: A list of time ranges within a specific day that the schedule will be active on, for example 08:00-12:00, 16:00-19:00.
        scheduleDefinitionStartTime:
          type: string
          format: date-time
          description: The Start time of the Schedule Definition
        MonthlyScheduleDayOfWeekDefinition:
          type: object
          properties:
            recurringDaySequence:
              type: string
            dayOfMonthRecurrence:
              type: array
              items:
                type: object
                properties:
                  dates:
                    type: string
                    format: date-time
                  '@baseType':
                    type: string
                    description: When sub-classing, this defines the super-class
                  '@schemaLocation':
                    type: string
                    format: uri
                    description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  '@type':
                    type: string
                    description: When sub-classing, this defines the sub-class Extensible name
            '@baseType':
              type: string
              description: When sub-classing, this defines the super-class
            '@schemaLocation':
              type: string
              format: uri
              description: A URI to a JSON-Schema file that defines additional attributes and relationships
            '@type':
              type: string
              description: When sub-classing, this defines the sub-class Extensible name
        WeeklyScheduledDefinition:
          type: array
          items:
            type: object
            properties:
              dates:
                type: string
                format: date-time
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                format: uri
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class Extensible name
          description: The weekly schedule is used to define a schedule that is based on the days of the week, e.g. a schedule that will be active only on Monday and Tuesday.
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          type: string
          description: When sub-classing, this defines the sub-class Extensible name
    trackingRecord:
      type: array
      items:
        type: object
        description: Tracking records allow the tracking of modifications on the problem. The tracking records should not be embedded in the problem to allow retrieving the problem without the tracking records
        properties:
          id:
            type: string
            description: Identifier of the TrackingRecord
          description:
            examples:
            - - acknowledge
              - clear
            type: string
            description: 'Describes the action being done, such as: ack, clear'
          systemId:
            type: string
            description: Describes the system Id from which the action was done
          time:
            type: string
            format: date-time
            description: Describes the time at which the action was done
          user:
            type: string
            description: Describes the user doing the action
          characteristic:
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
                      href:
                        type: string
                        format: uri
                        description: Hyperlink reference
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
                        description: When sub-classing, this defines the sub-class Extensible name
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
                  description: When sub-classing, this defines the sub-class Extensible name
            description: A generic list of any type of elements. Used for vendor Extensions or loose element encapsulation from other namespaces
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
      description: Tracking records allow the tracking of modifications on the problem. The tracking records should not be embedded in the problem to allow retrieving the problem without the tracking records
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/trackingRecord
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''MeasurementCollectionJob'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/MeasurementCollectionJob/properties/@type
  type: object
  description: Used to control the periodic collection of performance indicators, implemented as a sub-entity of the PM Measurement Job. (TM Forum TMF628 Performance 4.0.0, Swagger definition MeasurementCollectionJob; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - fileTransferData
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/MeasurementCollectionJob/schema.json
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

#### MeasurementCollectionJob NGSI-v2 key-values Example

Here is an example of a MeasurementCollectionJob in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MeasurementCollectionJob:1a0fe68f-0000-4000-8000-c5ec8c196dcd",
  "type": "MeasurementCollectionJob",
  "tmfId": "1a0fe68f-0000-4000-8000-c5ec8c196dcd",
  "tmfType": "MeasurementCollectionJob",
  "consumingApplicationId": "example consumingApplicationId",
  "creationTime": "2026-01-15T10:00:00Z",
  "jobId": "example jobId",
  "jobPriority": 1,
  "lastModifiedTime": "2026-01-15T10:00:00Z",
  "outputFormat": "example outputFormat",
  "producingApplicationId": "example producingApplicationId",
  "adminState": "locked",
  "executionState": "acknowledged",
  "fileTransferData": [
    {
      "@type": "FileTransferData"
    }
  ],
  "granularity": "g_1mn",
  "performanceIndicatorSpecification": [
    "urn:ngsi-ld:PerformanceIndicatorSpecification:f3581d98-0000-4000-8000-d841180e0d8b"
  ],
  "reportingPeriod": "r_1mn",
  "source": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for MeasurementCollectionJob); values are placeholders, not real data."
}
```

</details>

#### MeasurementCollectionJob NGSI-v2 normalized Example

Here is an example of a MeasurementCollectionJob in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MeasurementCollectionJob:1a0fe68f-0000-4000-8000-c5ec8c196dcd",
  "type": "MeasurementCollectionJob",
  "tmfId": {
    "type": "Text",
    "value": "1a0fe68f-0000-4000-8000-c5ec8c196dcd"
  },
  "tmfType": {
    "type": "Text",
    "value": "MeasurementCollectionJob"
  },
  "consumingApplicationId": {
    "type": "Text",
    "value": "example consumingApplicationId"
  },
  "creationTime": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "jobId": {
    "type": "Text",
    "value": "example jobId"
  },
  "jobPriority": {
    "type": "Number",
    "value": 1
  },
  "lastModifiedTime": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "outputFormat": {
    "type": "Text",
    "value": "example outputFormat"
  },
  "producingApplicationId": {
    "type": "Text",
    "value": "example producingApplicationId"
  },
  "adminState": {
    "type": "Text",
    "value": "locked"
  },
  "executionState": {
    "type": "Text",
    "value": "acknowledged"
  },
  "fileTransferData": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "FileTransferData"
      }
    ]
  },
  "granularity": {
    "type": "Text",
    "value": "g_1mn"
  },
  "performanceIndicatorSpecification": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PerformanceIndicatorSpecification:f3581d98-0000-4000-8000-d841180e0d8b"
    ]
  },
  "reportingPeriod": {
    "type": "Text",
    "value": "r_1mn"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for MeasurementCollectionJob); values are placeholders, not real data."
  }
}
```

</details>

#### MeasurementCollectionJob NGSI-LD key-values Example

Here is an example of a MeasurementCollectionJob in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MeasurementCollectionJob:1a0fe68f-0000-4000-8000-c5ec8c196dcd",
  "type": "MeasurementCollectionJob",
  "tmfId": "1a0fe68f-0000-4000-8000-c5ec8c196dcd",
  "tmfType": "MeasurementCollectionJob",
  "consumingApplicationId": "example consumingApplicationId",
  "creationTime": "2026-01-15T10:00:00Z",
  "jobId": "example jobId",
  "jobPriority": 1,
  "lastModifiedTime": "2026-01-15T10:00:00Z",
  "outputFormat": "example outputFormat",
  "producingApplicationId": "example producingApplicationId",
  "adminState": "locked",
  "executionState": "acknowledged",
  "fileTransferData": [
    {
      "@type": "FileTransferData"
    }
  ],
  "granularity": "g_1mn",
  "performanceIndicatorSpecification": [
    "urn:ngsi-ld:PerformanceIndicatorSpecification:f3581d98-0000-4000-8000-d841180e0d8b"
  ],
  "reportingPeriod": "r_1mn",
  "source": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for MeasurementCollectionJob); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/MeasurementCollectionJob/context.jsonld"
  ]
}
```

</details>

#### MeasurementCollectionJob NGSI-LD normalized Example

Here is an example of a MeasurementCollectionJob in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MeasurementCollectionJob:1a0fe68f-0000-4000-8000-c5ec8c196dcd",
  "type": "MeasurementCollectionJob",
  "tmfId": {
    "type": "Property",
    "value": "1a0fe68f-0000-4000-8000-c5ec8c196dcd"
  },
  "tmfType": {
    "type": "Property",
    "value": "MeasurementCollectionJob"
  },
  "consumingApplicationId": {
    "type": "Property",
    "value": "example consumingApplicationId"
  },
  "creationTime": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "jobId": {
    "type": "Property",
    "value": "example jobId"
  },
  "jobPriority": {
    "type": "Property",
    "value": 1
  },
  "lastModifiedTime": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "outputFormat": {
    "type": "Property",
    "value": "example outputFormat"
  },
  "producingApplicationId": {
    "type": "Property",
    "value": "example producingApplicationId"
  },
  "adminState": {
    "type": "Property",
    "value": "locked"
  },
  "executionState": {
    "type": "Property",
    "value": "acknowledged"
  },
  "fileTransferData": {
    "type": "Property",
    "value": [
      {
        "@type": "FileTransferData"
      }
    ]
  },
  "granularity": {
    "type": "Property",
    "value": "g_1mn"
  },
  "performanceIndicatorSpecification": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PerformanceIndicatorSpecification:f3581d98-0000-4000-8000-d841180e0d8b"
    ]
  },
  "reportingPeriod": {
    "type": "Property",
    "value": "r_1mn"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for MeasurementCollectionJob); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/MeasurementCollectionJob/context.jsonld"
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

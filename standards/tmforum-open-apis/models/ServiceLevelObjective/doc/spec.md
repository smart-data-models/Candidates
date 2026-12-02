<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ServiceLevelObjective
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Service level objectives are defined in terms of parameters and metrics, thresholds, and tolerances associated with the parameters. (TM Forum TMF657 Service Quality Management 4.0.0, Swagger definition ServiceLevelObjective; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ServiceLevelObjective:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ServiceLevelObjective'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceLevelObjective:&lt;tmfId&gt;. The identifier of a service level objectives. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/id](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/id)
- `href[string]`: The hyperlink to access a service level objective. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/href](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/href)
- `conformanceComparator[string]`: An operator that specifies whether a Service Level Objective is violated above or below the conformanceTarget. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/conformanceComparator](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/conformanceComparator)
- `conformanceTarget[string]`: A value used to determine if Service Level Objective is met. The data type should be adjusted case by case. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/conformanceTarget](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/conformanceTarget)
- `graceTimes[string]`: The number of times an objective can remain un-updated without a violation of a Service Level Agreement in reference to a measurement period and/or Service Level Agreement reporting period. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/graceTimes](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/graceTimes)
- `name[string]`: The name of the service level objectives. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/name](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/name)
- `thresholdTarget[string]`: A value that used to specify when a warning should be used that indicates an objective is danger of not being met. Notice, the data type should be adjusted case by case. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/thresholdTarget](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/thresholdTarget)
- `toleranceTarget[string]`: A value that specifies the allowable variation of a conformance Target. The data type should be adjusted case by case. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/toleranceTarget](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/toleranceTarget)
- `conformancePeriod[object]`: An interval of time during which the Conformance Target must be measured. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/conformancePeriod](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/conformancePeriod)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
- `serviceLevelObjectiveConsequence[array]`: A list of consequences for this objective. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/serviceLevelObjectiveConsequence](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/serviceLevelObjectiveConsequence)
- `serviceLevelObjectiveParameter[object]`: A parameter for this objective. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/serviceLevelObjectiveParameter](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/serviceLevelObjectiveParameter)
  - `name[string]`: The name of the parameter
  - `parameterType[string]`: Types of Service Level Specification parameters are KQI or KPI
  - `serviceParmCategory[string]`: A string that specifies whether the Service Level Specification Parameter is technology specific, service specific, or technology/service independent
  - `serviceParmPerspective[string]`: A string that specifies whether the Service Level Specification Parameter represents a single user instance parameter or a parameter that represents an aggregation
  - `transformationAlgorithmOfKQI[string]`: The description of a logical step-by-step procedure used to calculate the value of a KQI
  - `relatedEntity[array]`: A list of entities related to this parameter
  - `validFor[object]`: A valid duration of a thing
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `tolerancePeriod[object]`: A value that specifies the allowable time variation of a conformance. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/tolerancePeriod](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/tolerancePeriod)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
- `validFor[object]`: A valid duration of a thing. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/validFor](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/@baseType](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/@schemaLocation](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ServiceLevelObjective' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/@type](https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/@type)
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
ServiceLevelObjective:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ServiceLevelObjective:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ServiceLevelObjective
      description: NGSI-LD Entity type. It must be equal to 'ServiceLevelObjective'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceLevelObjective:<tmfId>. The identifier of a service level objectives.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/id
    href:
      type: string
      description: The hyperlink to access a service level objective.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/href
    conformanceComparator:
      type: string
      description: An operator that specifies whether a Service Level Objective is violated above or below the conformanceTarget.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/conformanceComparator
    conformanceTarget:
      type: string
      description: A value used to determine if Service Level Objective is met. The data type should be adjusted case by case.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/conformanceTarget
    graceTimes:
      type: string
      description: The number of times an objective can remain un-updated without a violation of a Service Level Agreement in reference to a measurement period and/or Service Level Agreement reporting period.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/graceTimes
    name:
      type: string
      description: The name of the service level objectives.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/name
    thresholdTarget:
      type: string
      description: A value that used to specify when a warning should be used that indicates an objective is danger of not being met. Notice, the data type should be adjusted case by case.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/thresholdTarget
    toleranceTarget:
      type: string
      description: A value that specifies the allowable variation of a conformance Target. The data type should be adjusted case by case.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/toleranceTarget
    conformancePeriod:
      type: object
      description: An interval of time during which the Conformance Target must be measured.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/conformancePeriod
      properties:
        endDateTime:
          examples:
          - '1985-04-12T23:20:50.52Z'
          type: string
          format: date-time
          description: End of the time period, using IETC-RFC-3339 format
        startDateTime:
          examples:
          - '1985-04-12T23:20:50.52Z'
          type: string
          format: date-time
          description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
    serviceLevelObjectiveConsequence:
      type: array
      items:
        type: object
        description: Some consequences for the provider of the Service are resulted when the service level objective does not meet.
        properties:
          prescribedAction:
            type: string
            description: Recommended remedy for a violated Service Level Objective. This could be a hyperlink to the recommended action.
          validFor:
            type: object
            description: A valid duration of a thing.
            properties:
              endDateTime:
                examples:
                - '1985-04-12T23:20:50.52Z'
                type: string
                format: date-time
                description: End of the time period, using IETC-RFC-3339 format
              startDateTime:
                examples:
                - '1985-04-12T23:20:50.52Z'
                type: string
                format: date-time
                description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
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
      description: A list of consequences for this objective.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/serviceLevelObjectiveConsequence
    serviceLevelObjectiveParameter:
      type: object
      description: A parameter for this objective
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/serviceLevelObjectiveParameter
      properties:
        name:
          type: string
          description: The name of the parameter
        parameterType:
          type: string
          description: Types of Service Level Specification parameters are KQI or KPI
        serviceParmCategory:
          type: string
          description: A string that specifies whether the Service Level Specification Parameter is technology specific, service specific, or technology/service independent
        serviceParmPerspective:
          type: string
          description: A string that specifies whether the Service Level Specification Parameter represents a single user instance parameter or a parameter that represents an aggregation
        transformationAlgorithmOfKQI:
          type: string
          description: The description of a logical step-by-step procedure used to calculate the value of a KQI
        relatedEntity:
          type: array
          items:
            type: object
            description: A reference to an entity, where the type of the entity is not known in advance.
            required:
            - '@referredType'
            - id
            - role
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
                description: The role of an entity.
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
          description: A list of entities related to this parameter
        validFor:
          type: object
          description: A valid duration of a thing
          properties:
            endDateTime:
              examples:
              - '1985-04-12T23:20:50.52Z'
              type: string
              format: date-time
              description: End of the time period, using IETC-RFC-3339 format
            startDateTime:
              examples:
              - '1985-04-12T23:20:50.52Z'
              type: string
              format: date-time
              description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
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
    tolerancePeriod:
      type: object
      description: A value that specifies the allowable time variation of a conformance
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/tolerancePeriod
      properties:
        endDateTime:
          examples:
          - '1985-04-12T23:20:50.52Z'
          type: string
          format: date-time
          description: End of the time period, using IETC-RFC-3339 format
        startDateTime:
          examples:
          - '1985-04-12T23:20:50.52Z'
          type: string
          format: date-time
          description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
    validFor:
      type: object
      description: A valid duration of a thing.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/validFor
      properties:
        endDateTime:
          examples:
          - '1985-04-12T23:20:50.52Z'
          type: string
          format: date-time
          description: End of the time period, using IETC-RFC-3339 format
        startDateTime:
          examples:
          - '1985-04-12T23:20:50.52Z'
          type: string
          format: date-time
          description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ServiceLevelObjective'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF657_ServiceQualityManagement/blob/v4.0.0/TMF657-ServiceQualityManagement-v4.0.0.swagger.json#/definitions/ServiceLevelObjective/properties/@type
  type: object
  description: Service level objectives are defined in terms of parameters and metrics, thresholds, and tolerances associated with the parameters. (TM Forum TMF657 Service Quality Management 4.0.0, Swagger definition ServiceLevelObjective; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceLevelObjective/schema.json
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

#### ServiceLevelObjective NGSI-v2 key-values Example

Here is an example of a ServiceLevelObjective in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceLevelObjective:bde2882c-0000-4000-8000-f7b52e0d5a64",
  "type": "ServiceLevelObjective",
  "tmfId": "bde2882c-0000-4000-8000-f7b52e0d5a64",
  "tmfType": "ServiceLevelObjective",
  "conformanceComparator": "example conformanceComparator",
  "conformanceTarget": "example conformanceTarget",
  "graceTimes": "example graceTimes",
  "name": "Example ServiceLevelObjective",
  "thresholdTarget": "example thresholdTarget",
  "toleranceTarget": "example toleranceTarget",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF657 Service Quality Management 4.0.0 Swagger schema (the specification has no example payload for ServiceLevelObjective); values are placeholders, not real data."
}
```

</details>

#### ServiceLevelObjective NGSI-v2 normalized Example

Here is an example of a ServiceLevelObjective in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceLevelObjective:bde2882c-0000-4000-8000-f7b52e0d5a64",
  "type": "ServiceLevelObjective",
  "tmfId": {
    "type": "Text",
    "value": "bde2882c-0000-4000-8000-f7b52e0d5a64"
  },
  "tmfType": {
    "type": "Text",
    "value": "ServiceLevelObjective"
  },
  "conformanceComparator": {
    "type": "Text",
    "value": "example conformanceComparator"
  },
  "conformanceTarget": {
    "type": "Text",
    "value": "example conformanceTarget"
  },
  "graceTimes": {
    "type": "Text",
    "value": "example graceTimes"
  },
  "name": {
    "type": "Text",
    "value": "Example ServiceLevelObjective"
  },
  "thresholdTarget": {
    "type": "Text",
    "value": "example thresholdTarget"
  },
  "toleranceTarget": {
    "type": "Text",
    "value": "example toleranceTarget"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF657 Service Quality Management 4.0.0 Swagger schema (the specification has no example payload for ServiceLevelObjective); values are placeholders, not real data."
  }
}
```

</details>

#### ServiceLevelObjective NGSI-LD key-values Example

Here is an example of a ServiceLevelObjective in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceLevelObjective:bde2882c-0000-4000-8000-f7b52e0d5a64",
  "type": "ServiceLevelObjective",
  "tmfId": "bde2882c-0000-4000-8000-f7b52e0d5a64",
  "tmfType": "ServiceLevelObjective",
  "conformanceComparator": "example conformanceComparator",
  "conformanceTarget": "example conformanceTarget",
  "graceTimes": "example graceTimes",
  "name": "Example ServiceLevelObjective",
  "thresholdTarget": "example thresholdTarget",
  "toleranceTarget": "example toleranceTarget",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF657 Service Quality Management 4.0.0 Swagger schema (the specification has no example payload for ServiceLevelObjective); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceLevelObjective/context.jsonld"
  ]
}
```

</details>

#### ServiceLevelObjective NGSI-LD normalized Example

Here is an example of a ServiceLevelObjective in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceLevelObjective:bde2882c-0000-4000-8000-f7b52e0d5a64",
  "type": "ServiceLevelObjective",
  "tmfId": {
    "type": "Property",
    "value": "bde2882c-0000-4000-8000-f7b52e0d5a64"
  },
  "tmfType": {
    "type": "Property",
    "value": "ServiceLevelObjective"
  },
  "conformanceComparator": {
    "type": "Property",
    "value": "example conformanceComparator"
  },
  "conformanceTarget": {
    "type": "Property",
    "value": "example conformanceTarget"
  },
  "graceTimes": {
    "type": "Property",
    "value": "example graceTimes"
  },
  "name": {
    "type": "Property",
    "value": "Example ServiceLevelObjective"
  },
  "thresholdTarget": {
    "type": "Property",
    "value": "example thresholdTarget"
  },
  "toleranceTarget": {
    "type": "Property",
    "value": "example toleranceTarget"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF657 Service Quality Management 4.0.0 Swagger schema (the specification has no example payload for ServiceLevelObjective); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceLevelObjective/context.jsonld"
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

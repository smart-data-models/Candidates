<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ThresholdRule
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **ThresholdRule A base entity for concrete definition of thresholds. This datatype is abstract (TM Forum TMF649 Performance Thresholding 5.0.0, OpenAPI component ThresholdRule; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ThresholdRule:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ThresholdRule'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ThresholdRule' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ThresholdRule:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `measurement[*]`: PerformanceMeasurement reference: A PerformanceMeasurement is the observed value(s) of some PerformanceIndicatorSpecification. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/measurement](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/measurement)
- `consequence[array]`: A threshold crossing or a threshold ceased to be crossing results in a Performance consequence. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/consequence](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/consequence)
- `perfAlarmSpecThresholdCrossingDescription[string]`: Defines the specification for threshold crossing alarms, including severity, type, probable cause, and additional context used when generating alarms. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/perfAlarmSpecThresholdCrossingDescription](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/perfAlarmSpecThresholdCrossingDescription)
- `performanceAlarmSpecification[object]`: The specification of how to populate the alarm fields when generating a threshold crossing alarm. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/performanceAlarmSpecification](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/performanceAlarmSpecification)
  - `perfAlarmSpecAdditionalText[string]`: A value for the AdditionalText attribute as part of a threshold crossing alarm definition.
  - `perfAlarmSpecAlarmType[string]`: A value for the AlarmType attribute as part of a threshold crossing alarm definition.
  - `perfAlarmSpecSeverity[string]`: A value for the Severity attribute as part of a threshold crossing alarm definition. Examples are CRITICAL,MAJOR,MINOR,WARNING,INTERMEDIATE
  - `perfAlarmSpecSpecificProblem[string]`: A value for the SpecificProblem attribute as part of a threshold crossing alarm definition
  - `perfAlarmProbableCause[string]`: A value for the ProbableCause attribute as part of a threshold crossing alarm definition.
- `condition[string]`: A concrete threshold may have two possible values: 'Raise' - a threshold was crossed or 'Clear' - a threshold ceased crossing. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/condition](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/condition)
- `name[string]`: A word, term, or phrase by which a Performance threshold rule is known and distinguished from other threshold rules. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/name](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/name)
- `severity[string]`: A threshold can be generated in different severity levels. A crossing for each level may require a different condition and possibly trigger a different consequence. The supported severity levels are equivalent to the possible severity level of alarms. Examples are CRITICAL,MAJOR,MINOR,WARNING,INTERMEDIATE. Model: [https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/severity](https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/severity)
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
ThresholdRule:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ThresholdRule:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ThresholdRule
      description: NGSI-LD Entity type. It must be equal to 'ThresholdRule'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ThresholdRule'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ThresholdRule:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    measurement:
      allOf:
      - allOf:
        - '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
        - href:
            type: string
            description: Hyperlink reference
          id:
            type: string
            description: unique identifier
        - id:
            type: string
            description: The identifier of the referred entity.
          href:
            type: string
            description: The URI of the referred entity.
          name:
            type: string
            description: Name of the referred entity.
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      - version:
          type: string
          description: Version of the PerformanceMeasurement
      description: 'PerformanceMeasurement reference: A PerformanceMeasurement is the observed value(s) of some PerformanceIndicatorSpecification.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/measurement
    consequence:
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
        - description:
            type: string
            description: A description of a Consequence
          name:
            type: string
            description: A word, term, or phrase by which a Consequence is known and distinguished from other measurements
          prescribedAction:
            type: string
            description: The suggested action
      description: A threshold crossing or a threshold ceased to be crossing results in a Performance consequence.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/consequence
    perfAlarmSpecThresholdCrossingDescription:
      type: string
      description: Defines the specification for threshold crossing alarms, including severity, type, probable cause, and additional context used when generating alarms.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/perfAlarmSpecThresholdCrossingDescription
    performanceAlarmSpecification:
      type: object
      description: The specification of how to populate the alarm fields when generating a threshold crossing alarm
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/performanceAlarmSpecification
      properties:
        perfAlarmSpecAdditionalText:
          type: string
          description: A value for the AdditionalText attribute as part of a threshold crossing alarm definition.
        perfAlarmSpecAlarmType:
          type: string
          description: A value for the AlarmType attribute as part of a threshold crossing alarm definition.
        perfAlarmSpecSeverity:
          type: string
          description: A value for the Severity attribute as part of a threshold crossing alarm definition. Examples are CRITICAL,MAJOR,MINOR,WARNING,INTERMEDIATE
        perfAlarmSpecSpecificProblem:
          type: string
          description: A value for the SpecificProblem attribute as part of a threshold crossing alarm definition
        perfAlarmProbableCause:
          type: string
          description: A value for the ProbableCause attribute as part of a threshold crossing alarm definition.
    condition:
      type: string
      description: 'A concrete threshold may have two possible values: ''Raise'' - a threshold was crossed or ''Clear'' - a threshold ceased crossing'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/condition
    name:
      type: string
      description: A word, term, or phrase by which a Performance threshold rule is known and distinguished from other threshold rules
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/name
    severity:
      type: string
      description: A threshold can be generated in different severity levels. A crossing for each level may require a different condition and possibly trigger a different consequence. The supported severity levels are equivalent to the possible severity level of alarms. Examples are CRITICAL,MAJOR,MINOR,WARNING,INTERMEDIATE
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF649_PerformanceThresholding/blob/v5.0.0/TMF649-Performance_Thresholding-v5.0.0.oas.yaml#/components/schemas/ThresholdRule/properties/severity
  type: object
  description: ThresholdRule A base entity for concrete definition of thresholds. This datatype is abstract (TM Forum TMF649 Performance Thresholding 5.0.0, OpenAPI component ThresholdRule; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ThresholdRule/schema.json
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

#### ThresholdRule NGSI-v2 key-values Example

Here is an example of a ThresholdRule in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ThresholdRule:f3a34f89-0046-thr-01",
  "type": "ThresholdRule",
  "tmfType": "SimpleThresholdRule",
  "tmfBaseType": "ThresholdRule",
  "tmfId": "f3a34f89-0046-thr-01",
  "measurement": {
    "@type": "PerformanceMeasurementRef",
    "@schemaLocation": "/schema-registry/v5/PerformanceMeasurementRef.yaml",
    "href": "tmf-api/performanceManagement/v5/performanceMeasurement/f3a34f89-0046-msr-01",
    "id": "f3a34f89-0046-msr-01",
    "@referredType": "PerformanceMeasurement"
  },
  "consequence": [
    {
      "@type": "Consequence",
      "@baseType": "Consequence",
      "@schemaLocation": "/schema-registry/v5/Consequence.yaml",
      "description": "Raises a major severity alarm when packet drop rate exceeds the defined threshold of 283 packets per second",
      "name": "Alarm Consequence",
      "prescribedAction": "CreateAlarm"
    }
  ],
  "perfAlarmSpecThresholdCrossingDescription": "Packet drop rate threshold violation detected - dropped packets per second exceeded acceptable limit",
  "performanceAlarmSpecification": {
    "perfAlarmSpecAdditionalText": "The packet drop rate has exceeded the defined performance threshold, indicating potential congestion or network instability. This condition may lead to degraded application performance or increased latency if not resolved promptly.",
    "perfAlarmSpecAlarmType": "PERFORMANCE_DEGRADATION",
    "perfAlarmSpecSeverity": "MAJOR",
    "perfAlarmSpecSpecificProblem": "Packet drop rate exceeded",
    "perfAlarmProbableCause": "Threshold Crossed"
  },
  "condition": "Raise",
  "name": "DropPacketsHighRule",
  "severity": "MAJOR",
  "source": "Adapted from the example payload 'ThresholdRuleGet200ApplicationJson_response' of the TMF649 Performance Thresholding 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ThresholdRule NGSI-v2 normalized Example

Here is an example of a ThresholdRule in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ThresholdRule:f3a34f89-0046-thr-01",
  "type": "ThresholdRule",
  "tmfType": {
    "type": "Text",
    "value": "SimpleThresholdRule"
  },
  "tmfBaseType": {
    "type": "Text",
    "value": "ThresholdRule"
  },
  "tmfId": {
    "type": "Text",
    "value": "f3a34f89-0046-thr-01"
  },
  "measurement": {
    "type": "StructuredValue",
    "value": {
      "@type": "PerformanceMeasurementRef",
      "@schemaLocation": "/schema-registry/v5/PerformanceMeasurementRef.yaml",
      "href": "tmf-api/performanceManagement/v5/performanceMeasurement/f3a34f89-0046-msr-01",
      "id": "f3a34f89-0046-msr-01",
      "@referredType": "PerformanceMeasurement"
    }
  },
  "consequence": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Consequence",
        "@baseType": "Consequence",
        "@schemaLocation": "/schema-registry/v5/Consequence.yaml",
        "description": "Raises a major severity alarm when packet drop rate exceeds the defined threshold of 283 packets per second",
        "name": "Alarm Consequence",
        "prescribedAction": "CreateAlarm"
      }
    ]
  },
  "perfAlarmSpecThresholdCrossingDescription": {
    "type": "Text",
    "value": "Packet drop rate threshold violation detected - dropped packets per second exceeded acceptable limit"
  },
  "performanceAlarmSpecification": {
    "type": "StructuredValue",
    "value": {
      "perfAlarmSpecAdditionalText": "The packet drop rate has exceeded the defined performance threshold, indicating potential congestion or network instability. This condition may lead to degraded application performance or increased latency if not resolved promptly.",
      "perfAlarmSpecAlarmType": "PERFORMANCE_DEGRADATION",
      "perfAlarmSpecSeverity": "MAJOR",
      "perfAlarmSpecSpecificProblem": "Packet drop rate exceeded",
      "perfAlarmProbableCause": "Threshold Crossed"
    }
  },
  "condition": {
    "type": "Text",
    "value": "Raise"
  },
  "name": {
    "type": "Text",
    "value": "DropPacketsHighRule"
  },
  "severity": {
    "type": "Text",
    "value": "MAJOR"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'ThresholdRuleGet200ApplicationJson_response' of the TMF649 Performance Thresholding 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ThresholdRule NGSI-LD key-values Example

Here is an example of a ThresholdRule in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ThresholdRule:f3a34f89-0046-thr-01",
  "type": "ThresholdRule",
  "tmfType": "SimpleThresholdRule",
  "tmfBaseType": "ThresholdRule",
  "tmfId": "f3a34f89-0046-thr-01",
  "measurement": {
    "@type": "PerformanceMeasurementRef",
    "@schemaLocation": "/schema-registry/v5/PerformanceMeasurementRef.yaml",
    "href": "tmf-api/performanceManagement/v5/performanceMeasurement/f3a34f89-0046-msr-01",
    "id": "f3a34f89-0046-msr-01",
    "@referredType": "PerformanceMeasurement"
  },
  "consequence": [
    {
      "@type": "Consequence",
      "@baseType": "Consequence",
      "@schemaLocation": "/schema-registry/v5/Consequence.yaml",
      "description": "Raises a major severity alarm when packet drop rate exceeds the defined threshold of 283 packets per second",
      "name": "Alarm Consequence",
      "prescribedAction": "CreateAlarm"
    }
  ],
  "perfAlarmSpecThresholdCrossingDescription": "Packet drop rate threshold violation detected - dropped packets per second exceeded acceptable limit",
  "performanceAlarmSpecification": {
    "perfAlarmSpecAdditionalText": "The packet drop rate has exceeded the defined performance threshold, indicating potential congestion or network instability. This condition may lead to degraded application performance or increased latency if not resolved promptly.",
    "perfAlarmSpecAlarmType": "PERFORMANCE_DEGRADATION",
    "perfAlarmSpecSeverity": "MAJOR",
    "perfAlarmSpecSpecificProblem": "Packet drop rate exceeded",
    "perfAlarmProbableCause": "Threshold Crossed"
  },
  "condition": "Raise",
  "name": "DropPacketsHighRule",
  "severity": "MAJOR",
  "source": "Adapted from the example payload 'ThresholdRuleGet200ApplicationJson_response' of the TMF649 Performance Thresholding 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ThresholdRule/context.jsonld"
  ]
}
```

</details>

#### ThresholdRule NGSI-LD normalized Example

Here is an example of a ThresholdRule in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ThresholdRule:f3a34f89-0046-thr-01",
  "type": "ThresholdRule",
  "tmfType": {
    "type": "Property",
    "value": "SimpleThresholdRule"
  },
  "tmfBaseType": {
    "type": "Property",
    "value": "ThresholdRule"
  },
  "tmfId": {
    "type": "Property",
    "value": "f3a34f89-0046-thr-01"
  },
  "measurement": {
    "type": "Property",
    "value": {
      "@type": "PerformanceMeasurementRef",
      "@schemaLocation": "/schema-registry/v5/PerformanceMeasurementRef.yaml",
      "href": "tmf-api/performanceManagement/v5/performanceMeasurement/f3a34f89-0046-msr-01",
      "id": "f3a34f89-0046-msr-01",
      "@referredType": "PerformanceMeasurement"
    }
  },
  "consequence": {
    "type": "Property",
    "value": [
      {
        "@type": "Consequence",
        "@baseType": "Consequence",
        "@schemaLocation": "/schema-registry/v5/Consequence.yaml",
        "description": "Raises a major severity alarm when packet drop rate exceeds the defined threshold of 283 packets per second",
        "name": "Alarm Consequence",
        "prescribedAction": "CreateAlarm"
      }
    ]
  },
  "perfAlarmSpecThresholdCrossingDescription": {
    "type": "Property",
    "value": "Packet drop rate threshold violation detected - dropped packets per second exceeded acceptable limit"
  },
  "performanceAlarmSpecification": {
    "type": "Property",
    "value": {
      "perfAlarmSpecAdditionalText": "The packet drop rate has exceeded the defined performance threshold, indicating potential congestion or network instability. This condition may lead to degraded application performance or increased latency if not resolved promptly.",
      "perfAlarmSpecAlarmType": "PERFORMANCE_DEGRADATION",
      "perfAlarmSpecSeverity": "MAJOR",
      "perfAlarmSpecSpecificProblem": "Packet drop rate exceeded",
      "perfAlarmProbableCause": "Threshold Crossed"
    }
  },
  "condition": {
    "type": "Property",
    "value": "Raise"
  },
  "name": {
    "type": "Property",
    "value": "DropPacketsHighRule"
  },
  "severity": {
    "type": "Property",
    "value": "MAJOR"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'ThresholdRuleGet200ApplicationJson_response' of the TMF649 Performance Thresholding 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ThresholdRule/context.jsonld"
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

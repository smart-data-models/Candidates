<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PowerSequence
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/PowerSequence. A Power Sequence following S2 is a container containing one or more PowerSequenceElements among which the EMS can choose the Element with the best fit to the current energy demands. Subclass of Thing (http://www.w3.org/2002/07/owl#Thing, not itself translated in this candidate).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PowerSequence'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `belongsTo[uri]`: A relationship identifying the ownership of an entity. In particular, a slot belongs to a power sequence, a power sequence belongs to an alternative, an alternative belongs to a power profile, a power profile belongs to a device. Relationship to AlternativesGroup.
- `hasState[string]`: Controlled vocabulary (PowerSequenceState).
- `hasResumeCostEstimated[object]`: In a power sequence the additional costs for the resumption of a device to its normal operation (after a pause). Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.
  - `value[number]`: Numeric value.
  - `unitCode[string]`: Unit of measure code (UN/CEFACT common code where applicable).
- `hasResumeEnergyEstimated[object]`: In a power sequence the additional energy for the resumption of a device to its normal operation (after a pause). Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.
  - `value[number]`: Numeric value.
  - `unitCode[string]`: Unit of measure code (UN/CEFACT common code where applicable).
- `consistsOf[uri]`: Relationship to Slot.
- `hasIdentifier[string]`: A unique identifier for this power sequence.
- `sequenceRemoteControllable[boolean]`: Denotes whether a power sequence is modifiable (if value is TRUE) or not (if value is FALSE). Modifiability is required to configure power sequences and slots. It is also required to change a power sequence state.
- `activeRepetitionNumber[integer]`: Indicates the current repetition of the sequence of slots. SHALL be present if a power sequence can repeat its sequence of slots (i.e., if s4ee:repetitionTotal is present and has a value &gt; 1). Otherwise, it SHALL be absent.
- `activeSlotNumber[integer]`: Indicates the currently active slot number, if the power sequence state is set to 'running' or 'paused'. Otherwise it SHALL be omitted.
- `cheapest[boolean]`: Indicates whether a power sequence applies a configuration that minimises the user's energy bill (if set to TRUE). MAY be present. Absence of this element is equal to the presence with value FALSE.
- `greenest[boolean]`: Indicates whether a power sequence optimises the configuration towards the maximum availability of renewable energy (if set to TRUE). MAY be present. Absence of this element is equal to the presence with value FALSE.
- `isPausable[boolean]`: Specifies if the power sequence is pausable.
- `isStoppable[boolean]`: Specifies if the power sequence is stoppable.
- `maxCyclesPerDay[integer]`: States the maximum amount of starts a power sequence (of a device) allows per day.
- `repetitionsTotal[integer]`: Contains the total number of repetitions, if a power sequence repeats its sequence of slots. Absence of the element is equal to a presence with a value of 0 (zero). SHALL be absent if the value is 1.
- `hasActiveDurationMax[string]`: The active maximum duration a power sequence can run without interruption. This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription. ISO 8601 duration (e.g. 'PT30M').
- `hasActiveDurationMin[string]`: The active mininum duration a power sequence can run without interruption. This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription. ISO 8601 duration (e.g. 'PT30M').
- `hasActiveDurationSumMax[string]`: The active maximum duration a power sequence can run in total (summation of all active times). This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription. ISO 8601 duration (e.g. 'PT30M').
- `hasActiveDurationSumMin[string]`: The active minimum duration a power sequence must run in total (summation of all active times). This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription. ISO 8601 duration (e.g. 'PT30M').
- `hasEarliestStartTime[date-time]`: The earliest possible start time for a power sequence or a slot. Only 'xs:duration' value types SHALL be used to denote a relative time which relates to 'now' as time 0. Note: This element applies to the first repetition of the slot number only. This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription.
- `hasElapsedSlotTime[string]`: If state is set to 'running' or 'paused' AND the slot is determined, this property CAN contain the time the slot has already been in 'running' state (this also means the value remains constant during a 'paused' state). Otherwise it SHALL be omitted.
- `hasEndTime[string]`: The endTime of a power sequence. If the value is available, it SHALL be denoted here. Otherwise the element SHALL be omitted. The end time of a slot MAY be stated in this element. The following equation SHALL apply: endTime - startTime = defaultDuration. ISO 8601 duration (e.g. 'PT30M').
- `hasLatestEndTime[string]`: The latest possible end time for a power sequence or a slot. Only 'xs:duration' value types SHALL be used to denote a relative time which relates to 'now' as time 0. Note: This element applies to the first repetition of the slot number only. This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription.
- `hasPauseDurationMax[string]`: The maximum duration a power sequence can pause after the end of an activity. ISO 8601 duration (e.g. 'PT30M').
- `hasPauseDurationMin[string]`: The minimum duration a power sequence can pause after the end of an activity. ISO 8601 duration (e.g. 'PT30M').
- `hasRemainingSlotTime[string]`: If state is set to 'running' or 'paused' AND the slot is determined, this element SHALL contain the time the slot still needs to be in 'running' state (this also means the value remains constant during a 'paused' state). Otherwise it SHALL be omitted. ISO 8601 duration (e.g. 'PT30M').
- `hasValueSource[string]`: Indicates the source (origin/foundation) of the observation forecasted values for a power sequence. If absent, the source is undefined. Remark: This element shall express the reliability of the forecast. Controlled vocabulary (ValueSource).
- `hasStartTime[date-time]`: The startTime of a power sequence or slot. SHALL be present
- `hasPowerSequenceElement[uri]`: A connection between the Power Sequence and the elements (or Slots) describing the exact contents. Relationship to PowerSequenceElement.
- `hasTaskIdentifier[string]`: Used by a device that wants to uniquely identify reoccurring types of power sequences. For example, specific types of washing cycles with specific parameters SHOULD have the same s4ener:taskIdentifier value every time they are offered using power sequences.
- `hasMaxDuration[string]`: If a slot has a configurable duration, it SHALL be present and denote the maximum supported configuration. Note: This element applies to the first repetition of the slot number only ISO 8601 duration (e.g. 'PT30M').
- `hasMinDuration[string]`: If a slot has a configurable duration, it SHALL be present and denote the minimum supported configuration. Note: This element applies to the first repetition of the slot number only. ISO 8601 duration (e.g. 'PT30M').
- `hasMaxPauseBefore[string]`: The maximum duration for which a device can be paused between the end of the previous running sequence and the start of this one ISO 8601 duration (e.g. 'PT30M').
- `isInterruptible[boolean]`: This property indicates whether the PowerSequence is interruptible.
- `abnormalConditionOnly[boolean]`: Indicates if this element can only be used during an abnormal condition.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasActiveDurationMax`
- `hasActiveDurationMin`
- `hasIdentifier`
- `hasStartTime`
- `id`
- `sequenceRemoteControllable`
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
PowerSequence:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PowerSequence
      description: NGSI-LD Entity type. It must be equal to 'PowerSequence'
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
      description: A sequence of characters giving the source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    belongsTo:
      type: string
      format: uri
      description: A relationship identifying the ownership of an entity. In particular, a slot belongs to a power sequence, a power sequence belongs to an alternative, an alternative belongs to a power profile, a power profile belongs to a device. Relationship to AlternativesGroup.
      x-ngsi:
        type: Relationship
    hasState:
      type: string
      enum:
      - Completed
      - Inactive
      - Invalid
      - Paused
      - Pending
      - Running
      - Scheduled
      - ScheduledPaused
      description: Controlled vocabulary (PowerSequenceState).
      x-ngsi:
        type: Property
    hasResumeCostEstimated:
      type: object
      properties:
        value:
          type: number
          description: Numeric value.
        unitCode:
          type: string
          description: Unit of measure code (UN/CEFACT common code where applicable).
      description: 'In a power sequence the additional costs for the resumption of a device to its normal operation (after a pause). Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.'
      x-ngsi:
        type: Property
    hasResumeEnergyEstimated:
      type: object
      properties:
        value:
          type: number
          description: Numeric value.
        unitCode:
          type: string
          description: Unit of measure code (UN/CEFACT common code where applicable).
      description: 'In a power sequence the additional energy for the resumption of a device to its normal operation (after a pause). Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.'
      x-ngsi:
        type: Property
    consistsOf:
      type: string
      format: uri
      description: Relationship to Slot.
      x-ngsi:
        type: Relationship
    hasIdentifier:
      type: string
      description: A unique identifier for this power sequence.
      x-ngsi:
        type: Property
    sequenceRemoteControllable:
      type: boolean
      description: Denotes whether a power sequence is modifiable (if value is TRUE) or not (if value is FALSE). Modifiability is required to configure power sequences and slots. It is also required to change a power sequence state.
      x-ngsi:
        type: Property
    activeRepetitionNumber:
      type: integer
      description: Indicates the current repetition of the sequence of slots. SHALL be present if a power sequence can repeat its sequence of slots (i.e., if s4ee:repetitionTotal is present and has a value > 1). Otherwise, it SHALL be absent.
      x-ngsi:
        type: Property
    activeSlotNumber:
      type: integer
      description: Indicates the currently active slot number, if the power sequence state is set to 'running' or 'paused'. Otherwise it SHALL be omitted.
      x-ngsi:
        type: Property
    cheapest:
      type: boolean
      description: Indicates whether a power sequence applies a configuration that minimises the user's energy bill (if set to TRUE). MAY be present. Absence of this element is equal to the presence with value FALSE.
      x-ngsi:
        type: Property
    greenest:
      type: boolean
      description: Indicates whether a power sequence optimises the configuration towards the maximum availability of renewable energy (if set to TRUE). MAY be present. Absence of this element is equal to the presence with value FALSE.
      x-ngsi:
        type: Property
    isPausable:
      type: boolean
      description: Specifies if the power sequence is pausable.
      x-ngsi:
        type: Property
    isStoppable:
      type: boolean
      description: Specifies if the power sequence is stoppable.
      x-ngsi:
        type: Property
    maxCyclesPerDay:
      type: integer
      description: States the maximum amount of starts a power sequence (of a device) allows per day.
      x-ngsi:
        type: Property
    repetitionsTotal:
      type: integer
      description: Contains the total number of repetitions, if a power sequence repeats its sequence of slots. Absence of the element is equal to a presence with a value of 0 (zero). SHALL be absent if the value is 1.
      x-ngsi:
        type: Property
    hasActiveDurationMax:
      type: string
      description: The active maximum duration a power sequence can run without interruption. This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    hasActiveDurationMin:
      type: string
      description: The active mininum duration a power sequence can run without interruption. This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    hasActiveDurationSumMax:
      type: string
      description: The active maximum duration a power sequence can run in total (summation of all active times). This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    hasActiveDurationSumMin:
      type: string
      description: The active minimum duration a power sequence must run in total (summation of all active times). This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    hasEarliestStartTime:
      type: string
      format: date-time
      description: 'The earliest possible start time for a power sequence or a slot. Only ''xs:duration'' value types SHALL be used to denote a relative time which relates to ''now'' as time 0. Note: This element applies to the first repetition of the slot number only. This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription.'
      x-ngsi:
        type: Property
    hasElapsedSlotTime:
      type: string
      description: If state is set to 'running' or 'paused' AND the slot is determined, this property CAN contain the time the slot has already been in 'running' state (this also means the value remains constant during a 'paused' state). Otherwise it SHALL be omitted.
      x-ngsi:
        type: Property
    hasEndTime:
      type: string
      description: 'The endTime of a power sequence. If the value is available, it SHALL be denoted here. Otherwise the element SHALL be omitted. The end time of a slot MAY be stated in this element. The following equation SHALL apply: endTime - startTime = defaultDuration. ISO 8601 duration (e.g. ''PT30M'').'
      x-ngsi:
        type: Property
    hasLatestEndTime:
      type: string
      description: 'The latest possible end time for a power sequence or a slot. Only ''xs:duration'' value types SHALL be used to denote a relative time which relates to ''now'' as time 0. Note: This element applies to the first repetition of the slot number only. This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription.'
      x-ngsi:
        type: Property
    hasPauseDurationMax:
      type: string
      description: The maximum duration a power sequence can pause after the end of an activity. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    hasPauseDurationMin:
      type: string
      description: The minimum duration a power sequence can pause after the end of an activity. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    hasRemainingSlotTime:
      type: string
      description: If state is set to 'running' or 'paused' AND the slot is determined, this element SHALL contain the time the slot still needs to be in 'running' state (this also means the value remains constant during a 'paused' state). Otherwise it SHALL be omitted. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    hasValueSource:
      type: string
      enum:
      - Calculated
      - Empirical
      - Measured
      description: 'Indicates the source (origin/foundation) of the observation forecasted values for a power sequence. If absent, the source is undefined. Remark: This element shall express the reliability of the forecast. Controlled vocabulary (ValueSource).'
      x-ngsi:
        type: Property
    hasStartTime:
      type: string
      format: date-time
      description: The startTime of a power sequence or slot. SHALL be present
      x-ngsi:
        type: Property
    hasPowerSequenceElement:
      type: string
      format: uri
      description: A connection between the Power Sequence and the elements (or Slots) describing the exact contents. Relationship to PowerSequenceElement.
      x-ngsi:
        type: Relationship
    hasTaskIdentifier:
      type: string
      description: Used by a device that wants to uniquely identify reoccurring types of power sequences. For example, specific types of washing cycles with specific parameters SHOULD have the same s4ener:taskIdentifier value every time they are offered using power sequences.
      x-ngsi:
        type: Property
    hasMaxDuration:
      type: string
      description: 'If a slot has a configurable duration, it SHALL be present and denote the maximum supported configuration. Note: This element applies to the first repetition of the slot number only ISO 8601 duration (e.g. ''PT30M'').'
      x-ngsi:
        type: Property
    hasMinDuration:
      type: string
      description: 'If a slot has a configurable duration, it SHALL be present and denote the minimum supported configuration. Note: This element applies to the first repetition of the slot number only. ISO 8601 duration (e.g. ''PT30M'').'
      x-ngsi:
        type: Property
    hasMaxPauseBefore:
      type: string
      description: The maximum duration for which a device can be paused between the end of the previous running sequence and the start of this one ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    isInterruptible:
      type: boolean
      description: This property indicates whether the PowerSequence is interruptible.
      x-ngsi:
        type: Property
    abnormalConditionOnly:
      type: boolean
      description: Indicates if this element can only be used during an abnormal condition.
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4ener/PowerSequence. A Power Sequence following S2 is a container containing one or more PowerSequenceElements among which the EMS can choose the Element with the best fit to the current energy demands. Subclass of Thing (http://www.w3.org/2002/07/owl#Thing, not itself translated in this candidate).
  required:
  - id
  - type
  - hasIdentifier
  - sequenceRemoteControllable
  - hasActiveDurationMax
  - hasActiveDurationMin
  - hasStartTime
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,PowerSequenceStructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerSequence/schema.json
  x-license-url: https://spdx.org/licenses/BSD-3-Clause.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### PowerSequence NGSI-v2 key-values Example

Here is an example of a PowerSequence in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerSequence:001",
  "type": "PowerSequence",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "belongsTo": "urn:ngsi-ld:AlternativesGroup:001",
  "hasState": "Running",
  "hasResumeCostEstimated": {
    "value": 2.5,
    "unitCode": "KWH"
  },
  "hasResumeEnergyEstimated": {
    "value": 2.5,
    "unitCode": "KWH"
  },
  "consistsOf": "urn:ngsi-ld:Slot:001",
  "hasIdentifier": "hasIdentifier-001",
  "sequenceRemoteControllable": true,
  "activeRepetitionNumber": 3,
  "activeSlotNumber": 3,
  "cheapest": true,
  "greenest": true,
  "isPausable": true,
  "isStoppable": true,
  "maxCyclesPerDay": 3,
  "repetitionsTotal": 3,
  "hasActiveDurationMax": "PT30M",
  "hasActiveDurationMin": "PT30M",
  "hasActiveDurationSumMax": "PT30M",
  "hasActiveDurationSumMin": "PT30M",
  "hasEarliestStartTime": "2026-10-14T10:00:00Z",
  "hasElapsedSlotTime": "example-hasElapsedSlotTime",
  "hasEndTime": "PT30M",
  "hasLatestEndTime": "PT30M",
  "hasPauseDurationMax": "PT30M",
  "hasPauseDurationMin": "PT30M",
  "hasRemainingSlotTime": "PT30M",
  "hasValueSource": "Measured",
  "hasStartTime": "2026-10-14T10:00:00Z",
  "hasPowerSequenceElement": "urn:ngsi-ld:PowerSequenceElement:001",
  "hasTaskIdentifier": "hasTaskIdentifier-001",
  "hasMaxDuration": "PT30M",
  "hasMinDuration": "PT30M",
  "hasMaxPauseBefore": "PT30M",
  "isInterruptible": true,
  "abnormalConditionOnly": true
}
```

</details>

#### PowerSequence NGSI-v2 normalized Example

Here is an example of a PowerSequence in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerSequence:001",
  "type": "PowerSequence",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4ener/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "ETSI"
  },
  "belongsTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:AlternativesGroup:001"
  },
  "hasState": {
    "type": "Text",
    "value": "Running"
  },
  "hasResumeCostEstimated": {
    "type": "StructuredValue",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  },
  "hasResumeEnergyEstimated": {
    "type": "StructuredValue",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  },
  "consistsOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:Slot:001"
  },
  "hasIdentifier": {
    "type": "Text",
    "value": "hasIdentifier-001"
  },
  "sequenceRemoteControllable": {
    "type": "Boolean",
    "value": true
  },
  "activeRepetitionNumber": {
    "type": "Number",
    "value": 3
  },
  "activeSlotNumber": {
    "type": "Number",
    "value": 3
  },
  "cheapest": {
    "type": "Boolean",
    "value": true
  },
  "greenest": {
    "type": "Boolean",
    "value": true
  },
  "isPausable": {
    "type": "Boolean",
    "value": true
  },
  "isStoppable": {
    "type": "Boolean",
    "value": true
  },
  "maxCyclesPerDay": {
    "type": "Number",
    "value": 3
  },
  "repetitionsTotal": {
    "type": "Number",
    "value": 3
  },
  "hasActiveDurationMax": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasActiveDurationMin": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasActiveDurationSumMax": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasActiveDurationSumMin": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasEarliestStartTime": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasElapsedSlotTime": {
    "type": "Text",
    "value": "example-hasElapsedSlotTime"
  },
  "hasEndTime": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasLatestEndTime": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasPauseDurationMax": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasPauseDurationMin": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasRemainingSlotTime": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasValueSource": {
    "type": "Text",
    "value": "Measured"
  },
  "hasStartTime": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasPowerSequenceElement": {
    "type": "URL",
    "value": "urn:ngsi-ld:PowerSequenceElement:001"
  },
  "hasTaskIdentifier": {
    "type": "Text",
    "value": "hasTaskIdentifier-001"
  },
  "hasMaxDuration": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasMinDuration": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasMaxPauseBefore": {
    "type": "Text",
    "value": "PT30M"
  },
  "isInterruptible": {
    "type": "Boolean",
    "value": true
  },
  "abnormalConditionOnly": {
    "type": "Boolean",
    "value": true
  }
}
```

</details>

#### PowerSequence NGSI-LD key-values Example

Here is an example of a PowerSequence in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerSequence:001",
  "type": "PowerSequence",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "belongsTo": "urn:ngsi-ld:AlternativesGroup:001",
  "hasState": "Running",
  "hasResumeCostEstimated": {
    "value": 2.5,
    "unitCode": "KWH"
  },
  "hasResumeEnergyEstimated": {
    "value": 2.5,
    "unitCode": "KWH"
  },
  "consistsOf": "urn:ngsi-ld:Slot:001",
  "hasIdentifier": "hasIdentifier-001",
  "sequenceRemoteControllable": true,
  "activeRepetitionNumber": 3,
  "activeSlotNumber": 3,
  "cheapest": true,
  "greenest": true,
  "isPausable": true,
  "isStoppable": true,
  "maxCyclesPerDay": 3,
  "repetitionsTotal": 3,
  "hasActiveDurationMax": "PT30M",
  "hasActiveDurationMin": "PT30M",
  "hasActiveDurationSumMax": "PT30M",
  "hasActiveDurationSumMin": "PT30M",
  "hasEarliestStartTime": "2026-10-14T10:00:00Z",
  "hasElapsedSlotTime": "example-hasElapsedSlotTime",
  "hasEndTime": "PT30M",
  "hasLatestEndTime": "PT30M",
  "hasPauseDurationMax": "PT30M",
  "hasPauseDurationMin": "PT30M",
  "hasRemainingSlotTime": "PT30M",
  "hasValueSource": "Measured",
  "hasStartTime": "2026-10-14T10:00:00Z",
  "hasPowerSequenceElement": "urn:ngsi-ld:PowerSequenceElement:001",
  "hasTaskIdentifier": "hasTaskIdentifier-001",
  "hasMaxDuration": "PT30M",
  "hasMinDuration": "PT30M",
  "hasMaxPauseBefore": "PT30M",
  "isInterruptible": true,
  "abnormalConditionOnly": true,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerSequence/context.jsonld"
  ]
}
```

</details>

#### PowerSequence NGSI-LD normalized Example

Here is an example of a PowerSequence in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PowerSequence:001",
  "type": "PowerSequence",
  "dateCreated": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4ener/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "ETSI"
  },
  "belongsTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:AlternativesGroup:001"
  },
  "hasState": {
    "type": "Property",
    "value": "Running"
  },
  "hasResumeCostEstimated": {
    "type": "Property",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  },
  "hasResumeEnergyEstimated": {
    "type": "Property",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  },
  "consistsOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Slot:001"
  },
  "hasIdentifier": {
    "type": "Property",
    "value": "hasIdentifier-001"
  },
  "sequenceRemoteControllable": {
    "type": "Property",
    "value": true
  },
  "activeRepetitionNumber": {
    "type": "Property",
    "value": 3
  },
  "activeSlotNumber": {
    "type": "Property",
    "value": 3
  },
  "cheapest": {
    "type": "Property",
    "value": true
  },
  "greenest": {
    "type": "Property",
    "value": true
  },
  "isPausable": {
    "type": "Property",
    "value": true
  },
  "isStoppable": {
    "type": "Property",
    "value": true
  },
  "maxCyclesPerDay": {
    "type": "Property",
    "value": 3
  },
  "repetitionsTotal": {
    "type": "Property",
    "value": 3
  },
  "hasActiveDurationMax": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasActiveDurationMin": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasActiveDurationSumMax": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasActiveDurationSumMin": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasEarliestStartTime": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasElapsedSlotTime": {
    "type": "Property",
    "value": "example-hasElapsedSlotTime"
  },
  "hasEndTime": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasLatestEndTime": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasPauseDurationMax": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasPauseDurationMin": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasRemainingSlotTime": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasValueSource": {
    "type": "Property",
    "value": "Measured"
  },
  "hasStartTime": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasPowerSequenceElement": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PowerSequenceElement:001"
  },
  "hasTaskIdentifier": {
    "type": "Property",
    "value": "hasTaskIdentifier-001"
  },
  "hasMaxDuration": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasMinDuration": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasMaxPauseBefore": {
    "type": "Property",
    "value": "PT30M"
  },
  "isInterruptible": {
    "type": "Property",
    "value": true
  },
  "abnormalConditionOnly": {
    "type": "Property",
    "value": true
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/PowerSequence/context.jsonld"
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

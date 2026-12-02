<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Slot
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/Slot. The single steps of a power sequence are represented by slots. A slot is associated with a slot number (while a power sequence is associated with a power sequence identifier). The slot numbers of two power sequences should be considered independent from each other, i.e., slot number 7 of sequence 1 describes a different slot than slot number 7 of sequence 2. Therefore a slot is only uniquely identified in combination with a sequence ID.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Slot'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasUsage[string]`: This property provides the possibility to add some additional information about the usage of a data-point or time-series. For example, a data point or time series can be used as an upper limit, a lower limit, a baseline, a maximum versus minimum value, or a consumption versus a production value. Controlled vocabulary (Usage).
- `belongsTo[uri]`: A relationship identifying the ownership of an entity. In particular, a slot belongs to a power sequence, a power sequence belongs to an alternative, an alternative belongs to a power profile, a power profile belongs to a device. Relationship to PowerSequence.
- `slotNumber[integer]`: Provides a unique slot identifier for a certain power sequence
- `optionalSlot[boolean]`: Indicates whether a slot is optional (if set to TRUE). Otherwise, if a slot is mandatory, SHALL be omitted or set to FALSE. Note: This element applies to every repetition of the slot number.
- `slotActivated[boolean]`: If a slot is optional, represents the current status of the slot (true = the slot will be executed, false = the slot will not be executed). If the slot is not optional, this element SHALL be absent.
- `hasDefaultDuration[string]`: The duration of a slot (SHALL be present in case of 'determined slot'). If a slot has a configurable lenght, this element SHALL reflect the currently configured lenght This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription. ISO 8601 duration (e.g. 'PT30M').
- `hasDurationUncertainty[string]`: The uncertainty of the duration given in the s4ener:defaultDuration property. ISO 8601 duration (e.g. 'PT30M').
- `hasEarliestStartTime[date-time]`: The earliest possible start time for a power sequence or a slot. Only 'xs:duration' value types SHALL be used to denote a relative time which relates to 'now' as time 0. Note: This element applies to the first repetition of the slot number only. This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription.
- `hasEndTime[string]`: The endTime of a power sequence. If the value is available, it SHALL be denoted here. Otherwise the element SHALL be omitted. The end time of a slot MAY be stated in this element. The following equation SHALL apply: endTime - startTime = defaultDuration. ISO 8601 duration (e.g. 'PT30M').
- `hasLatestEndTime[string]`: The latest possible end time for a power sequence or a slot. Only 'xs:duration' value types SHALL be used to denote a relative time which relates to 'now' as time 0. Note: This element applies to the first repetition of the slot number only. This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription.
- `hasMaxDuration[string]`: If a slot has a configurable duration, it SHALL be present and denote the maximum supported configuration. Note: This element applies to the first repetition of the slot number only ISO 8601 duration (e.g. 'PT30M').
- `hasMinDuration[string]`: If a slot has a configurable duration, it SHALL be present and denote the minimum supported configuration. Note: This element applies to the first repetition of the slot number only. ISO 8601 duration (e.g. 'PT30M').
- `hasRemainingPauseTime[string]`: The duration that the current slot (s4ee:activeSlotNumber) permits being paused. This element SHALL ONLY be present if the power sequence is interruptible. Otherwise, it SHALL be omitted. In case the power sequence is interruptible the following rules apply: If the element is absent this means there is no explicit pause duration restriction for the current slot; a value of 0s denoted the slot does not permit being paused. ISO 8601 duration (e.g. 'PT30M').
- `hasStartTime[date-time]`: The startTime of a power sequence or slot. SHALL be present
- `hasSlotValue[object]`: This property is intended to specify the power or energy value of a slot in a power sequence as part of a power profile. Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.
  - `value[number]`: Numeric value.
  - `unitCode[string]`: Unit of measure code (UN/CEFACT common code where applicable).
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasUsage`
- `id`
- `slotNumber`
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
Slot:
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
      - Slot
      description: NGSI-LD Entity type. It must be equal to 'Slot'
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
    hasUsage:
      type: string
      enum:
      - Average
      - BaseLine
      - Consumption
      - Downflex
      - LowerLimit
      - Maximum
      - Minimum
      - Production
      - SetPoint
      - Skewness
      - Upflex
      - UpperLimit
      description: This property provides the possibility to add some additional information about the usage of a data-point or time-series. For example, a data point or time series can be used as an upper limit, a lower limit, a baseline, a maximum versus minimum value, or a consumption versus a production value. Controlled vocabulary (Usage).
      x-ngsi:
        type: Property
    belongsTo:
      type: string
      format: uri
      description: A relationship identifying the ownership of an entity. In particular, a slot belongs to a power sequence, a power sequence belongs to an alternative, an alternative belongs to a power profile, a power profile belongs to a device. Relationship to PowerSequence.
      x-ngsi:
        type: Relationship
    slotNumber:
      type: integer
      description: Provides a unique slot identifier for a certain power sequence
      x-ngsi:
        type: Property
    optionalSlot:
      type: boolean
      description: 'Indicates whether a slot is optional (if set to TRUE). Otherwise, if a slot is mandatory, SHALL be omitted or set to FALSE. Note: This element applies to every repetition of the slot number.'
      x-ngsi:
        type: Property
    slotActivated:
      type: boolean
      description: If a slot is optional, represents the current status of the slot (true = the slot will be executed, false = the slot will not be executed). If the slot is not optional, this element SHALL be absent.
      x-ngsi:
        type: Property
    hasDefaultDuration:
      type: string
      description: The duration of a slot (SHALL be present in case of 'determined slot'). If a slot has a configurable lenght, this element SHALL reflect the currently configured lenght This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    hasDurationUncertainty:
      type: string
      description: The uncertainty of the duration given in the s4ener:defaultDuration property. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    hasEarliestStartTime:
      type: string
      format: date-time
      description: 'The earliest possible start time for a power sequence or a slot. Only ''xs:duration'' value types SHALL be used to denote a relative time which relates to ''now'' as time 0. Note: This element applies to the first repetition of the slot number only. This property is suggested to be added to SAREF4Ener_v2 to replace the time:TemporalEntity and/or time:DurationDescription.'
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
    hasRemainingPauseTime:
      type: string
      description: 'The duration that the current slot (s4ee:activeSlotNumber) permits being paused. This element SHALL ONLY be present if the power sequence is interruptible. Otherwise, it SHALL be omitted. In case the power sequence is interruptible the following rules apply: If the element is absent this means there is no explicit pause duration restriction for the current slot; a value of 0s denoted the slot does not permit being paused. ISO 8601 duration (e.g. ''PT30M'').'
      x-ngsi:
        type: Property
    hasStartTime:
      type: string
      format: date-time
      description: The startTime of a power sequence or slot. SHALL be present
      x-ngsi:
        type: Property
    hasSlotValue:
      type: object
      properties:
        value:
          type: number
          description: Numeric value.
        unitCode:
          type: string
          description: Unit of measure code (UN/CEFACT common code where applicable).
      description: 'This property is intended to specify the power or energy value of a slot in a power sequence as part of a power profile. Models saref:PropertyValue (core SAREF, not itself translated in this candidate): a value with its unit of measure.'
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4ener/Slot. The single steps of a power sequence are represented by slots. A slot is associated with a slot number (while a power sequence is associated with a power sequence identifier). The slot numbers of two power sequences should be considered independent from each other, i.e., slot number 7 of sequence 1 describes a different slot than slot number 7 of sequence 2. Therefore a slot is only uniquely identified in combination with a sequence ID.
  required:
  - id
  - type
  - hasUsage
  - slotNumber
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,PowerSequenceStructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/Slot/schema.json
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

#### Slot NGSI-v2 key-values Example

Here is an example of a Slot in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Slot:001",
  "type": "Slot",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasUsage": "Consumption",
  "belongsTo": "urn:ngsi-ld:PowerSequence:001",
  "slotNumber": 3,
  "optionalSlot": true,
  "slotActivated": true,
  "hasDefaultDuration": "PT30M",
  "hasDurationUncertainty": "PT30M",
  "hasEarliestStartTime": "2026-10-14T10:00:00Z",
  "hasEndTime": "PT30M",
  "hasLatestEndTime": "PT30M",
  "hasMaxDuration": "PT30M",
  "hasMinDuration": "PT30M",
  "hasRemainingPauseTime": "PT30M",
  "hasStartTime": "2026-10-14T10:00:00Z",
  "hasSlotValue": {
    "value": 2.5,
    "unitCode": "KWH"
  }
}
```

</details>

#### Slot NGSI-v2 normalized Example

Here is an example of a Slot in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Slot:001",
  "type": "Slot",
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
  "hasUsage": {
    "type": "Text",
    "value": "Consumption"
  },
  "belongsTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:PowerSequence:001"
  },
  "slotNumber": {
    "type": "Number",
    "value": 3
  },
  "optionalSlot": {
    "type": "Boolean",
    "value": true
  },
  "slotActivated": {
    "type": "Boolean",
    "value": true
  },
  "hasDefaultDuration": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasDurationUncertainty": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasEarliestStartTime": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasEndTime": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasLatestEndTime": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasMaxDuration": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasMinDuration": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasRemainingPauseTime": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasStartTime": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasSlotValue": {
    "type": "StructuredValue",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  }
}
```

</details>

#### Slot NGSI-LD key-values Example

Here is an example of a Slot in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Slot:001",
  "type": "Slot",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasUsage": "Consumption",
  "belongsTo": "urn:ngsi-ld:PowerSequence:001",
  "slotNumber": 3,
  "optionalSlot": true,
  "slotActivated": true,
  "hasDefaultDuration": "PT30M",
  "hasDurationUncertainty": "PT30M",
  "hasEarliestStartTime": "2026-10-14T10:00:00Z",
  "hasEndTime": "PT30M",
  "hasLatestEndTime": "PT30M",
  "hasMaxDuration": "PT30M",
  "hasMinDuration": "PT30M",
  "hasRemainingPauseTime": "PT30M",
  "hasStartTime": "2026-10-14T10:00:00Z",
  "hasSlotValue": {
    "value": 2.5,
    "unitCode": "KWH"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/Slot/context.jsonld"
  ]
}
```

</details>

#### Slot NGSI-LD normalized Example

Here is an example of a Slot in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Slot:001",
  "type": "Slot",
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
  "hasUsage": {
    "type": "Property",
    "value": "Consumption"
  },
  "belongsTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PowerSequence:001"
  },
  "slotNumber": {
    "type": "Property",
    "value": 3
  },
  "optionalSlot": {
    "type": "Property",
    "value": true
  },
  "slotActivated": {
    "type": "Property",
    "value": true
  },
  "hasDefaultDuration": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasDurationUncertainty": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasEarliestStartTime": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasEndTime": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasLatestEndTime": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasMaxDuration": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasMinDuration": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasRemainingPauseTime": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasStartTime": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasSlotValue": {
    "type": "Property",
    "value": {
      "value": 2.5,
      "unitCode": "KWH"
    }
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/Slot/context.jsonld"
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

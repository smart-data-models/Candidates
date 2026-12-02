<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Clock
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4grid)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4grid/Clock. [COSEM] This class models the device clock, managing all information related to date and time including deviations of the local time to a generalized time reference (UTC) due to time zones and daylight-saving time schemes.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Clock'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasTime[date-time]`: [COSEM] Meter's local date and time.
- `hasTimeZone[integer]`: [COSEM] The deviation of local, normal time to UTC in minutes. The value depends on the geographical location of the meter.
- `hasStatus[integer]`: [COSEM] Status of the clock.
- `hasClockBase[integer]`: [COSEM] Defines where the basic timing information comes from: (0) not defined, (1) internal crystal, (2) mains frequency 50 Hz, (3) mains frequency 60 Hz, (4) GPS (global positioning system), (5) radio controlled.
- `hasDaylightSavingsBegin[date-time]`: [COSEM] Defines the local switch date and time when the local time starts to deviate from the normal time.
- `hasDaylightSavingsEnd[date-time]`: [COSEM] Defines the local switch date and time when the local time ends to deviate from the local normal time.
- `hasDaylightSavingsDeviation[integer]`: [COSEM] Contains the number of minutes by which the deviation in generalized time shall be corrected at daylight savings begin.
- `hasDaylightSavingsEnabled[boolean]`: [COSEM] Enable and disable the daylight savings time feature.
- `hasObis[string]`: [COSEM/IEC 62056] OBIS code uniquely identifying this clock COSEM object.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasClockBase`
- `hasDaylightSavingsBegin`
- `hasDaylightSavingsDeviation`
- `hasDaylightSavingsEnabled`
- `hasDaylightSavingsEnd`
- `hasStatus`
- `hasTime`
- `hasTimeZone`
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
Clock:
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
      - Clock
      description: NGSI-LD Entity type. It must be equal to 'Clock'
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
    hasTime:
      type: string
      format: date-time
      description: '[COSEM] Meter''s local date and time.'
      x-ngsi:
        type: Property
    hasTimeZone:
      type: integer
      description: '[COSEM] The deviation of local, normal time to UTC in minutes. The value depends on the geographical location of the meter.'
      x-ngsi:
        type: Property
    hasStatus:
      type: integer
      description: '[COSEM] Status of the clock.'
      x-ngsi:
        type: Property
    hasClockBase:
      type: integer
      description: '[COSEM] Defines where the basic timing information comes from: (0) not defined, (1) internal crystal, (2) mains frequency 50 Hz, (3) mains frequency 60 Hz, (4) GPS (global positioning system), (5) radio controlled.'
      x-ngsi:
        type: Property
    hasDaylightSavingsBegin:
      type: string
      format: date-time
      description: '[COSEM] Defines the local switch date and time when the local time starts to deviate from the normal time.'
      x-ngsi:
        type: Property
    hasDaylightSavingsEnd:
      type: string
      format: date-time
      description: '[COSEM] Defines the local switch date and time when the local time ends to deviate from the local normal time.'
      x-ngsi:
        type: Property
    hasDaylightSavingsDeviation:
      type: integer
      description: '[COSEM] Contains the number of minutes by which the deviation in generalized time shall be corrected at daylight savings begin.'
      x-ngsi:
        type: Property
    hasDaylightSavingsEnabled:
      type: boolean
      description: '[COSEM] Enable and disable the daylight savings time feature.'
      x-ngsi:
        type: Property
    hasObis:
      type: string
      description: '[COSEM/IEC 62056] OBIS code uniquely identifying this clock COSEM object.'
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4grid/Clock. [COSEM] This class models the device clock, managing all information related to date and time including deviations of the local time to a generalized time reference (UTC) due to time zones and daylight-saving time schemes.
  required:
  - id
  - type
  - hasTime
  - hasTimeZone
  - hasStatus
  - hasClockBase
  - hasDaylightSavingsBegin
  - hasDaylightSavingsEnd
  - hasDaylightSavingsDeviation
  - hasDaylightSavingsEnabled
  x-version: 0.0.1
  x-model-tags: SAREF4GRID,SmartGrid,SmartMeter,DeviceManagement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/Clock/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4grid
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Clock NGSI-v2 key-values Example

Here is an example of a Clock in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Clock:001",
  "type": "Clock",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "hasTime": "2024-06-05T14:30:00Z",
  "hasTimeZone": -60,
  "hasStatus": 0,
  "hasClockBase": 1,
  "hasDaylightSavingsBegin": "2024-03-31T02:00:00Z",
  "hasDaylightSavingsEnd": "2024-10-27T03:00:00Z",
  "hasDaylightSavingsDeviation": 60,
  "hasDaylightSavingsEnabled": true,
  "hasObis": "0.0.1.0.0.255"
}
```

</details>

#### Clock NGSI-v2 normalized Example

Here is an example of a Clock in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Clock:001",
  "type": "Clock",
  "dateCreated": {
    "type": "DateTime",
    "value": "2024-06-05T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2025-04-25T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4grid/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "ETSI"
  },
  "hasTime": {
    "type": "DateTime",
    "value": "2024-06-05T14:30:00Z"
  },
  "hasTimeZone": {
    "type": "Number",
    "value": -60
  },
  "hasStatus": {
    "type": "Number",
    "value": 0
  },
  "hasClockBase": {
    "type": "Number",
    "value": 1
  },
  "hasDaylightSavingsBegin": {
    "type": "DateTime",
    "value": "2024-03-31T02:00:00Z"
  },
  "hasDaylightSavingsEnd": {
    "type": "DateTime",
    "value": "2024-10-27T03:00:00Z"
  },
  "hasDaylightSavingsDeviation": {
    "type": "Number",
    "value": 60
  },
  "hasDaylightSavingsEnabled": {
    "type": "Boolean",
    "value": true
  },
  "hasObis": {
    "type": "Text",
    "value": "0.0.1.0.0.255"
  }
}
```

</details>

#### Clock NGSI-LD key-values Example

Here is an example of a Clock in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Clock:001",
  "type": "Clock",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "hasTime": "2024-06-05T14:30:00Z",
  "hasTimeZone": -60,
  "hasStatus": 0,
  "hasClockBase": 1,
  "hasDaylightSavingsBegin": "2024-03-31T02:00:00Z",
  "hasDaylightSavingsEnd": "2024-10-27T03:00:00Z",
  "hasDaylightSavingsDeviation": 60,
  "hasDaylightSavingsEnabled": true,
  "hasObis": "0.0.1.0.0.255",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/Clock/context.jsonld"
  ]
}
```

</details>

#### Clock NGSI-LD normalized Example

Here is an example of a Clock in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Clock:001",
  "type": "Clock",
  "dateCreated": {
    "type": "Property",
    "value": "2024-06-05T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2025-04-25T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4grid/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "ETSI"
  },
  "hasTime": {
    "type": "Property",
    "value": "2024-06-05T14:30:00Z"
  },
  "hasTimeZone": {
    "type": "Property",
    "value": -60
  },
  "hasStatus": {
    "type": "Property",
    "value": 0
  },
  "hasClockBase": {
    "type": "Property",
    "value": 1
  },
  "hasDaylightSavingsBegin": {
    "type": "Property",
    "value": "2024-03-31T02:00:00Z"
  },
  "hasDaylightSavingsEnd": {
    "type": "Property",
    "value": "2024-10-27T03:00:00Z"
  },
  "hasDaylightSavingsDeviation": {
    "type": "Property",
    "value": 60
  },
  "hasDaylightSavingsEnabled": {
    "type": "Property",
    "value": true
  },
  "hasObis": {
    "type": "Property",
    "value": "0.0.1.0.0.255"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/Clock/context.jsonld"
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

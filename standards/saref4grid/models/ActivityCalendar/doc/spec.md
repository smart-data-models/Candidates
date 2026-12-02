<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ActivityCalendar
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4grid)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4grid/ActivityCalendar. [COSEM] This class allows handling various tariff structures in the meter. This class provides a list of scheduled actions, following the classical way of calendar-based schedules by defining seasons, weeks, etc.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ActivityCalendar'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasCalendarNameActive[string]`: [COSEM] User defined name identifying the active calendar (currently active), which is descriptive to the set of scripts activated by the object.
- `hasCalendarNamePassive[string]`: [COSEM] User defined name identifying the passive calendar (will be activated), which is descriptive to the set of scripts activated by the object.
- `hasActivatePassiveCalendarTime[date-time]`: [COSEM] Defines the time when the passive calendar will be activated.
- `hasActiveSeasonProfile[uri]`: [COSEM] Contains a list of active season profiles. These season profiles form an active calendar.
- `hasPassiveSeasonProfile[uri]`: [COSEM] Contains a list of passive season profiles. These season profiles form a passive calendar.
- `hasObis[string]`: [COSEM/IEC 62056] OBIS code uniquely identifying this activity calendar COSEM object.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasCalendarNameActive`
- `hasCalendarNamePassive`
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
ActivityCalendar:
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
      - ActivityCalendar
      description: NGSI-LD Entity type. It must be equal to 'ActivityCalendar'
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
    hasCalendarNameActive:
      type: string
      description: '[COSEM] User defined name identifying the active calendar (currently active), which is descriptive to the set of scripts activated by the object.'
      x-ngsi:
        type: Property
    hasCalendarNamePassive:
      type: string
      description: '[COSEM] User defined name identifying the passive calendar (will be activated), which is descriptive to the set of scripts activated by the object.'
      x-ngsi:
        type: Property
    hasActivatePassiveCalendarTime:
      type: string
      format: date-time
      description: '[COSEM] Defines the time when the passive calendar will be activated.'
      x-ngsi:
        type: Property
    hasActiveSeasonProfile:
      type: string
      format: uri
      description: '[COSEM] Contains a list of active season profiles. These season profiles form an active calendar.'
      x-ngsi:
        type: Relationship
    hasPassiveSeasonProfile:
      type: string
      format: uri
      description: '[COSEM] Contains a list of passive season profiles. These season profiles form a passive calendar.'
      x-ngsi:
        type: Relationship
    hasObis:
      type: string
      description: '[COSEM/IEC 62056] OBIS code uniquely identifying this activity calendar COSEM object.'
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4grid/ActivityCalendar. [COSEM] This class allows handling various tariff structures in the meter. This class provides a list of scheduled actions, following the classical way of calendar-based schedules by defining seasons, weeks, etc.
  required:
  - id
  - type
  - hasCalendarNameActive
  - hasCalendarNamePassive
  x-version: 0.0.1
  x-model-tags: SAREF4GRID,SmartGrid,Automation,Tariff,ActivityCalendar
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/ActivityCalendar/schema.json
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

#### ActivityCalendar NGSI-v2 key-values Example

Here is an example of a ActivityCalendar in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ActivityCalendar:001",
  "type": "ActivityCalendar",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "hasCalendarNameActive": "Contract1-Calendar-Active",
  "hasCalendarNamePassive": "Contract1-Calendar-Passive",
  "hasActivatePassiveCalendarTime": "2025-01-01T00:00:00Z",
  "hasActiveSeasonProfile": "urn:ngsi-ld:SeasonProfile:SeasonActive1",
  "hasPassiveSeasonProfile": "urn:ngsi-ld:SeasonProfile:SeasonPassive1",
  "hasObis": "0.0.13.0.0.255"
}
```

</details>

#### ActivityCalendar NGSI-v2 normalized Example

Here is an example of a ActivityCalendar in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ActivityCalendar:001",
  "type": "ActivityCalendar",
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
  "hasCalendarNameActive": {
    "type": "Text",
    "value": "Contract1-Calendar-Active"
  },
  "hasCalendarNamePassive": {
    "type": "Text",
    "value": "Contract1-Calendar-Passive"
  },
  "hasActivatePassiveCalendarTime": {
    "type": "DateTime",
    "value": "2025-01-01T00:00:00Z"
  },
  "hasActiveSeasonProfile": {
    "type": "URL",
    "value": "urn:ngsi-ld:SeasonProfile:SeasonActive1"
  },
  "hasPassiveSeasonProfile": {
    "type": "URL",
    "value": "urn:ngsi-ld:SeasonProfile:SeasonPassive1"
  },
  "hasObis": {
    "type": "Text",
    "value": "0.0.13.0.0.255"
  }
}
```

</details>

#### ActivityCalendar NGSI-LD key-values Example

Here is an example of a ActivityCalendar in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ActivityCalendar:001",
  "type": "ActivityCalendar",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "hasCalendarNameActive": "Contract1-Calendar-Active",
  "hasCalendarNamePassive": "Contract1-Calendar-Passive",
  "hasActivatePassiveCalendarTime": "2025-01-01T00:00:00Z",
  "hasActiveSeasonProfile": "urn:ngsi-ld:SeasonProfile:SeasonActive1",
  "hasPassiveSeasonProfile": "urn:ngsi-ld:SeasonProfile:SeasonPassive1",
  "hasObis": "0.0.13.0.0.255",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/ActivityCalendar/context.jsonld"
  ]
}
```

</details>

#### ActivityCalendar NGSI-LD normalized Example

Here is an example of a ActivityCalendar in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ActivityCalendar:001",
  "type": "ActivityCalendar",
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
  "hasCalendarNameActive": {
    "type": "Property",
    "value": "Contract1-Calendar-Active"
  },
  "hasCalendarNamePassive": {
    "type": "Property",
    "value": "Contract1-Calendar-Passive"
  },
  "hasActivatePassiveCalendarTime": {
    "type": "Property",
    "value": "2025-01-01T00:00:00Z"
  },
  "hasActiveSeasonProfile": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:SeasonProfile:SeasonActive1"
  },
  "hasPassiveSeasonProfile": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:SeasonProfile:SeasonPassive1"
  },
  "hasObis": {
    "type": "Property",
    "value": "0.0.13.0.0.255"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/ActivityCalendar/context.jsonld"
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

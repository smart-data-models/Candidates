<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SeasonProfile
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4grid)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4grid/SeasonProfile. [COSEM] This class represents a season which is defined by its starting date and a specific day profile to be executed.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SeasonProfile'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasSeasonProfileName[string]`: [COSEM] User defined name identifying the current season profile.
- `hasSeasonStart[date-time]`: [COSEM] Starting time of the season profile. The current season profile is terminated by the starting time of the next season.
- `hasDayProfile[uri]`: [COSEM] Day profile for every day of the week of a season.
- `hasMondayProfile[uri]`: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Monday of the season.
- `hasTuesdayProfile[uri]`: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Tuesday of the season.
- `hasWednesdayProfile[uri]`: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Wednesday of the season.
- `hasThursdayProfile[uri]`: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Thursday of the season.
- `hasFridayProfile[uri]`: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Friday of the season.
- `hasSaturdayProfile[uri]`: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Saturday of the season.
- `hasSundayProfile[uri]`: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Sunday of the season.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasFridayProfile`
- `hasMondayProfile`
- `hasSaturdayProfile`
- `hasSeasonProfileName`
- `hasSeasonStart`
- `hasSundayProfile`
- `hasThursdayProfile`
- `hasTuesdayProfile`
- `hasWednesdayProfile`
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
SeasonProfile:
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
      - SeasonProfile
      description: NGSI-LD Entity type. It must be equal to 'SeasonProfile'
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
    hasSeasonProfileName:
      type: string
      description: '[COSEM] User defined name identifying the current season profile.'
      x-ngsi:
        type: Property
    hasSeasonStart:
      type: string
      format: date-time
      description: '[COSEM] Starting time of the season profile. The current season profile is terminated by the starting time of the next season.'
      x-ngsi:
        type: Property
    hasDayProfile:
      type: string
      format: uri
      description: '[COSEM] Day profile for every day of the week of a season.'
      x-ngsi:
        type: Relationship
    hasMondayProfile:
      type: string
      format: uri
      description: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Monday of the season.
    hasTuesdayProfile:
      type: string
      format: uri
      description: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Tuesday of the season.
    hasWednesdayProfile:
      type: string
      format: uri
      description: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Wednesday of the season.
    hasThursdayProfile:
      type: string
      format: uri
      description: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Thursday of the season.
    hasFridayProfile:
      type: string
      format: uri
      description: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Friday of the season.
    hasSaturdayProfile:
      type: string
      format: uri
      description: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Saturday of the season.
    hasSundayProfile:
      type: string
      format: uri
      description: Relationship (sub-property of hasDayProfile). It defines the day profile valid each Sunday of the season.
  type: object
  description: https://saref.etsi.org/saref4grid/SeasonProfile. [COSEM] This class represents a season which is defined by its starting date and a specific day profile to be executed.
  required:
  - id
  - type
  - hasSeasonProfileName
  - hasSeasonStart
  - hasMondayProfile
  - hasTuesdayProfile
  - hasWednesdayProfile
  - hasThursdayProfile
  - hasFridayProfile
  - hasSaturdayProfile
  - hasSundayProfile
  x-version: 0.0.1
  x-model-tags: SAREF4GRID,SmartGrid,Automation,Tariff,ActivityCalendar
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/SeasonProfile/schema.json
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

#### SeasonProfile NGSI-v2 key-values Example

Here is an example of a SeasonProfile in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SeasonProfile:001",
  "type": "SeasonProfile",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "hasSeasonProfileName": "SeasonActive1",
  "hasSeasonStart": "2024-01-01T00:00:00Z",
  "hasDayProfile": "urn:ngsi-ld:DayProfile:WeekDay",
  "hasMondayProfile": "urn:ngsi-ld:DayProfile:WeekDay",
  "hasTuesdayProfile": "urn:ngsi-ld:DayProfile:WeekDay",
  "hasWednesdayProfile": "urn:ngsi-ld:DayProfile:WeekDay",
  "hasThursdayProfile": "urn:ngsi-ld:DayProfile:WeekDay",
  "hasFridayProfile": "urn:ngsi-ld:DayProfile:SpecialFriday1",
  "hasSaturdayProfile": "urn:ngsi-ld:DayProfile:WeekendDay",
  "hasSundayProfile": "urn:ngsi-ld:DayProfile:WeekendDay"
}
```

</details>

#### SeasonProfile NGSI-v2 normalized Example

Here is an example of a SeasonProfile in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SeasonProfile:001",
  "type": "SeasonProfile",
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
  "hasSeasonProfileName": {
    "type": "Text",
    "value": "SeasonActive1"
  },
  "hasSeasonStart": {
    "type": "DateTime",
    "value": "2024-01-01T00:00:00Z"
  },
  "hasDayProfile": {
    "type": "URL",
    "value": "urn:ngsi-ld:DayProfile:WeekDay"
  },
  "hasMondayProfile": {
    "type": "URL",
    "value": "urn:ngsi-ld:DayProfile:WeekDay"
  },
  "hasTuesdayProfile": {
    "type": "URL",
    "value": "urn:ngsi-ld:DayProfile:WeekDay"
  },
  "hasWednesdayProfile": {
    "type": "URL",
    "value": "urn:ngsi-ld:DayProfile:WeekDay"
  },
  "hasThursdayProfile": {
    "type": "URL",
    "value": "urn:ngsi-ld:DayProfile:WeekDay"
  },
  "hasFridayProfile": {
    "type": "URL",
    "value": "urn:ngsi-ld:DayProfile:SpecialFriday1"
  },
  "hasSaturdayProfile": {
    "type": "URL",
    "value": "urn:ngsi-ld:DayProfile:WeekendDay"
  },
  "hasSundayProfile": {
    "type": "URL",
    "value": "urn:ngsi-ld:DayProfile:WeekendDay"
  }
}
```

</details>

#### SeasonProfile NGSI-LD key-values Example

Here is an example of a SeasonProfile in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SeasonProfile:001",
  "type": "SeasonProfile",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "hasSeasonProfileName": "SeasonActive1",
  "hasSeasonStart": "2024-01-01T00:00:00Z",
  "hasDayProfile": "urn:ngsi-ld:DayProfile:WeekDay",
  "hasMondayProfile": "urn:ngsi-ld:DayProfile:WeekDay",
  "hasTuesdayProfile": "urn:ngsi-ld:DayProfile:WeekDay",
  "hasWednesdayProfile": "urn:ngsi-ld:DayProfile:WeekDay",
  "hasThursdayProfile": "urn:ngsi-ld:DayProfile:WeekDay",
  "hasFridayProfile": "urn:ngsi-ld:DayProfile:SpecialFriday1",
  "hasSaturdayProfile": "urn:ngsi-ld:DayProfile:WeekendDay",
  "hasSundayProfile": "urn:ngsi-ld:DayProfile:WeekendDay",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/SeasonProfile/context.jsonld"
  ]
}
```

</details>

#### SeasonProfile NGSI-LD normalized Example

Here is an example of a SeasonProfile in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SeasonProfile:001",
  "type": "SeasonProfile",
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
  "hasSeasonProfileName": {
    "type": "Property",
    "value": "SeasonActive1"
  },
  "hasSeasonStart": {
    "type": "Property",
    "value": "2024-01-01T00:00:00Z"
  },
  "hasDayProfile": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DayProfile:WeekDay"
  },
  "hasMondayProfile": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DayProfile:WeekDay"
  },
  "hasTuesdayProfile": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DayProfile:WeekDay"
  },
  "hasWednesdayProfile": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DayProfile:WeekDay"
  },
  "hasThursdayProfile": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DayProfile:WeekDay"
  },
  "hasFridayProfile": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DayProfile:SpecialFriday1"
  },
  "hasSaturdayProfile": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DayProfile:WeekendDay"
  },
  "hasSundayProfile": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DayProfile:WeekendDay"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/SeasonProfile/context.jsonld"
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

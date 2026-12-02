<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: TimeSeries
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/TimeSeries. An ordered sequence of data points of a quantity observed at spaced time intervals is referred to as a time series. Time series can be a result of prediction algorithm.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'TimeSeries'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasEffectivePeriod[string]`: This connects to the temporal entity which describes when (time interval) the quantity of this data point was, is, or will be in effect. This is the time interval which is covered by the forecast. This should be equivalent to the time interval covered by the time-series that express the forecast. ISO 8601 time interval (start/end).
- `hasUsage[string]`: This property provides the possibility to add some additional information about the usage of a data-point or time-series. For example, a data point or time series can be used as an upper limit, a lower limit, a baseline, a maximum versus minimum value, or a consumption versus a production value. Controlled vocabulary (Usage).
- `hasCreationTime[date-time]`: The time instant that defines the creation time of a data point or quantity or forecast or similar entities. This is not the same as the time at which the quantity is in effect. For example, if a temperature is forecasted today at 12:30 (creation time of the forecast) for the following day at 14:45 (time when the temperature is expected to be in effect), the this instant should be 12:30 of today. A creation time (instant). This is the point in time when the data point was created, which is not necessarily the time for which it is valid. In the case of soft-sensors or forecasters, a data point might have been created ahead of time, in the case of a direct observation a data point might created at its time of validity (or at the end of its validity time interval) and in the case of an archived value the data point might have been created after the fact.
- `hasTemporalResolution[string]`: The resolution is the distance between two observation timestamps. This only makes sense if the observations are equidistant. ISO 8601 duration (e.g. 'PT30M').
- `hasUpdateRate[string]`: The rate at which a data point or time-series or forecast or other data entity is being updated. If the time series gets regularly updated, then the time between two updates can be recorded here. ISO 8601 duration (e.g. 'PT30M').
- `hasDataPoint[uri]`: This relationship connects a time series to data point. Relationship to DataPoint.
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
TimeSeries:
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
      - TimeSeries
      description: NGSI-LD Entity type. It must be equal to 'TimeSeries'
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
    hasEffectivePeriod:
      type: string
      description: This connects to the temporal entity which describes when (time interval) the quantity of this data point was, is, or will be in effect. This is the time interval which is covered by the forecast. This should be equivalent to the time interval covered by the time-series that express the forecast. ISO 8601 time interval (start/end).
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
    hasCreationTime:
      type: string
      format: date-time
      description: The time instant that defines the creation time of a data point or quantity or forecast or similar entities. This is not the same as the time at which the quantity is in effect. For example, if a temperature is forecasted today at 12:30 (creation time of the forecast) for the following day at 14:45 (time when the temperature is expected to be in effect), the this instant should be 12:30 of today. A creation time (instant). This is the point in time when the data point was created, which is not necessarily the time for which it is valid. In the case of soft-sensors or forecasters, a data point might have been created ahead of time, in the case of a direct observation a data point might created at its time of validity (or at the end of its validity time interval) and in the case of an archived value the data point might have been created after the fact.
      x-ngsi:
        type: Property
    hasTemporalResolution:
      type: string
      description: The resolution is the distance between two observation timestamps. This only makes sense if the observations are equidistant. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    hasUpdateRate:
      type: string
      description: The rate at which a data point or time-series or forecast or other data entity is being updated. If the time series gets regularly updated, then the time between two updates can be recorded here. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
    hasDataPoint:
      type: string
      format: uri
      description: This relationship connects a time series to data point. Relationship to DataPoint.
      x-ngsi:
        type: Relationship
  type: object
  description: https://saref.etsi.org/saref4ener/TimeSeries. An ordered sequence of data points of a quantity observed at spaced time intervals is referred to as a time series. Time series can be a result of prediction algorithm.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,DataPointsTimeSeries
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/TimeSeries/schema.json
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

#### TimeSeries NGSI-v2 key-values Example

Here is an example of a TimeSeries in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TimeSeries:001",
  "type": "TimeSeries",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasEffectivePeriod": "example-hasEffectivePeriod",
  "hasUsage": "Consumption",
  "hasCreationTime": "2026-10-14T10:00:00Z",
  "hasTemporalResolution": "PT30M",
  "hasUpdateRate": "PT30M",
  "hasDataPoint": "urn:ngsi-ld:DataPoint:001"
}
```

</details>

#### TimeSeries NGSI-v2 normalized Example

Here is an example of a TimeSeries in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TimeSeries:001",
  "type": "TimeSeries",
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
  "hasEffectivePeriod": {
    "type": "Text",
    "value": "example-hasEffectivePeriod"
  },
  "hasUsage": {
    "type": "Text",
    "value": "Consumption"
  },
  "hasCreationTime": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasTemporalResolution": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasUpdateRate": {
    "type": "Text",
    "value": "PT30M"
  },
  "hasDataPoint": {
    "type": "URL",
    "value": "urn:ngsi-ld:DataPoint:001"
  }
}
```

</details>

#### TimeSeries NGSI-LD key-values Example

Here is an example of a TimeSeries in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TimeSeries:001",
  "type": "TimeSeries",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "hasEffectivePeriod": "example-hasEffectivePeriod",
  "hasUsage": "Consumption",
  "hasCreationTime": "2026-10-14T10:00:00Z",
  "hasTemporalResolution": "PT30M",
  "hasUpdateRate": "PT30M",
  "hasDataPoint": "urn:ngsi-ld:DataPoint:001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/TimeSeries/context.jsonld"
  ]
}
```

</details>

#### TimeSeries NGSI-LD normalized Example

Here is an example of a TimeSeries in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TimeSeries:001",
  "type": "TimeSeries",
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
  "hasEffectivePeriod": {
    "type": "Property",
    "value": "example-hasEffectivePeriod"
  },
  "hasUsage": {
    "type": "Property",
    "value": "Consumption"
  },
  "hasCreationTime": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasTemporalResolution": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasUpdateRate": {
    "type": "Property",
    "value": "PT30M"
  },
  "hasDataPoint": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DataPoint:001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/TimeSeries/context.jsonld"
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

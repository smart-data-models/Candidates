<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: TimeBasedTariff
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4watr)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4watr/TimeBasedTariff. A time-based tariff is a tariff that is based on time. Subclass of Tariff per the SAREF4WATR ontology; not a geo:Feature, so it has no location. Own properties: appliesTo, hasBillingPeriod, hasDuration, hasPeriod, hasBillingDate, hasStartTimestamp (repeated from Tariff), plus forAbsoluteTimeAtDay, forWeekDay, forDayInMonth.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'TimeBasedTariff'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `appliesTo[uri]`: The water meter to which this tariff applies. Maps to s4watr:appliesTo. Points to a WaterMeter entity.
- `hasBillingPeriod[string]`: The billing period of a tariff, as an ISO8601 duration (e.g. 'P1M' for monthly). Maps to s4watr:hasBillingPeriod. Model: [https://schema.org/Duration.](https://schema.org/Duration.)
- `hasDuration[string]`: The duration of a tariff, as an ISO8601 duration. Maps to s4watr:hasDuration. Model: [https://schema.org/Duration.](https://schema.org/Duration.)
- `hasPeriod[string]`: The period of a tariff, as an ISO8601 duration. Maps to s4watr:hasPeriod. Model: [https://schema.org/Duration.](https://schema.org/Duration.)
- `hasBillingDate[date-time]`: The billing date of a tariff. Maps to s4watr:hasBillingDate.
- `hasStartTimestamp[date-time]`: The start date and time of a tariff. Maps to s4watr:hasStartTimestamp.
- `forAbsoluteTimeAtDay[string]`: The time interval in each day for which this tariff is applied (e.g., 8:00 to 10:00), as an ISO8601 time interval. Maps to s4watr:forAbsoluteTimeAtDay.
- `forWeekDay[array]`: The day(s) of the week for which this tariff is applied (e.g., each Saturday and Sunday). Maps to s4watr:forWeekDay.
- `forDayInMonth[integer]`: The day of the month for which this tariff is applied (e.g., each 15th), lexically an xsd:gDay in the ontology. Maps to s4watr:forDayInMonth.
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
TimeBasedTariff:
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
      - TimeBasedTariff
      description: NGSI-LD Entity type. It must be equal to 'TimeBasedTariff'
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
    appliesTo:
      type: string
      format: uri
      description: The water meter to which this tariff applies. Maps to s4watr:appliesTo. Points to a WaterMeter entity.
      x-ngsi:
        type: Relationship
    hasBillingPeriod:
      type: string
      description: The billing period of a tariff, as an ISO8601 duration (e.g. 'P1M' for monthly). Maps to s4watr:hasBillingPeriod
      x-ngsi:
        type: Property
        model: https://schema.org/Duration.
    hasDuration:
      type: string
      description: The duration of a tariff, as an ISO8601 duration. Maps to s4watr:hasDuration
      x-ngsi:
        type: Property
        model: https://schema.org/Duration.
    hasPeriod:
      type: string
      description: The period of a tariff, as an ISO8601 duration. Maps to s4watr:hasPeriod
      x-ngsi:
        type: Property
        model: https://schema.org/Duration.
    hasBillingDate:
      type: string
      format: date-time
      description: The billing date of a tariff. Maps to s4watr:hasBillingDate.
      x-ngsi:
        type: Property
    hasStartTimestamp:
      type: string
      format: date-time
      description: The start date and time of a tariff. Maps to s4watr:hasStartTimestamp.
      x-ngsi:
        type: Property
    forAbsoluteTimeAtDay:
      type: string
      description: The time interval in each day for which this tariff is applied (e.g., 8:00 to 10:00), as an ISO8601 time interval. Maps to s4watr:forAbsoluteTimeAtDay.
      x-ngsi:
        type: Property
    forWeekDay:
      type: array
      description: The day(s) of the week for which this tariff is applied (e.g., each Saturday and Sunday). Maps to s4watr:forWeekDay.
      x-ngsi:
        type: Property
      items:
        type: string
        enum:
        - Monday
        - Tuesday
        - Wednesday
        - Thursday
        - Friday
        - Saturday
        - Sunday
    forDayInMonth:
      type: integer
      minimum: 1
      maximum: 31
      description: The day of the month for which this tariff is applied (e.g., each 15th), lexically an xsd:gDay in the ontology. Maps to s4watr:forDayInMonth.
      x-ngsi:
        type: Property
  type: object
  description: 'https://saref.etsi.org/saref4watr/TimeBasedTariff. A time-based tariff is a tariff that is based on time. Subclass of Tariff per the SAREF4WATR ontology; not a geo:Feature, so it has no location. Own properties: appliesTo, hasBillingPeriod, hasDuration, hasPeriod, hasBillingDate, hasStartTimestamp (repeated from Tariff), plus forAbsoluteTimeAtDay, forWeekDay, forDayInMonth.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4WATR,Water,Tariff
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/TimeBasedTariff/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4watr
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### TimeBasedTariff NGSI-v2 key-values Example

Here is an example of a TimeBasedTariff in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TimeBasedTariff:001",
  "type": "TimeBasedTariff",
  "dateCreated": "2026-01-01T00:00:00Z",
  "dateModified": "2026-01-01T00:00:00Z",
  "source": "https://saref.etsi.org/saref4watr/TimeBasedTariff",
  "dataProvider": "Acciona Agua",
  "appliesTo": "urn:ngsi-ld:WaterMeter:001",
  "hasBillingPeriod": "P1M",
  "hasDuration": "P1Y",
  "hasPeriod": "P1M",
  "hasBillingDate": "2026-01-01T00:00:00Z",
  "hasStartTimestamp": "2026-01-01T00:00:00Z",
  "forAbsoluteTimeAtDay": "08:00/10:00",
  "forWeekDay": ["Saturday", "Sunday"],
  "forDayInMonth": 15
}
```

</details>

#### TimeBasedTariff NGSI-v2 normalized Example

Here is an example of a TimeBasedTariff in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TimeBasedTariff:001",
  "type": "TimeBasedTariff",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-01-01T00:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4watr/TimeBasedTariff"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Acciona Agua"
  },
  "appliesTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:WaterMeter:001"
  },
  "hasBillingPeriod": {
    "type": "Text",
    "value": "P1M"
  },
  "hasDuration": {
    "type": "Text",
    "value": "P1Y"
  },
  "hasPeriod": {
    "type": "Text",
    "value": "P1M"
  },
  "hasBillingDate": {
    "type": "DateTime",
    "value": "2026-01-01T00:00:00Z"
  },
  "hasStartTimestamp": {
    "type": "DateTime",
    "value": "2026-01-01T00:00:00Z"
  },
  "forAbsoluteTimeAtDay": {
    "type": "Text",
    "value": "08:00/10:00"
  },
  "forWeekDay": {
    "type": "StructuredValue",
    "value": [
      "Saturday",
      "Sunday"
    ]
  },
  "forDayInMonth": {
    "type": "Number",
    "value": 15
  }
}
```

</details>

#### TimeBasedTariff NGSI-LD key-values Example

Here is an example of a TimeBasedTariff in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TimeBasedTariff:001",
  "type": "TimeBasedTariff",
  "dateCreated": "2026-01-01T00:00:00Z",
  "dateModified": "2026-01-01T00:00:00Z",
  "source": "https://saref.etsi.org/saref4watr/TimeBasedTariff",
  "dataProvider": "Acciona Agua",
  "appliesTo": "urn:ngsi-ld:WaterMeter:001",
  "hasBillingPeriod": "P1M",
  "hasDuration": "P1Y",
  "hasPeriod": "P1M",
  "hasBillingDate": "2026-01-01T00:00:00Z",
  "hasStartTimestamp": "2026-01-01T00:00:00Z",
  "forAbsoluteTimeAtDay": "08:00/10:00",
  "forWeekDay": [
    "Saturday",
    "Sunday"
  ],
  "forDayInMonth": 15,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/TimeBasedTariff/context.jsonld"
  ]
}
```

</details>

#### TimeBasedTariff NGSI-LD normalized Example

Here is an example of a TimeBasedTariff in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TimeBasedTariff:001",
  "type": "TimeBasedTariff",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-01-01T00:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4watr/TimeBasedTariff"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Acciona Agua"
  },
  "appliesTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:WaterMeter:001"
  },
  "hasBillingPeriod": {
    "type": "Property",
    "value": "P1M"
  },
  "hasDuration": {
    "type": "Property",
    "value": "P1Y"
  },
  "hasPeriod": {
    "type": "Property",
    "value": "P1M"
  },
  "hasBillingDate": {
    "type": "Property",
    "value": "2026-01-01T00:00:00Z"
  },
  "hasStartTimestamp": {
    "type": "Property",
    "value": "2026-01-01T00:00:00Z"
  },
  "forAbsoluteTimeAtDay": {
    "type": "Property",
    "value": "08:00/10:00"
  },
  "forWeekDay": {
    "type": "Property",
    "value": [
      "Saturday",
      "Sunday"
    ]
  },
  "forDayInMonth": {
    "type": "Property",
    "value": 15
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/TimeBasedTariff/context.jsonld"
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

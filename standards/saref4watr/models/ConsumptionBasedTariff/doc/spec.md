<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ConsumptionBasedTariff
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4watr)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4watr/ConsumptionBasedTariff. A consumption-based tariff is a tariff that is based on consumption. Subclass of Tariff per the SAREF4WATR ontology; not a geo:Feature, so it has no location. Own properties: appliesTo, hasBillingPeriod, hasDuration, hasPeriod, hasBillingDate, hasStartTimestamp (repeated from Tariff), plus forFinancialConsumption, forVolumeConsumption.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ConsumptionBasedTariff'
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
- `forFinancialConsumption[number]`: The financial consumption threshold related to this tariff (e.g., for prepaid tariffs). Maps to s4watr:forFinancialConsumption.
- `forVolumeConsumption[number]`: The volume consumption threshold (litres) related to this tariff (e.g., after consumption of 900 litres). Maps to s4watr:forVolumeConsumption.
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
ConsumptionBasedTariff:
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
      - ConsumptionBasedTariff
      description: NGSI-LD Entity type. It must be equal to 'ConsumptionBasedTariff'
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
    forFinancialConsumption:
      type: number
      description: The financial consumption threshold related to this tariff (e.g., for prepaid tariffs). Maps to s4watr:forFinancialConsumption.
      x-ngsi:
        type: Property
    forVolumeConsumption:
      type: number
      description: The volume consumption threshold (litres) related to this tariff (e.g., after consumption of 900 litres). Maps to s4watr:forVolumeConsumption.
      x-ngsi:
        type: Property
  type: object
  description: 'https://saref.etsi.org/saref4watr/ConsumptionBasedTariff. A consumption-based tariff is a tariff that is based on consumption. Subclass of Tariff per the SAREF4WATR ontology; not a geo:Feature, so it has no location. Own properties: appliesTo, hasBillingPeriod, hasDuration, hasPeriod, hasBillingDate, hasStartTimestamp (repeated from Tariff), plus forFinancialConsumption, forVolumeConsumption.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4WATR,Water,Tariff
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/ConsumptionBasedTariff/schema.json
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

#### ConsumptionBasedTariff NGSI-v2 key-values Example

Here is an example of a ConsumptionBasedTariff in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ConsumptionBasedTariff:001",
  "type": "ConsumptionBasedTariff",
  "dateCreated": "2026-01-01T00:00:00Z",
  "dateModified": "2026-01-01T00:00:00Z",
  "source": "https://saref.etsi.org/saref4watr/ConsumptionBasedTariff",
  "dataProvider": "Canal de Isabel II",
  "appliesTo": "urn:ngsi-ld:WaterMeter:001",
  "hasBillingPeriod": "P1M",
  "hasDuration": "P1Y",
  "hasPeriod": "P1M",
  "hasBillingDate": "2026-01-01T00:00:00Z",
  "hasStartTimestamp": "2026-01-01T00:00:00Z",
  "forFinancialConsumption": 50.0,
  "forVolumeConsumption": 900
}
```

</details>

#### ConsumptionBasedTariff NGSI-v2 normalized Example

Here is an example of a ConsumptionBasedTariff in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ConsumptionBasedTariff:001",
  "type": "ConsumptionBasedTariff",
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
    "value": "https://saref.etsi.org/saref4watr/ConsumptionBasedTariff"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Canal de Isabel II"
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
  "forFinancialConsumption": {
    "type": "Number",
    "value": 50.0
  },
  "forVolumeConsumption": {
    "type": "Number",
    "value": 900
  }
}
```

</details>

#### ConsumptionBasedTariff NGSI-LD key-values Example

Here is an example of a ConsumptionBasedTariff in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ConsumptionBasedTariff:001",
  "type": "ConsumptionBasedTariff",
  "dateCreated": "2026-01-01T00:00:00Z",
  "dateModified": "2026-01-01T00:00:00Z",
  "source": "https://saref.etsi.org/saref4watr/ConsumptionBasedTariff",
  "dataProvider": "Canal de Isabel II",
  "appliesTo": "urn:ngsi-ld:WaterMeter:001",
  "hasBillingPeriod": "P1M",
  "hasDuration": "P1Y",
  "hasPeriod": "P1M",
  "hasBillingDate": "2026-01-01T00:00:00Z",
  "hasStartTimestamp": "2026-01-01T00:00:00Z",
  "forFinancialConsumption": 50.0,
  "forVolumeConsumption": 900,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/ConsumptionBasedTariff/context.jsonld"
  ]
}
```

</details>

#### ConsumptionBasedTariff NGSI-LD normalized Example

Here is an example of a ConsumptionBasedTariff in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ConsumptionBasedTariff:001",
  "type": "ConsumptionBasedTariff",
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
    "object": "https://saref.etsi.org/saref4watr/ConsumptionBasedTariff"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Canal de Isabel II"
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
  "forFinancialConsumption": {
    "type": "Property",
    "value": 50.0
  },
  "forVolumeConsumption": {
    "type": "Property",
    "value": 900
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/ConsumptionBasedTariff/context.jsonld"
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

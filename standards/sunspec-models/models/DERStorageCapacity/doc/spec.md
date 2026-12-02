<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DERStorageCapacity
==========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **DER Storage Capacity. DER storage capacity. SunSpec Information Model 713 (DERStorageCapacity), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:DERStorageCapacity:&lt;Mn&gt;-&lt;SN&gt; (manufacturer and serial number of the device).
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DERStorageCapacity'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `refCommon[uri]`: The `common` entity (SunSpec model 1: manufacturer, model, serial number) of the device that exposes this SunSpec model. Not a SunSpec point (Smart Data Models addition): in SunSpec all models of a device are read from the same Modbus map, whose first model is always model 1. Model: [https://schema.org/URL](https://schema.org/URL)
- `dateObserved[date-time]`: Date and time when the values of this SunSpec model were read from the device. Not a SunSpec point (Smart Data Models addition): SunSpec models carry no timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `WHRtg[number]`: Energy Rating. Energy rating of the DER storage. SunSpec type uint16 with scale factor WH_SF; the value is given already scaled (register value x 10^WH_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#WHRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#WHRtg)
- `WHAvail[number]`: Energy Available. Energy available of the DER storage (WHAvail = WHRtg * SoC * SoH). SunSpec type uint16 with scale factor WH_SF; the value is given already scaled (register value x 10^WH_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#WHAvail](https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#WHAvail)
- `SoC[number]`: State of Charge. State of charge of the DER storage. SOC shall be fixed to 0% for DER without storage capabilities. SunSpec type uint16 with scale factor Pct_SF; the value is given already scaled (register value x 10^Pct_SF). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#SoC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#SoC)
- `SoH[number]`: State of Health. State of health of the DER storage. SunSpec type uint16 with scale factor Pct_SF; the value is given already scaled (register value x 10^Pct_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#SoH](https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#SoH)
- `Sta[string]`: Status. Storage status. Values are the SunSpec symbol names (OK=0, WARNING=1, ERROR=2). SunSpec type enum16. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#Sta](https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#Sta)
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
DERStorageCapacity:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:DERStorageCapacity:<Mn>-<SN> (manufacturer and serial number of the device).'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - DERStorageCapacity
      description: NGSI-LD Entity type. It must be equal to 'DERStorageCapacity'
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
    refCommon:
      type: string
      format: uri
      description: 'The `common` entity (SunSpec model 1: manufacturer, model, serial number) of the device that exposes this SunSpec model. Not a SunSpec point (Smart Data Models addition): in SunSpec all models of a device are read from the same Modbus map, whose first model is always model 1.'
      x-ngsi:
        type: Relationship
        model: https://schema.org/URL
    dateObserved:
      type: string
      format: date-time
      description: 'Date and time when the values of this SunSpec model were read from the device. Not a SunSpec point (Smart Data Models addition): SunSpec models carry no timestamp.'
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    WHRtg:
      type: number
      description: Energy Rating. Energy rating of the DER storage. SunSpec type uint16 with scale factor WH_SF; the value is given already scaled (register value x 10^WH_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#WHRtg
        units: WH
    WHAvail:
      type: number
      description: Energy Available. Energy available of the DER storage (WHAvail = WHRtg * SoC * SoH). SunSpec type uint16 with scale factor WH_SF; the value is given already scaled (register value x 10^WH_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#WHAvail
        units: WH
    SoC:
      type: number
      description: 'State of Charge. State of charge of the DER storage. SOC shall be fixed to 0% for DER without storage capabilities. SunSpec type uint16 with scale factor Pct_SF; the value is given already scaled (register value x 10^Pct_SF). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#SoC
        units: Pct
    SoH:
      type: number
      description: State of Health. State of health of the DER storage. SunSpec type uint16 with scale factor Pct_SF; the value is given already scaled (register value x 10^Pct_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#SoH
        units: Pct
    Sta:
      type: string
      enum:
      - OK
      - WARNING
      - ERROR
      description: Status. Storage status. Values are the SunSpec symbol names (OK=0, WARNING=1, ERROR=2). SunSpec type enum16.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_713.json#Sta
  type: object
  description: DER Storage Capacity. DER storage capacity. SunSpec Information Model 713 (DERStorageCapacity), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SunSpec,DER,Solar,PV,Inverter,Modbus,IEEE1547
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/DERStorageCapacity/schema.json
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

#### DERStorageCapacity NGSI-v2 key-values Example

Here is an example of a DERStorageCapacity in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERStorageCapacity:ExampleSolar-EXS10K3P000123",
  "type": "DERStorageCapacity",
  "refCommon": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "dateObserved": "2026-11-12T12:15:00Z",
  "WHRtg": 10240,
  "WHAvail": 6550,
  "SoC": 66.5,
  "SoH": 98,
  "Sta": "OK",
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
}
```

</details>

#### DERStorageCapacity NGSI-v2 normalized Example

Here is an example of a DERStorageCapacity in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERStorageCapacity:ExampleSolar-EXS10K3P000123",
  "type": "DERStorageCapacity",
  "refCommon": {
    "type": "URL",
    "value": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123"
  },
  "dateObserved": {
    "type": "DateTime",
    "value": "2026-11-12T12:15:00Z"
  },
  "WHRtg": {
    "type": "Number",
    "value": 10240
  },
  "WHAvail": {
    "type": "Number",
    "value": 6550
  },
  "SoC": {
    "type": "Number",
    "value": 66.5
  },
  "SoH": {
    "type": "Number",
    "value": 98
  },
  "Sta": {
    "type": "Text",
    "value": "OK"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
  }
}
```

</details>

#### DERStorageCapacity NGSI-LD key-values Example

Here is an example of a DERStorageCapacity in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERStorageCapacity:ExampleSolar-EXS10K3P000123",
  "type": "DERStorageCapacity",
  "refCommon": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "dateObserved": "2026-11-12T12:15:00Z",
  "WHRtg": 10240,
  "WHAvail": 6550,
  "SoC": 66.5,
  "SoH": 98,
  "Sta": "OK",
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/DERStorageCapacity/context.jsonld"
  ]
}
```

</details>

#### DERStorageCapacity NGSI-LD normalized Example

Here is an example of a DERStorageCapacity in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERStorageCapacity:ExampleSolar-EXS10K3P000123",
  "type": "DERStorageCapacity",
  "refCommon": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123"
  },
  "dateObserved": {
    "type": "Property",
    "value": "2026-11-12T12:15:00Z"
  },
  "WHRtg": {
    "type": "Property",
    "value": 10240
  },
  "WHAvail": {
    "type": "Property",
    "value": 6550
  },
  "SoC": {
    "type": "Property",
    "value": 66.5
  },
  "SoH": {
    "type": "Property",
    "value": 98
  },
  "Sta": {
    "type": "Property",
    "value": "OK"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/DERStorageCapacity/context.jsonld"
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

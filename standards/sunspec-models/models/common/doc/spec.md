<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: common
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Common. All SunSpec compliant devices must include this as the first model. SunSpec Information Model 1 (common), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:common:&lt;Mn&gt;-&lt;SN&gt; (manufacturer and serial number of the device).
- `type[string]`: NGSI-LD Entity type. It must be equal to 'common'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `Mn[string]`: Manufacturer. Well known value registered with SunSpec for compliance. SunSpec type string. Static value (does not change during operation). Mandatory in SunSpec. Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#Mn](https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#Mn)
- `Md[string]`: Model. Manufacturer specific value (32 chars). SunSpec type string. Static value (does not change during operation). Mandatory in SunSpec. Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#Md](https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#Md)
- `Opt[string]`: Options. Manufacturer specific value (16 chars). SunSpec type string. Static value (does not change during operation). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#Opt](https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#Opt)
- `Vr[string]`: Version. Manufacturer specific value (16 chars). SunSpec type string. Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#Vr](https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#Vr)
- `SN[string]`: Serial Number. Manufacturer specific value (32 chars). SunSpec type string. Static value (does not change during operation). Mandatory in SunSpec. Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#SN](https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#SN)
- `DA[integer]`: Device Address. Modbus device address. This point is mandatory for all SunSpec RTU devices and, for those devices, they must support values from 1-247. SunSpec type uint16. Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#DA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#DA)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `Md`
- `Mn`
- `SN`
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
common:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:common:<Mn>-<SN> (manufacturer and serial number of the device).'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - common
      description: NGSI-LD Entity type. It must be equal to 'common'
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
    Mn:
      type: string
      maxLength: 32
      description: 'Manufacturer. Well known value registered with SunSpec for compliance. SunSpec type string. Static value (does not change during operation). Mandatory in SunSpec. Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#Mn
    Md:
      type: string
      maxLength: 32
      description: 'Model. Manufacturer specific value (32 chars). SunSpec type string. Static value (does not change during operation). Mandatory in SunSpec. Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#Md
    Opt:
      type: string
      maxLength: 16
      description: Options. Manufacturer specific value (16 chars). SunSpec type string. Static value (does not change during operation).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#Opt
    Vr:
      type: string
      maxLength: 16
      description: 'Version. Manufacturer specific value (16 chars). SunSpec type string. Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#Vr
    SN:
      type: string
      maxLength: 32
      description: 'Serial Number. Manufacturer specific value (32 chars). SunSpec type string. Static value (does not change during operation). Mandatory in SunSpec. Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#SN
    DA:
      type: integer
      description: Device Address. Modbus device address. This point is mandatory for all SunSpec RTU devices and, for those devices, they must support values from 1-247. SunSpec type uint16. Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_1.json#DA
  type: object
  description: Common. All SunSpec compliant devices must include this as the first model. SunSpec Information Model 1 (common), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.
  required:
  - id
  - type
  - Mn
  - Md
  - SN
  x-version: 0.0.1
  x-model-tags: SunSpec,DER,Solar,PV,Inverter,Modbus,IEEE1547
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/common/schema.json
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

#### common NGSI-v2 key-values Example

Here is an example of a common in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "type": "common",
  "Mn": "ExampleSolar",
  "Md": "HYB-10K-3P",
  "Opt": "BAT",
  "Vr": "2.4.1",
  "SN": "EXS10K3P000123",
  "DA": 1,
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
}
```

</details>

#### common NGSI-v2 normalized Example

Here is an example of a common in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "type": "common",
  "Mn": {
    "type": "Text",
    "value": "ExampleSolar"
  },
  "Md": {
    "type": "Text",
    "value": "HYB-10K-3P"
  },
  "Opt": {
    "type": "Text",
    "value": "BAT"
  },
  "Vr": {
    "type": "Text",
    "value": "2.4.1"
  },
  "SN": {
    "type": "Text",
    "value": "EXS10K3P000123"
  },
  "DA": {
    "type": "Number",
    "value": 1
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
  }
}
```

</details>

#### common NGSI-LD key-values Example

Here is an example of a common in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "type": "common",
  "Mn": "ExampleSolar",
  "Md": "HYB-10K-3P",
  "Opt": "BAT",
  "Vr": "2.4.1",
  "SN": "EXS10K3P000123",
  "DA": 1,
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/common/context.jsonld"
  ]
}
```

</details>

#### common NGSI-LD normalized Example

Here is an example of a common in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "type": "common",
  "Mn": {
    "type": "Property",
    "value": "ExampleSolar"
  },
  "Md": {
    "type": "Property",
    "value": "HYB-10K-3P"
  },
  "Opt": {
    "type": "Property",
    "value": "BAT"
  },
  "Vr": {
    "type": "Property",
    "value": "2.4.1"
  },
  "SN": {
    "type": "Property",
    "value": "EXS10K3P000123"
  },
  "DA": {
    "type": "Property",
    "value": 1
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/common/context.jsonld"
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

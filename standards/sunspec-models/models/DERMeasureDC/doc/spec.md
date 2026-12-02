<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DERMeasureDC
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **DER DC Measurement. DER DC measurement. SunSpec Information Model 714 (DERMeasureDC), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:DERMeasureDC:&lt;Mn&gt;-&lt;SN&gt; (manufacturer and serial number of the device).
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DERMeasureDC'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `refCommon[uri]`: The `common` entity (SunSpec model 1: manufacturer, model, serial number) of the device that exposes this SunSpec model. Not a SunSpec point (Smart Data Models addition): in SunSpec all models of a device are read from the same Modbus map, whose first model is always model 1. Model: [https://schema.org/URL](https://schema.org/URL)
- `dateObserved[date-time]`: Date and time when the values of this SunSpec model were read from the device. Not a SunSpec point (Smart Data Models addition): SunSpec models carry no timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `PrtAlrms[integer]`: Port Alarms. Bitfield of ports with active alarms. Bit is 1 if port has an active alarm. Bit 0 is first port. Bitfield without SunSpec symbols: the raw integer value of the bitfield. SunSpec type bitfield32. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#PrtAlrms](https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#PrtAlrms)
- `NPrt[integer]`: Number Of Ports. Number of DC ports. SunSpec type uint16. Static value (does not change during operation). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#NPrt](https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#NPrt)
- `DCA[number]`: DC Current. Total DC current for all ports. SunSpec type int16 with scale factor DCA_SF; the value is given already scaled (register value x 10^DCA_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#DCA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#DCA)
- `DCW[number]`: DC Power. Total DC power for all ports. SunSpec type int16 with scale factor DCW_SF; the value is given already scaled (register value x 10^DCW_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#DCW](https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#DCW)
- `DCWhInj[number]`: DC Energy Injected. Total cumulative DC energy injected for all ports. SunSpec type uint64 with scale factor DCWH_SF; the value is given already scaled (register value x 10^DCWH_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#DCWhInj](https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#DCWhInj)
- `DCWhAbs[number]`: DC Energy Absorbed. Total cumulative DC energy absorbed for all ports. SunSpec type uint64 with scale factor DCWH_SF; the value is given already scaled (register value x 10^DCWH_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#DCWhAbs](https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#DCWhAbs)
- `Prt[array]`: Prt. SunSpec repeating group (count: NPrt); each array item is one repetition, with the same point names as in SunSpec; values are given already scaled. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#Prt](https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#Prt)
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
DERMeasureDC:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:DERMeasureDC:<Mn>-<SN> (manufacturer and serial number of the device).'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - DERMeasureDC
      description: NGSI-LD Entity type. It must be equal to 'DERMeasureDC'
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
    PrtAlrms:
      type: integer
      minimum: 0
      description: 'Port Alarms. Bitfield of ports with active alarms. Bit is 1 if port has an active alarm. Bit 0 is first port. Bitfield without SunSpec symbols: the raw integer value of the bitfield. SunSpec type bitfield32.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#PrtAlrms
    NPrt:
      type: integer
      description: Number Of Ports. Number of DC ports. SunSpec type uint16. Static value (does not change during operation).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#NPrt
    DCA:
      type: number
      description: DC Current. Total DC current for all ports. SunSpec type int16 with scale factor DCA_SF; the value is given already scaled (register value x 10^DCA_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#DCA
        units: A
    DCW:
      type: number
      description: DC Power. Total DC power for all ports. SunSpec type int16 with scale factor DCW_SF; the value is given already scaled (register value x 10^DCW_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#DCW
        units: W
    DCWhInj:
      type: number
      description: DC Energy Injected. Total cumulative DC energy injected for all ports. SunSpec type uint64 with scale factor DCWH_SF; the value is given already scaled (register value x 10^DCWH_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#DCWhInj
        units: Wh
    DCWhAbs:
      type: number
      description: DC Energy Absorbed. Total cumulative DC energy absorbed for all ports. SunSpec type uint64 with scale factor DCWH_SF; the value is given already scaled (register value x 10^DCWH_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#DCWhAbs
        units: Wh
    Prt:
      type: array
      items:
        type: object
        properties:
          PrtTyp:
            type: string
            enum:
            - PV
            - ESS
            - EV
            - INJ
            - ABS
            - BIDIR
            - DC_DC
            description: Port Type. Values are the SunSpec symbol names (PV=0, ESS=1, EV=2, INJ=3, ABS=4, BIDIR=5, DC_DC=6). SunSpec type enum16.
          ID:
            type: integer
            description: Port ID. SunSpec type uint16.
          IDStr:
            type: string
            maxLength: 16
            description: Port ID String. SunSpec type string.
          DCA:
            type: number
            description: DC Current. DC current for the port. SunSpec type int16 with scale factor DCA_SF; the value is given already scaled (register value x 10^DCA_SF).
            x-ngsi:
              units: A
          DCV:
            type: number
            description: DC Voltage. DC voltage for the port. SunSpec type uint16 with scale factor DCV_SF; the value is given already scaled (register value x 10^DCV_SF).
            x-ngsi:
              units: V
          DCW:
            type: number
            description: DC Power. DC power for the port. SunSpec type int16 with scale factor DCW_SF; the value is given already scaled (register value x 10^DCW_SF).
            x-ngsi:
              units: W
          DCWhInj:
            type: number
            description: DC Energy Injected. Total cumulative DC energy injected for the port. SunSpec type uint64 with scale factor DCWH_SF; the value is given already scaled (register value x 10^DCWH_SF).
            x-ngsi:
              units: Wh
          DCWhAbs:
            type: number
            description: DC Energy Absorbed. Total cumulative DC energy absorbed for the port. SunSpec type uint64 with scale factor DCWH_SF; the value is given already scaled (register value x 10^DCWH_SF).
            x-ngsi:
              units: Wh
          Tmp:
            type: number
            description: DC Port Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF).
            x-ngsi:
              units: C
          DCSta:
            type: string
            enum:
            - 'OFF'
            - 'ON'
            - WARNING
            - ERROR
            description: DC Port Status. Values are the SunSpec symbol names (OFF=0, ON=1, WARNING=2, ERROR=3). SunSpec type enum16.
          DCAlrm:
            type: array
            uniqueItems: true
            items:
              type: string
              enum:
              - GROUND_FAULT
              - INPUT_OVER_VOLTAGE
              - DC_DISCONNECT
              - CABINET_OPEN
              - MANUAL_SHUTDOWN
              - OVER_TEMP
              - BLOWN_FUSE
              - UNDER_TEMP
              - MEMORY_LOSS
              - ARC_DETECTION
              - RESERVED
              - TEST_FAILED
              - INPUT_UNDER_VOLTAGE
              - INPUT_OVER_CURRENT
            description: 'DC Port Alarm. Bitfield: the array lists the names of the bits that are set (GROUND_FAULT=bit 0, INPUT_OVER_VOLTAGE=bit 1, DC_DISCONNECT=bit 3, CABINET_OPEN=bit 5, MANUAL_SHUTDOWN=bit 6, OVER_TEMP=bit 7, BLOWN_FUSE=bit 12, UNDER_TEMP=bit 13, MEMORY_LOSS=bit 14, ARC_DETECTION=bit 15, RESERVED=bit 19, TEST_FAILED=bit 20, INPUT_UNDER_VOLTAGE=bit 21, INPUT_OVER_CURRENT=bit 22); an empty array means no bit set. SunSpec type bitfield32.'
      description: 'Prt. SunSpec repeating group (count: NPrt); each array item is one repetition, with the same point names as in SunSpec; values are given already scaled.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_714.json#Prt
  type: object
  description: DER DC Measurement. DER DC measurement. SunSpec Information Model 714 (DERMeasureDC), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SunSpec,DER,Solar,PV,Inverter,Modbus,IEEE1547
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/DERMeasureDC/schema.json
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

#### DERMeasureDC NGSI-v2 key-values Example

Here is an example of a DERMeasureDC in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERMeasureDC:ExampleSolar-EXS10K3P000123",
  "type": "DERMeasureDC",
  "refCommon": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "dateObserved": "2026-11-12T12:15:00Z",
  "PrtAlrms": 0,
  "NPrt": 3,
  "DCW": 6528,
  "DCWhInj": 21260800,
  "DCWhAbs": 3120500,
  "Prt": [
    {
      "PrtTyp": "PV",
      "ID": 1,
      "IDStr": "PV1",
      "DCA": 9.8,
      "DCV": 381.2,
      "DCW": 3736,
      "DCWhInj": 11420300,
      "DCWhAbs": 0,
      "DCSta": "ON",
      "DCAlrm": []
    },
    {
      "PrtTyp": "PV",
      "ID": 2,
      "IDStr": "PV2",
      "DCA": 9.6,
      "DCV": 364.8,
      "DCW": 3502,
      "DCWhInj": 10935700,
      "DCWhAbs": 0,
      "DCSta": "ON",
      "DCAlrm": []
    },
    {
      "PrtTyp": "ESS",
      "ID": 3,
      "IDStr": "BAT1",
      "DCA": -1.4,
      "DCV": 507.1,
      "DCW": -710,
      "DCWhInj": 2904800,
      "DCWhAbs": 3120500,
      "Tmp": 24.5,
      "DCSta": "ON",
      "DCAlrm": []
    }
  ],
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
}
```

</details>

#### DERMeasureDC NGSI-v2 normalized Example

Here is an example of a DERMeasureDC in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERMeasureDC:ExampleSolar-EXS10K3P000123",
  "type": "DERMeasureDC",
  "refCommon": {
    "type": "URL",
    "value": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123"
  },
  "dateObserved": {
    "type": "DateTime",
    "value": "2026-11-12T12:15:00Z"
  },
  "PrtAlrms": {
    "type": "Number",
    "value": 0
  },
  "NPrt": {
    "type": "Number",
    "value": 3
  },
  "DCW": {
    "type": "Number",
    "value": 6528
  },
  "DCWhInj": {
    "type": "Number",
    "value": 21260800
  },
  "DCWhAbs": {
    "type": "Number",
    "value": 3120500
  },
  "Prt": {
    "type": "StructuredValue",
    "value": [
      {
        "PrtTyp": "PV",
        "ID": 1,
        "IDStr": "PV1",
        "DCA": 9.8,
        "DCV": 381.2,
        "DCW": 3736,
        "DCWhInj": 11420300,
        "DCWhAbs": 0,
        "DCSta": "ON",
        "DCAlrm": []
      },
      {
        "PrtTyp": "PV",
        "ID": 2,
        "IDStr": "PV2",
        "DCA": 9.6,
        "DCV": 364.8,
        "DCW": 3502,
        "DCWhInj": 10935700,
        "DCWhAbs": 0,
        "DCSta": "ON",
        "DCAlrm": []
      },
      {
        "PrtTyp": "ESS",
        "ID": 3,
        "IDStr": "BAT1",
        "DCA": -1.4,
        "DCV": 507.1,
        "DCW": -710,
        "DCWhInj": 2904800,
        "DCWhAbs": 3120500,
        "Tmp": 24.5,
        "DCSta": "ON",
        "DCAlrm": []
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
  }
}
```

</details>

#### DERMeasureDC NGSI-LD key-values Example

Here is an example of a DERMeasureDC in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERMeasureDC:ExampleSolar-EXS10K3P000123",
  "type": "DERMeasureDC",
  "refCommon": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "dateObserved": "2026-11-12T12:15:00Z",
  "PrtAlrms": 0,
  "NPrt": 3,
  "DCW": 6528,
  "DCWhInj": 21260800,
  "DCWhAbs": 3120500,
  "Prt": [
    {
      "PrtTyp": "PV",
      "ID": 1,
      "IDStr": "PV1",
      "DCA": 9.8,
      "DCV": 381.2,
      "DCW": 3736,
      "DCWhInj": 11420300,
      "DCWhAbs": 0,
      "DCSta": "ON",
      "DCAlrm": []
    },
    {
      "PrtTyp": "PV",
      "ID": 2,
      "IDStr": "PV2",
      "DCA": 9.6,
      "DCV": 364.8,
      "DCW": 3502,
      "DCWhInj": 10935700,
      "DCWhAbs": 0,
      "DCSta": "ON",
      "DCAlrm": []
    },
    {
      "PrtTyp": "ESS",
      "ID": 3,
      "IDStr": "BAT1",
      "DCA": -1.4,
      "DCV": 507.1,
      "DCW": -710,
      "DCWhInj": 2904800,
      "DCWhAbs": 3120500,
      "Tmp": 24.5,
      "DCSta": "ON",
      "DCAlrm": []
    }
  ],
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/DERMeasureDC/context.jsonld"
  ]
}
```

</details>

#### DERMeasureDC NGSI-LD normalized Example

Here is an example of a DERMeasureDC in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERMeasureDC:ExampleSolar-EXS10K3P000123",
  "type": "DERMeasureDC",
  "refCommon": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123"
  },
  "dateObserved": {
    "type": "Property",
    "value": "2026-11-12T12:15:00Z"
  },
  "PrtAlrms": {
    "type": "Property",
    "value": 0
  },
  "NPrt": {
    "type": "Property",
    "value": 3
  },
  "DCW": {
    "type": "Property",
    "value": 6528
  },
  "DCWhInj": {
    "type": "Property",
    "value": 21260800
  },
  "DCWhAbs": {
    "type": "Property",
    "value": 3120500
  },
  "Prt": {
    "type": "Property",
    "value": [
      {
        "PrtTyp": "PV",
        "ID": 1,
        "IDStr": "PV1",
        "DCA": 9.8,
        "DCV": 381.2,
        "DCW": 3736,
        "DCWhInj": 11420300,
        "DCWhAbs": 0,
        "DCSta": "ON",
        "DCAlrm": []
      },
      {
        "PrtTyp": "PV",
        "ID": 2,
        "IDStr": "PV2",
        "DCA": 9.6,
        "DCV": 364.8,
        "DCW": 3502,
        "DCWhInj": 10935700,
        "DCWhAbs": 0,
        "DCSta": "ON",
        "DCAlrm": []
      },
      {
        "PrtTyp": "ESS",
        "ID": 3,
        "IDStr": "BAT1",
        "DCA": -1.4,
        "DCV": 507.1,
        "DCW": -710,
        "DCWhInj": 2904800,
        "DCWhAbs": 3120500,
        "Tmp": 24.5,
        "DCSta": "ON",
        "DCAlrm": []
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/DERMeasureDC/context.jsonld"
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

<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: inverter_three_phase
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Inverter (Three Phase). Include this model for three phase inverter monitoring. SunSpec Information Model 103 (inverter_three_phase), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:inverter_three_phase:&lt;Mn&gt;-&lt;SN&gt; (manufacturer and serial number of the device).
- `type[string]`: NGSI-LD Entity type. It must be equal to 'inverter_three_phase'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `refCommon[uri]`: The `common` entity (SunSpec model 1: manufacturer, model, serial number) of the device that exposes this SunSpec model. Not a SunSpec point (Smart Data Models addition): in SunSpec all models of a device are read from the same Modbus map, whose first model is always model 1. Model: [https://schema.org/URL](https://schema.org/URL)
- `dateObserved[date-time]`: Date and time when the values of this SunSpec model were read from the device. Not a SunSpec point (Smart Data Models addition): SunSpec models carry no timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `A[number]`: Amps. AC Current. Sum of active phases. SunSpec type uint16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#A](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#A)
- `AphA[number]`: Amps PhaseA. Phase A Current. Connected Phase. SunSpec type uint16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#AphA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#AphA)
- `AphB[number]`: Amps PhaseB. Phase B Current. Connected Phase. SunSpec type uint16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#AphB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#AphB)
- `AphC[number]`: Amps PhaseC. Phase C Current. Connected Phase. SunSpec type uint16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#AphC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#AphC)
- `PPVphAB[number]`: Phase Voltage AB. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PPVphAB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PPVphAB)
- `PPVphBC[number]`: Phase Voltage BC. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PPVphBC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PPVphBC)
- `PPVphCA[number]`: Phase Voltage CA. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PPVphCA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PPVphCA)
- `PhVphA[number]`: Phase Voltage AN. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PhVphA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PhVphA)
- `PhVphB[number]`: Phase Voltage BN. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PhVphB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PhVphB)
- `PhVphC[number]`: Phase Voltage CN. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PhVphC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PhVphC)
- `W[number]`: Watts. AC Power. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#W](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#W)
- `Hz[number]`: Hz. Line Frequency. SunSpec type uint16 with scale factor Hz_SF; the value is given already scaled (register value x 10^Hz_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#Hz](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#Hz)
- `VA[number]`: VA. AC Apparent Power. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#VA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#VA)
- `VAr[number]`: VAr. AC Reactive Power. SunSpec type int16 with scale factor VAr_SF; the value is given already scaled (register value x 10^VAr_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#VAr](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#VAr)
- `PF[number]`: PF. AC Power Factor. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PF](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PF)
- `WH[number]`: WattHours. AC Energy. SunSpec type acc32 with scale factor WH_SF; the value is given already scaled (register value x 10^WH_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#WH](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#WH)
- `DCA[number]`: DC Amps. DC Current. SunSpec type uint16 with scale factor DCA_SF; the value is given already scaled (register value x 10^DCA_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#DCA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#DCA)
- `DCV[number]`: DC Voltage. SunSpec type uint16 with scale factor DCV_SF; the value is given already scaled (register value x 10^DCV_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#DCV](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#DCV)
- `DCW[number]`: DC Watts. DC Power. SunSpec type int16 with scale factor DCW_SF; the value is given already scaled (register value x 10^DCW_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#DCW](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#DCW)
- `TmpCab[number]`: Cabinet Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#TmpCab](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#TmpCab)
- `TmpSnk[number]`: Heat Sink Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#TmpSnk](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#TmpSnk)
- `TmpTrns[number]`: Transformer Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#TmpTrns](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#TmpTrns)
- `TmpOt[number]`: Other Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#TmpOt](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#TmpOt)
- `St[string]`: Operating State. Values are the SunSpec symbol names (OFF=1, SLEEPING=2, STARTING=3, MPPT=4, THROTTLED=5, SHUTTING_DOWN=6, FAULT=7, STANDBY=8). SunSpec type enum16. Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#St](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#St)
- `StVnd[integer]`: Vendor Operating State. Vendor specific operating state code. SunSpec type enum16. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#StVnd](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#StVnd)
- `Evt1[array]`: Event1. Event fields. Bitfield: the array lists the names of the bits that are set (GROUND_FAULT=bit 0, DC_OVER_VOLT=bit 1, AC_DISCONNECT=bit 2, DC_DISCONNECT=bit 3, GRID_DISCONNECT=bit 4, CABINET_OPEN=bit 5, MANUAL_SHUTDOWN=bit 6, OVER_TEMP=bit 7, OVER_FREQUENCY=bit 8, UNDER_FREQUENCY=bit 9, AC_OVER_VOLT=bit 10, AC_UNDER_VOLT=bit 11, BLOWN_STRING_FUSE=bit 12, UNDER_TEMP=bit 13, MEMORY_LOSS=bit 14, HW_TEST_FAILURE=bit 15); an empty array means no bit set. SunSpec type bitfield32. Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#Evt1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#Evt1)
- `Evt2[integer]`: Event Bitfield 2. Reserved for future use. Bitfield without SunSpec symbols: the raw integer value of the bitfield. SunSpec type bitfield32. Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#Evt2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#Evt2)
- `EvtVnd1[integer]`: Vendor Event Bitfield 1. Vendor defined events. Bitfield without SunSpec symbols: the raw integer value of the bitfield. SunSpec type bitfield32. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#EvtVnd1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#EvtVnd1)
- `EvtVnd2[integer]`: Vendor Event Bitfield 2. Vendor defined events. Bitfield without SunSpec symbols: the raw integer value of the bitfield. SunSpec type bitfield32. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#EvtVnd2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#EvtVnd2)
- `EvtVnd3[integer]`: Vendor Event Bitfield 3. Vendor defined events. Bitfield without SunSpec symbols: the raw integer value of the bitfield. SunSpec type bitfield32. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#EvtVnd3](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#EvtVnd3)
- `EvtVnd4[integer]`: Vendor Event Bitfield 4. Vendor defined events. Bitfield without SunSpec symbols: the raw integer value of the bitfield. SunSpec type bitfield32. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#EvtVnd4](https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#EvtVnd4)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `A`
- `AphA`
- `AphB`
- `AphC`
- `Evt1`
- `Evt2`
- `Hz`
- `PhVphA`
- `PhVphB`
- `PhVphC`
- `St`
- `TmpCab`
- `W`
- `WH`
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
inverter_three_phase:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:inverter_three_phase:<Mn>-<SN> (manufacturer and serial number of the device).'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - inverter_three_phase
      description: NGSI-LD Entity type. It must be equal to 'inverter_three_phase'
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
    A:
      type: number
      description: Amps. AC Current. Sum of active phases. SunSpec type uint16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#A
        units: A
    AphA:
      type: number
      description: Amps PhaseA. Phase A Current. Connected Phase. SunSpec type uint16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#AphA
        units: A
    AphB:
      type: number
      description: Amps PhaseB. Phase B Current. Connected Phase. SunSpec type uint16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#AphB
        units: A
    AphC:
      type: number
      description: Amps PhaseC. Phase C Current. Connected Phase. SunSpec type uint16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#AphC
        units: A
    PPVphAB:
      type: number
      description: Phase Voltage AB. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PPVphAB
        units: V
    PPVphBC:
      type: number
      description: Phase Voltage BC. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PPVphBC
        units: V
    PPVphCA:
      type: number
      description: Phase Voltage CA. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PPVphCA
        units: V
    PhVphA:
      type: number
      description: Phase Voltage AN. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PhVphA
        units: V
    PhVphB:
      type: number
      description: Phase Voltage BN. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PhVphB
        units: V
    PhVphC:
      type: number
      description: Phase Voltage CN. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PhVphC
        units: V
    W:
      type: number
      description: Watts. AC Power. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#W
        units: W
    Hz:
      type: number
      description: Hz. Line Frequency. SunSpec type uint16 with scale factor Hz_SF; the value is given already scaled (register value x 10^Hz_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#Hz
        units: Hz
    VA:
      type: number
      description: VA. AC Apparent Power. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#VA
        units: VA
    VAr:
      type: number
      description: VAr. AC Reactive Power. SunSpec type int16 with scale factor VAr_SF; the value is given already scaled (register value x 10^VAr_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#VAr
        units: var
    PF:
      type: number
      description: PF. AC Power Factor. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#PF
        units: Pct
    WH:
      type: number
      description: WattHours. AC Energy. SunSpec type acc32 with scale factor WH_SF; the value is given already scaled (register value x 10^WH_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#WH
        units: Wh
    DCA:
      type: number
      description: DC Amps. DC Current. SunSpec type uint16 with scale factor DCA_SF; the value is given already scaled (register value x 10^DCA_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#DCA
        units: A
    DCV:
      type: number
      description: DC Voltage. SunSpec type uint16 with scale factor DCV_SF; the value is given already scaled (register value x 10^DCV_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#DCV
        units: V
    DCW:
      type: number
      description: DC Watts. DC Power. SunSpec type int16 with scale factor DCW_SF; the value is given already scaled (register value x 10^DCW_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#DCW
        units: W
    TmpCab:
      type: number
      description: Cabinet Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#TmpCab
        units: C
    TmpSnk:
      type: number
      description: Heat Sink Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#TmpSnk
        units: C
    TmpTrns:
      type: number
      description: Transformer Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#TmpTrns
        units: C
    TmpOt:
      type: number
      description: Other Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#TmpOt
        units: C
    St:
      type: string
      enum:
      - 'OFF'
      - SLEEPING
      - STARTING
      - MPPT
      - THROTTLED
      - SHUTTING_DOWN
      - FAULT
      - STANDBY
      description: Operating State. Values are the SunSpec symbol names (OFF=1, SLEEPING=2, STARTING=3, MPPT=4, THROTTLED=5, SHUTTING_DOWN=6, FAULT=7, STANDBY=8). SunSpec type enum16. Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#St
    StVnd:
      type: integer
      description: Vendor Operating State. Vendor specific operating state code. SunSpec type enum16.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#StVnd
    Evt1:
      type: array
      uniqueItems: true
      items:
        type: string
        enum:
        - GROUND_FAULT
        - DC_OVER_VOLT
        - AC_DISCONNECT
        - DC_DISCONNECT
        - GRID_DISCONNECT
        - CABINET_OPEN
        - MANUAL_SHUTDOWN
        - OVER_TEMP
        - OVER_FREQUENCY
        - UNDER_FREQUENCY
        - AC_OVER_VOLT
        - AC_UNDER_VOLT
        - BLOWN_STRING_FUSE
        - UNDER_TEMP
        - MEMORY_LOSS
        - HW_TEST_FAILURE
      description: 'Event1. Event fields. Bitfield: the array lists the names of the bits that are set (GROUND_FAULT=bit 0, DC_OVER_VOLT=bit 1, AC_DISCONNECT=bit 2, DC_DISCONNECT=bit 3, GRID_DISCONNECT=bit 4, CABINET_OPEN=bit 5, MANUAL_SHUTDOWN=bit 6, OVER_TEMP=bit 7, OVER_FREQUENCY=bit 8, UNDER_FREQUENCY=bit 9, AC_OVER_VOLT=bit 10, AC_UNDER_VOLT=bit 11, BLOWN_STRING_FUSE=bit 12, UNDER_TEMP=bit 13, MEMORY_LOSS=bit 14, HW_TEST_FAILURE=bit 15); an empty array means no bit set. SunSpec type bitfield32. Mandatory in SunSpec.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#Evt1
    Evt2:
      type: integer
      minimum: 0
      description: 'Event Bitfield 2. Reserved for future use. Bitfield without SunSpec symbols: the raw integer value of the bitfield. SunSpec type bitfield32. Mandatory in SunSpec.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#Evt2
    EvtVnd1:
      type: integer
      minimum: 0
      description: 'Vendor Event Bitfield 1. Vendor defined events. Bitfield without SunSpec symbols: the raw integer value of the bitfield. SunSpec type bitfield32.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#EvtVnd1
    EvtVnd2:
      type: integer
      minimum: 0
      description: 'Vendor Event Bitfield 2. Vendor defined events. Bitfield without SunSpec symbols: the raw integer value of the bitfield. SunSpec type bitfield32.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#EvtVnd2
    EvtVnd3:
      type: integer
      minimum: 0
      description: 'Vendor Event Bitfield 3. Vendor defined events. Bitfield without SunSpec symbols: the raw integer value of the bitfield. SunSpec type bitfield32.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#EvtVnd3
    EvtVnd4:
      type: integer
      minimum: 0
      description: 'Vendor Event Bitfield 4. Vendor defined events. Bitfield without SunSpec symbols: the raw integer value of the bitfield. SunSpec type bitfield32.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_103.json#EvtVnd4
  type: object
  description: Inverter (Three Phase). Include this model for three phase inverter monitoring. SunSpec Information Model 103 (inverter_three_phase), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.
  required:
  - id
  - type
  - A
  - AphA
  - AphB
  - AphC
  - PhVphA
  - PhVphB
  - PhVphC
  - W
  - Hz
  - WH
  - TmpCab
  - St
  - Evt1
  - Evt2
  x-version: 0.0.1
  x-model-tags: SunSpec,DER,Solar,PV,Inverter,Modbus,IEEE1547
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/inverter_three_phase/schema.json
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

#### inverter_three_phase NGSI-v2 key-values Example

Here is an example of a inverter_three_phase in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:inverter_three_phase:ExampleSolar-EXS10K3P000123",
  "type": "inverter_three_phase",
  "refCommon": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "dateObserved": "2026-11-12T12:15:00Z",
  "A": 28.1,
  "AphA": 9.4,
  "AphB": 9.4,
  "AphC": 9.3,
  "PPVphAB": 400.5,
  "PPVphBC": 400.1,
  "PPVphCA": 400.3,
  "PhVphA": 231.4,
  "PhVphB": 230.9,
  "PhVphC": 231.0,
  "W": 6420,
  "Hz": 50.01,
  "VA": 6480,
  "VAr": 880,
  "PF": 99.1,
  "WH": 18452300,
  "DCA": 19.4,
  "DCV": 372.6,
  "DCW": 6528,
  "TmpCab": 38.5,
  "TmpSnk": 47.2,
  "St": "MPPT",
  "Evt1": [],
  "Evt2": 0,
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
}
```

</details>

#### inverter_three_phase NGSI-v2 normalized Example

Here is an example of a inverter_three_phase in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:inverter_three_phase:ExampleSolar-EXS10K3P000123",
  "type": "inverter_three_phase",
  "refCommon": {
    "type": "URL",
    "value": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123"
  },
  "dateObserved": {
    "type": "DateTime",
    "value": "2026-11-12T12:15:00Z"
  },
  "A": {
    "type": "Number",
    "value": 28.1
  },
  "AphA": {
    "type": "Number",
    "value": 9.4
  },
  "AphB": {
    "type": "Number",
    "value": 9.4
  },
  "AphC": {
    "type": "Number",
    "value": 9.3
  },
  "PPVphAB": {
    "type": "Number",
    "value": 400.5
  },
  "PPVphBC": {
    "type": "Number",
    "value": 400.1
  },
  "PPVphCA": {
    "type": "Number",
    "value": 400.3
  },
  "PhVphA": {
    "type": "Number",
    "value": 231.4
  },
  "PhVphB": {
    "type": "Number",
    "value": 230.9
  },
  "PhVphC": {
    "type": "Number",
    "value": 231.0
  },
  "W": {
    "type": "Number",
    "value": 6420
  },
  "Hz": {
    "type": "Number",
    "value": 50.01
  },
  "VA": {
    "type": "Number",
    "value": 6480
  },
  "VAr": {
    "type": "Number",
    "value": 880
  },
  "PF": {
    "type": "Number",
    "value": 99.1
  },
  "WH": {
    "type": "Number",
    "value": 18452300
  },
  "DCA": {
    "type": "Number",
    "value": 19.4
  },
  "DCV": {
    "type": "Number",
    "value": 372.6
  },
  "DCW": {
    "type": "Number",
    "value": 6528
  },
  "TmpCab": {
    "type": "Number",
    "value": 38.5
  },
  "TmpSnk": {
    "type": "Number",
    "value": 47.2
  },
  "St": {
    "type": "Text",
    "value": "MPPT"
  },
  "Evt1": {
    "type": "StructuredValue",
    "value": []
  },
  "Evt2": {
    "type": "Number",
    "value": 0
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
  }
}
```

</details>

#### inverter_three_phase NGSI-LD key-values Example

Here is an example of a inverter_three_phase in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:inverter_three_phase:ExampleSolar-EXS10K3P000123",
  "type": "inverter_three_phase",
  "refCommon": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "dateObserved": "2026-11-12T12:15:00Z",
  "A": 28.1,
  "AphA": 9.4,
  "AphB": 9.4,
  "AphC": 9.3,
  "PPVphAB": 400.5,
  "PPVphBC": 400.1,
  "PPVphCA": 400.3,
  "PhVphA": 231.4,
  "PhVphB": 230.9,
  "PhVphC": 231.0,
  "W": 6420,
  "Hz": 50.01,
  "VA": 6480,
  "VAr": 880,
  "PF": 99.1,
  "WH": 18452300,
  "DCA": 19.4,
  "DCV": 372.6,
  "DCW": 6528,
  "TmpCab": 38.5,
  "TmpSnk": 47.2,
  "St": "MPPT",
  "Evt1": [],
  "Evt2": 0,
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/inverter_three_phase/context.jsonld"
  ]
}
```

</details>

#### inverter_three_phase NGSI-LD normalized Example

Here is an example of a inverter_three_phase in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:inverter_three_phase:ExampleSolar-EXS10K3P000123",
  "type": "inverter_three_phase",
  "refCommon": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123"
  },
  "dateObserved": {
    "type": "Property",
    "value": "2026-11-12T12:15:00Z"
  },
  "A": {
    "type": "Property",
    "value": 28.1
  },
  "AphA": {
    "type": "Property",
    "value": 9.4
  },
  "AphB": {
    "type": "Property",
    "value": 9.4
  },
  "AphC": {
    "type": "Property",
    "value": 9.3
  },
  "PPVphAB": {
    "type": "Property",
    "value": 400.5
  },
  "PPVphBC": {
    "type": "Property",
    "value": 400.1
  },
  "PPVphCA": {
    "type": "Property",
    "value": 400.3
  },
  "PhVphA": {
    "type": "Property",
    "value": 231.4
  },
  "PhVphB": {
    "type": "Property",
    "value": 230.9
  },
  "PhVphC": {
    "type": "Property",
    "value": 231.0
  },
  "W": {
    "type": "Property",
    "value": 6420
  },
  "Hz": {
    "type": "Property",
    "value": 50.01
  },
  "VA": {
    "type": "Property",
    "value": 6480
  },
  "VAr": {
    "type": "Property",
    "value": 880
  },
  "PF": {
    "type": "Property",
    "value": 99.1
  },
  "WH": {
    "type": "Property",
    "value": 18452300
  },
  "DCA": {
    "type": "Property",
    "value": 19.4
  },
  "DCV": {
    "type": "Property",
    "value": 372.6
  },
  "DCW": {
    "type": "Property",
    "value": 6528
  },
  "TmpCab": {
    "type": "Property",
    "value": 38.5
  },
  "TmpSnk": {
    "type": "Property",
    "value": 47.2
  },
  "St": {
    "type": "Property",
    "value": "MPPT"
  },
  "Evt1": {
    "type": "Property",
    "value": []
  },
  "Evt2": {
    "type": "Property",
    "value": 0
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/inverter_three_phase/context.jsonld"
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

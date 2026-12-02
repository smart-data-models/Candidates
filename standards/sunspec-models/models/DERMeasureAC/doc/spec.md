<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DERMeasureAC
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **DER AC Measurement. DER AC measurement model. SunSpec Information Model 701 (DERMeasureAC), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:DERMeasureAC:&lt;Mn&gt;-&lt;SN&gt; (manufacturer and serial number of the device).
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DERMeasureAC'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `refCommon[uri]`: The `common` entity (SunSpec model 1: manufacturer, model, serial number) of the device that exposes this SunSpec model. Not a SunSpec point (Smart Data Models addition): in SunSpec all models of a device are read from the same Modbus map, whose first model is always model 1. Model: [https://schema.org/URL](https://schema.org/URL)
- `dateObserved[date-time]`: Date and time when the values of this SunSpec model were read from the device. Not a SunSpec point (Smart Data Models addition): SunSpec models carry no timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `ACType[string]`: AC Wiring Type. Values are the SunSpec symbol names (SINGLE_PHASE=0, SPLIT_PHASE=1, THREE_PHASE=2). SunSpec type enum16. Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#ACType](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#ACType)
- `St[string]`: Operating State. Operating state of the DER. Values are the SunSpec symbol names (OFF=0, ON=1). SunSpec type enum16. Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#St](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#St)
- `InvSt[string]`: Inverter State. Values are the SunSpec symbol names (OFF=0, SLEEPING=1, STARTING=2, RUNNING=3, THROTTLED=4, SHUTTING_DOWN=5, FAULT=6, STANDBY=7). SunSpec type enum16. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#InvSt](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#InvSt)
- `ConnSt[string]`: Grid Connection State. Grid connection state of the DER. Values are the SunSpec symbol names (DISCONNECTED=0, CONNECTED=1). SunSpec type enum16. Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#ConnSt](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#ConnSt)
- `Alrm[array]`: Alarm Bitfield. Active alarms for the DER. Bitfield: the array lists the names of the bits that are set (GROUND_FAULT=bit 0, DC_OVER_VOLT=bit 1, AC_DISCONNECT=bit 2, DC_DISCONNECT=bit 3, GRID_DISCONNECT=bit 4, CABINET_OPEN=bit 5, MANUAL_SHUTDOWN=bit 6, OVER_TEMP=bit 7, OVER_FREQUENCY=bit 8, UNDER_FREQUENCY=bit 9, AC_OVER_VOLT=bit 10, AC_UNDER_VOLT=bit 11, BLOWN_STRING_FUSE=bit 12, UNDER_TEMP=bit 13, MEMORY_LOSS=bit 14, HW_TEST_FAILURE=bit 15, MANUFACTURER_ALRM=bit 16); an empty array means no bit set. SunSpec type bitfield32. Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#Alrm](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#Alrm)
- `DERMode[array]`: DER Operational Characteristics. Current operational characteristics of the DER. Bitfield: the array lists the names of the bits that are set (GRID_FOLLOWING=bit 0, GRID_FORMING=bit 1, PV_CLIPPED=bit 2); an empty array means no bit set. SunSpec type bitfield32. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#DERMode](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#DERMode)
- `W[number]`: Active Power. Total active power. Active power is positive for DER generation and negative for absorption. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#W](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#W)
- `VA[number]`: Apparent Power. Total apparent power. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VA)
- `Var[number]`: Reactive Power. Total reactive power. SunSpec type int16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#Var](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#Var)
- `PF[number]`: Power Factor. Power factor. The sign of power factor should be the sign of active power. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#PF](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#PF)
- `A[number]`: Total AC Current. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#A](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#A)
- `LLV[number]`: Voltage LL. Line to line AC voltage as an average of active phases. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#LLV](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#LLV)
- `LNV[number]`: Voltage LN. Line to neutral AC voltage as an average of active phases. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#LNV](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#LNV)
- `Hz[number]`: Frequency. AC frequency. SunSpec type uint32 with scale factor Hz_SF; the value is given already scaled (register value x 10^Hz_SF). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#Hz](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#Hz)
- `TotWhInj[number]`: Total Energy Injected. Total active energy injected (Quadrants 1 & 4). SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhInj](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhInj)
- `TotWhAbs[number]`: Total Energy Absorbed. Total active energy absorbed (Quadrants 2 & 3). SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhAbs](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhAbs)
- `TotVarhInj[number]`: Total Reactive Energy Inj. Total reactive energy injected (Quadrants 1 & 2). SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhInj](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhInj)
- `TotVarhAbs[number]`: Total Reactive Energy Abs. Total reactive energy absorbed (Quadrants 3 & 4). SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhAbs](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhAbs)
- `TmpAmb[number]`: Ambient Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpAmb](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpAmb)
- `TmpCab[number]`: Cabinet Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpCab](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpCab)
- `TmpSnk[number]`: Heat Sink Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpSnk](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpSnk)
- `TmpTrns[number]`: Transformer Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpTrns](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpTrns)
- `TmpSw[number]`: IGBT/MOSFET Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpSw](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpSw)
- `TmpOt[number]`: Other Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpOt](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpOt)
- `WL1[number]`: Watts L1. Active power L1. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#WL1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#WL1)
- `VAL1[number]`: VA L1. Apparent power L1. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VAL1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VAL1)
- `VarL1[number]`: Var L1. Reactive power L1. SunSpec type int16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VarL1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VarL1)
- `PFL1[number]`: PF L1. Power factor phase L1. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#PFL1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#PFL1)
- `AL1[number]`: Amps L1. Current phase L1. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#AL1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#AL1)
- `VL1L2[number]`: Phase Voltage L1-L2. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL1L2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL1L2)
- `VL1[number]`: Phase Voltage L1-N. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL1)
- `TotWhInjL1[number]`: Total Watt-Hours Inj L1. Total active energy injected L1. SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhInjL1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhInjL1)
- `TotWhAbsL1[number]`: Total Watt-Hours Abs L1. Total active energy absorbed L1. SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhAbsL1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhAbsL1)
- `TotVarhInjL1[number]`: Total Var-Hours Inj L1. Total reactive energy injected L1. SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhInjL1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhInjL1)
- `TotVarhAbsL1[number]`: Total Var-Hours Abs L1. Total reactive energy absorbed L1. SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhAbsL1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhAbsL1)
- `WL2[number]`: Watts L2. Active power L2. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#WL2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#WL2)
- `VAL2[number]`: VA L2. Apparent power L2. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VAL2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VAL2)
- `VarL2[number]`: Var L2. Reactive power L2. SunSpec type int16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VarL2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VarL2)
- `PFL2[number]`: PF L2. Power factor L2. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#PFL2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#PFL2)
- `AL2[number]`: Amps L2. Current L2. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#AL2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#AL2)
- `VL2L3[number]`: Phase Voltage L2-L3. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL2L3](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL2L3)
- `VL2[number]`: Phase Voltage L2-N. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL2)
- `TotWhInjL2[number]`: Total Watt-Hours Inj L2. Total active energy injected L2. SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhInjL2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhInjL2)
- `TotWhAbsL2[number]`: Total Watt-Hours Abs L2. Total active energy absorbed L2. SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhAbsL2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhAbsL2)
- `TotVarhInjL2[number]`: Total Var-Hours Inj L2. Total reactive energy injected L2. SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhInjL2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhInjL2)
- `TotVarhAbsL2[number]`: Total Var-Hours Abs L2. Total reactive energy absorbed L2. SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhAbsL2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhAbsL2)
- `WL3[number]`: Watts L3. Active power L3. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#WL3](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#WL3)
- `VAL3[number]`: VA L3. Apparent power L3. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VAL3](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VAL3)
- `VarL3[number]`: Var L3. Reactive power L3. SunSpec type int16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VarL3](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VarL3)
- `PFL3[number]`: PF L3. Power factor L3. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#PFL3](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#PFL3)
- `AL3[number]`: Amps L3. Current L3. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#AL3](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#AL3)
- `VL3L1[number]`: Phase Voltage L3-L1. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL3L1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL3L1)
- `VL3[number]`: Phase Voltage L3-N. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL3](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL3)
- `TotWhInjL3[number]`: Total Watt-Hours Inj L3. Total active energy injected L3. SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhInjL3](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhInjL3)
- `TotWhAbsL3[number]`: Total Watt-Hours Abs L3. Total active energy absorbed L3. SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhAbsL3](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhAbsL3)
- `TotVarhInjL3[number]`: Total Var-Hours Inj L3. Total reactive energy injected L3. SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhInjL3](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhInjL3)
- `TotVarhAbsL3[number]`: Total Var-Hours Abs L3. Total reactive energy absorbed L3. SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhAbsL3](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhAbsL3)
- `ThrotPct[number]`: Throttling In Pct. Throttling in pct of maximum active power. SunSpec type uint16. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#ThrotPct](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#ThrotPct)
- `ThrotSrc[array]`: Throttle Source Information. Active throttling source. Bitfield: the array lists the names of the bits that are set (MAX_W=bit 0, FIXED_W=bit 1, FIXED_VAR=bit 2, FIXED_PF=bit 3, VOLT_VAR=bit 4, FREQ_WATT=bit 5, DYN_REACT_CURR=bit 6, LVRT=bit 7, HVRT=bit 8, WATT_VAR=bit 9, VOLT_WATT=bit 10, SCHEDULED=bit 11, LFRT=bit 12, HFRT=bit 13, DERATED=bit 14); an empty array means no bit set. SunSpec type bitfield32. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#ThrotSrc](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#ThrotSrc)
- `MnAlrmInfo[string]`: Manufacturer Alarm Info. Manufacturer alarm information. Valid if MANUFACTURER_ALRM indication is active. SunSpec type string. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#MnAlrmInfo](https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#MnAlrmInfo)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `ACType`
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
DERMeasureAC:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:DERMeasureAC:<Mn>-<SN> (manufacturer and serial number of the device).'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - DERMeasureAC
      description: NGSI-LD Entity type. It must be equal to 'DERMeasureAC'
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
    ACType:
      type: string
      enum:
      - SINGLE_PHASE
      - SPLIT_PHASE
      - THREE_PHASE
      description: AC Wiring Type. Values are the SunSpec symbol names (SINGLE_PHASE=0, SPLIT_PHASE=1, THREE_PHASE=2). SunSpec type enum16. Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#ACType
    St:
      type: string
      enum:
      - 'OFF'
      - 'ON'
      description: 'Operating State. Operating state of the DER. Values are the SunSpec symbol names (OFF=0, ON=1). SunSpec type enum16. Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#St
    InvSt:
      type: string
      enum:
      - 'OFF'
      - SLEEPING
      - STARTING
      - RUNNING
      - THROTTLED
      - SHUTTING_DOWN
      - FAULT
      - STANDBY
      description: Inverter State. Values are the SunSpec symbol names (OFF=0, SLEEPING=1, STARTING=2, RUNNING=3, THROTTLED=4, SHUTTING_DOWN=5, FAULT=6, STANDBY=7). SunSpec type enum16.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#InvSt
    ConnSt:
      type: string
      enum:
      - DISCONNECTED
      - CONNECTED
      description: 'Grid Connection State. Grid connection state of the DER. Values are the SunSpec symbol names (DISCONNECTED=0, CONNECTED=1). SunSpec type enum16. Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#ConnSt
    Alrm:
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
        - MANUFACTURER_ALRM
      description: 'Alarm Bitfield. Active alarms for the DER. Bitfield: the array lists the names of the bits that are set (GROUND_FAULT=bit 0, DC_OVER_VOLT=bit 1, AC_DISCONNECT=bit 2, DC_DISCONNECT=bit 3, GRID_DISCONNECT=bit 4, CABINET_OPEN=bit 5, MANUAL_SHUTDOWN=bit 6, OVER_TEMP=bit 7, OVER_FREQUENCY=bit 8, UNDER_FREQUENCY=bit 9, AC_OVER_VOLT=bit 10, AC_UNDER_VOLT=bit 11, BLOWN_STRING_FUSE=bit 12, UNDER_TEMP=bit 13, MEMORY_LOSS=bit 14, HW_TEST_FAILURE=bit 15, MANUFACTURER_ALRM=bit 16); an empty array means no bit set. SunSpec type bitfield32. Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#Alrm
    DERMode:
      type: array
      uniqueItems: true
      items:
        type: string
        enum:
        - GRID_FOLLOWING
        - GRID_FORMING
        - PV_CLIPPED
      description: 'DER Operational Characteristics. Current operational characteristics of the DER. Bitfield: the array lists the names of the bits that are set (GRID_FOLLOWING=bit 0, GRID_FORMING=bit 1, PV_CLIPPED=bit 2); an empty array means no bit set. SunSpec type bitfield32.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#DERMode
    W:
      type: number
      description: 'Active Power. Total active power. Active power is positive for DER generation and negative for absorption. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#W
        units: W
    VA:
      type: number
      description: Apparent Power. Total apparent power. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VA
        units: VA
    Var:
      type: number
      description: 'Reactive Power. Total reactive power. SunSpec type int16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#Var
        units: Var
    PF:
      type: number
      description: Power Factor. Power factor. The sign of power factor should be the sign of active power. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#PF
    A:
      type: number
      description: Total AC Current. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#A
        units: A
    LLV:
      type: number
      description: 'Voltage LL. Line to line AC voltage as an average of active phases. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#LLV
        units: V
    LNV:
      type: number
      description: 'Voltage LN. Line to neutral AC voltage as an average of active phases. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#LNV
        units: V
    Hz:
      type: number
      description: 'Frequency. AC frequency. SunSpec type uint32 with scale factor Hz_SF; the value is given already scaled (register value x 10^Hz_SF). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#Hz
        units: Hz
    TotWhInj:
      type: number
      description: Total Energy Injected. Total active energy injected (Quadrants 1 & 4). SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhInj
        units: Wh
    TotWhAbs:
      type: number
      description: Total Energy Absorbed. Total active energy absorbed (Quadrants 2 & 3). SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhAbs
        units: Wh
    TotVarhInj:
      type: number
      description: Total Reactive Energy Inj. Total reactive energy injected (Quadrants 1 & 2). SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhInj
        units: Varh
    TotVarhAbs:
      type: number
      description: Total Reactive Energy Abs. Total reactive energy absorbed (Quadrants 3 & 4). SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhAbs
        units: Varh
    TmpAmb:
      type: number
      description: Ambient Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpAmb
        units: C
    TmpCab:
      type: number
      description: Cabinet Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpCab
        units: C
    TmpSnk:
      type: number
      description: Heat Sink Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpSnk
        units: C
    TmpTrns:
      type: number
      description: Transformer Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpTrns
        units: C
    TmpSw:
      type: number
      description: IGBT/MOSFET Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpSw
        units: C
    TmpOt:
      type: number
      description: Other Temperature. SunSpec type int16 with scale factor Tmp_SF; the value is given already scaled (register value x 10^Tmp_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TmpOt
        units: C
    WL1:
      type: number
      description: Watts L1. Active power L1. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#WL1
        units: W
    VAL1:
      type: number
      description: VA L1. Apparent power L1. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VAL1
        units: VA
    VarL1:
      type: number
      description: Var L1. Reactive power L1. SunSpec type int16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VarL1
        units: Var
    PFL1:
      type: number
      description: PF L1. Power factor phase L1. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#PFL1
    AL1:
      type: number
      description: Amps L1. Current phase L1. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#AL1
        units: A
    VL1L2:
      type: number
      description: 'Phase Voltage L1-L2. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL1L2
        units: V
    VL1:
      type: number
      description: 'Phase Voltage L1-N. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL1
        units: V
    TotWhInjL1:
      type: number
      description: Total Watt-Hours Inj L1. Total active energy injected L1. SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhInjL1
        units: Wh
    TotWhAbsL1:
      type: number
      description: Total Watt-Hours Abs L1. Total active energy absorbed L1. SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhAbsL1
        units: Wh
    TotVarhInjL1:
      type: number
      description: Total Var-Hours Inj L1. Total reactive energy injected L1. SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhInjL1
        units: Varh
    TotVarhAbsL1:
      type: number
      description: Total Var-Hours Abs L1. Total reactive energy absorbed L1. SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhAbsL1
        units: Varh
    WL2:
      type: number
      description: Watts L2. Active power L2. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#WL2
        units: W
    VAL2:
      type: number
      description: VA L2. Apparent power L2. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VAL2
        units: VA
    VarL2:
      type: number
      description: Var L2. Reactive power L2. SunSpec type int16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VarL2
        units: Var
    PFL2:
      type: number
      description: PF L2. Power factor L2. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#PFL2
    AL2:
      type: number
      description: Amps L2. Current L2. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#AL2
        units: A
    VL2L3:
      type: number
      description: 'Phase Voltage L2-L3. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL2L3
        units: V
    VL2:
      type: number
      description: 'Phase Voltage L2-N. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL2
        units: V
    TotWhInjL2:
      type: number
      description: Total Watt-Hours Inj L2. Total active energy injected L2. SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhInjL2
        units: Wh
    TotWhAbsL2:
      type: number
      description: Total Watt-Hours Abs L2. Total active energy absorbed L2. SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhAbsL2
        units: Wh
    TotVarhInjL2:
      type: number
      description: Total Var-Hours Inj L2. Total reactive energy injected L2. SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhInjL2
        units: Varh
    TotVarhAbsL2:
      type: number
      description: Total Var-Hours Abs L2. Total reactive energy absorbed L2. SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhAbsL2
        units: Varh
    WL3:
      type: number
      description: Watts L3. Active power L3. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#WL3
        units: W
    VAL3:
      type: number
      description: VA L3. Apparent power L3. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VAL3
        units: VA
    VarL3:
      type: number
      description: Var L3. Reactive power L3. SunSpec type int16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VarL3
        units: Var
    PFL3:
      type: number
      description: PF L3. Power factor L3. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#PFL3
    AL3:
      type: number
      description: Amps L3. Current L3. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#AL3
        units: A
    VL3L1:
      type: number
      description: 'Phase Voltage L3-L1. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL3L1
        units: V
    VL3:
      type: number
      description: 'Phase Voltage L3-N. SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#VL3
        units: V
    TotWhInjL3:
      type: number
      description: Total Watt-Hours Inj L3. Total active energy injected L3. SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhInjL3
        units: Wh
    TotWhAbsL3:
      type: number
      description: Total Watt-Hours Abs L3. Total active energy absorbed L3. SunSpec type uint64 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotWhAbsL3
        units: Wh
    TotVarhInjL3:
      type: number
      description: Total Var-Hours Inj L3. Total reactive energy injected L3. SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhInjL3
        units: Varh
    TotVarhAbsL3:
      type: number
      description: Total Var-Hours Abs L3. Total reactive energy absorbed L3. SunSpec type uint64 with scale factor TotVarh_SF; the value is given already scaled (register value x 10^TotVarh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#TotVarhAbsL3
        units: Varh
    ThrotPct:
      type: number
      description: Throttling In Pct. Throttling in pct of maximum active power. SunSpec type uint16.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#ThrotPct
        units: Pct
    ThrotSrc:
      type: array
      uniqueItems: true
      items:
        type: string
        enum:
        - MAX_W
        - FIXED_W
        - FIXED_VAR
        - FIXED_PF
        - VOLT_VAR
        - FREQ_WATT
        - DYN_REACT_CURR
        - LVRT
        - HVRT
        - WATT_VAR
        - VOLT_WATT
        - SCHEDULED
        - LFRT
        - HFRT
        - DERATED
      description: 'Throttle Source Information. Active throttling source. Bitfield: the array lists the names of the bits that are set (MAX_W=bit 0, FIXED_W=bit 1, FIXED_VAR=bit 2, FIXED_PF=bit 3, VOLT_VAR=bit 4, FREQ_WATT=bit 5, DYN_REACT_CURR=bit 6, LVRT=bit 7, HVRT=bit 8, WATT_VAR=bit 9, VOLT_WATT=bit 10, SCHEDULED=bit 11, LFRT=bit 12, HFRT=bit 13, DERATED=bit 14); an empty array means no bit set. SunSpec type bitfield32.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#ThrotSrc
    MnAlrmInfo:
      type: string
      maxLength: 64
      description: Manufacturer Alarm Info. Manufacturer alarm information. Valid if MANUFACTURER_ALRM indication is active. SunSpec type string.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_701.json#MnAlrmInfo
  type: object
  description: DER AC Measurement. DER AC measurement model. SunSpec Information Model 701 (DERMeasureAC), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.
  required:
  - id
  - type
  - ACType
  x-version: 0.0.1
  x-model-tags: SunSpec,DER,Solar,PV,Inverter,Modbus,IEEE1547
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/DERMeasureAC/schema.json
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

#### DERMeasureAC NGSI-v2 key-values Example

Here is an example of a DERMeasureAC in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERMeasureAC:ExampleSolar-EXS10K3P000123",
  "type": "DERMeasureAC",
  "refCommon": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "dateObserved": "2026-11-12T12:15:00Z",
  "ACType": "THREE_PHASE",
  "St": "ON",
  "InvSt": "RUNNING",
  "ConnSt": "CONNECTED",
  "Alrm": [],
  "DERMode": [
    "GRID_FOLLOWING"
  ],
  "W": 6420,
  "VA": 6480,
  "Var": 880,
  "PF": 0.991,
  "A": 28.1,
  "LLV": 400.3,
  "LNV": 231.1,
  "Hz": 50.01,
  "TotWhInj": 18452300,
  "TotWhAbs": 1250400,
  "TotVarhInj": 2104500,
  "TotVarhAbs": 1387200,
  "TmpAmb": 21.0,
  "TmpCab": 38.5,
  "TmpSnk": 47.2,
  "WL1": 2145,
  "VAL1": 2165,
  "VarL1": 295,
  "PFL1": 0.991,
  "AL1": 9.4,
  "VL1L2": 400.5,
  "VL1": 231.4,
  "WL2": 2140,
  "VAL2": 2160,
  "VarL2": 293,
  "PFL2": 0.991,
  "AL2": 9.4,
  "VL2L3": 400.1,
  "VL2": 230.9,
  "WL3": 2135,
  "VAL3": 2155,
  "VarL3": 292,
  "PFL3": 0.991,
  "AL3": 9.3,
  "VL3L1": 400.3,
  "VL3": 231.0,
  "ThrotPct": 100,
  "ThrotSrc": [],
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
}
```

</details>

#### DERMeasureAC NGSI-v2 normalized Example

Here is an example of a DERMeasureAC in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERMeasureAC:ExampleSolar-EXS10K3P000123",
  "type": "DERMeasureAC",
  "refCommon": {
    "type": "URL",
    "value": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123"
  },
  "dateObserved": {
    "type": "DateTime",
    "value": "2026-11-12T12:15:00Z"
  },
  "ACType": {
    "type": "Text",
    "value": "THREE_PHASE"
  },
  "St": {
    "type": "Text",
    "value": "ON"
  },
  "InvSt": {
    "type": "Text",
    "value": "RUNNING"
  },
  "ConnSt": {
    "type": "Text",
    "value": "CONNECTED"
  },
  "Alrm": {
    "type": "StructuredValue",
    "value": []
  },
  "DERMode": {
    "type": "StructuredValue",
    "value": [
      "GRID_FOLLOWING"
    ]
  },
  "W": {
    "type": "Number",
    "value": 6420
  },
  "VA": {
    "type": "Number",
    "value": 6480
  },
  "Var": {
    "type": "Number",
    "value": 880
  },
  "PF": {
    "type": "Number",
    "value": 0.991
  },
  "A": {
    "type": "Number",
    "value": 28.1
  },
  "LLV": {
    "type": "Number",
    "value": 400.3
  },
  "LNV": {
    "type": "Number",
    "value": 231.1
  },
  "Hz": {
    "type": "Number",
    "value": 50.01
  },
  "TotWhInj": {
    "type": "Number",
    "value": 18452300
  },
  "TotWhAbs": {
    "type": "Number",
    "value": 1250400
  },
  "TotVarhInj": {
    "type": "Number",
    "value": 2104500
  },
  "TotVarhAbs": {
    "type": "Number",
    "value": 1387200
  },
  "TmpAmb": {
    "type": "Number",
    "value": 21.0
  },
  "TmpCab": {
    "type": "Number",
    "value": 38.5
  },
  "TmpSnk": {
    "type": "Number",
    "value": 47.2
  },
  "WL1": {
    "type": "Number",
    "value": 2145
  },
  "VAL1": {
    "type": "Number",
    "value": 2165
  },
  "VarL1": {
    "type": "Number",
    "value": 295
  },
  "PFL1": {
    "type": "Number",
    "value": 0.991
  },
  "AL1": {
    "type": "Number",
    "value": 9.4
  },
  "VL1L2": {
    "type": "Number",
    "value": 400.5
  },
  "VL1": {
    "type": "Number",
    "value": 231.4
  },
  "WL2": {
    "type": "Number",
    "value": 2140
  },
  "VAL2": {
    "type": "Number",
    "value": 2160
  },
  "VarL2": {
    "type": "Number",
    "value": 293
  },
  "PFL2": {
    "type": "Number",
    "value": 0.991
  },
  "AL2": {
    "type": "Number",
    "value": 9.4
  },
  "VL2L3": {
    "type": "Number",
    "value": 400.1
  },
  "VL2": {
    "type": "Number",
    "value": 230.9
  },
  "WL3": {
    "type": "Number",
    "value": 2135
  },
  "VAL3": {
    "type": "Number",
    "value": 2155
  },
  "VarL3": {
    "type": "Number",
    "value": 292
  },
  "PFL3": {
    "type": "Number",
    "value": 0.991
  },
  "AL3": {
    "type": "Number",
    "value": 9.3
  },
  "VL3L1": {
    "type": "Number",
    "value": 400.3
  },
  "VL3": {
    "type": "Number",
    "value": 231.0
  },
  "ThrotPct": {
    "type": "Number",
    "value": 100
  },
  "ThrotSrc": {
    "type": "StructuredValue",
    "value": []
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
  }
}
```

</details>

#### DERMeasureAC NGSI-LD key-values Example

Here is an example of a DERMeasureAC in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERMeasureAC:ExampleSolar-EXS10K3P000123",
  "type": "DERMeasureAC",
  "refCommon": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "dateObserved": "2026-11-12T12:15:00Z",
  "ACType": "THREE_PHASE",
  "St": "ON",
  "InvSt": "RUNNING",
  "ConnSt": "CONNECTED",
  "Alrm": [],
  "DERMode": [
    "GRID_FOLLOWING"
  ],
  "W": 6420,
  "VA": 6480,
  "Var": 880,
  "PF": 0.991,
  "A": 28.1,
  "LLV": 400.3,
  "LNV": 231.1,
  "Hz": 50.01,
  "TotWhInj": 18452300,
  "TotWhAbs": 1250400,
  "TotVarhInj": 2104500,
  "TotVarhAbs": 1387200,
  "TmpAmb": 21.0,
  "TmpCab": 38.5,
  "TmpSnk": 47.2,
  "WL1": 2145,
  "VAL1": 2165,
  "VarL1": 295,
  "PFL1": 0.991,
  "AL1": 9.4,
  "VL1L2": 400.5,
  "VL1": 231.4,
  "WL2": 2140,
  "VAL2": 2160,
  "VarL2": 293,
  "PFL2": 0.991,
  "AL2": 9.4,
  "VL2L3": 400.1,
  "VL2": 230.9,
  "WL3": 2135,
  "VAL3": 2155,
  "VarL3": 292,
  "PFL3": 0.991,
  "AL3": 9.3,
  "VL3L1": 400.3,
  "VL3": 231.0,
  "ThrotPct": 100,
  "ThrotSrc": [],
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/DERMeasureAC/context.jsonld"
  ]
}
```

</details>

#### DERMeasureAC NGSI-LD normalized Example

Here is an example of a DERMeasureAC in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERMeasureAC:ExampleSolar-EXS10K3P000123",
  "type": "DERMeasureAC",
  "refCommon": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123"
  },
  "dateObserved": {
    "type": "Property",
    "value": "2026-11-12T12:15:00Z"
  },
  "ACType": {
    "type": "Property",
    "value": "THREE_PHASE"
  },
  "St": {
    "type": "Property",
    "value": "ON"
  },
  "InvSt": {
    "type": "Property",
    "value": "RUNNING"
  },
  "ConnSt": {
    "type": "Property",
    "value": "CONNECTED"
  },
  "Alrm": {
    "type": "Property",
    "value": []
  },
  "DERMode": {
    "type": "Property",
    "value": [
      "GRID_FOLLOWING"
    ]
  },
  "W": {
    "type": "Property",
    "value": 6420
  },
  "VA": {
    "type": "Property",
    "value": 6480
  },
  "Var": {
    "type": "Property",
    "value": 880
  },
  "PF": {
    "type": "Property",
    "value": 0.991
  },
  "A": {
    "type": "Property",
    "value": 28.1
  },
  "LLV": {
    "type": "Property",
    "value": 400.3
  },
  "LNV": {
    "type": "Property",
    "value": 231.1
  },
  "Hz": {
    "type": "Property",
    "value": 50.01
  },
  "TotWhInj": {
    "type": "Property",
    "value": 18452300
  },
  "TotWhAbs": {
    "type": "Property",
    "value": 1250400
  },
  "TotVarhInj": {
    "type": "Property",
    "value": 2104500
  },
  "TotVarhAbs": {
    "type": "Property",
    "value": 1387200
  },
  "TmpAmb": {
    "type": "Property",
    "value": 21.0
  },
  "TmpCab": {
    "type": "Property",
    "value": 38.5
  },
  "TmpSnk": {
    "type": "Property",
    "value": 47.2
  },
  "WL1": {
    "type": "Property",
    "value": 2145
  },
  "VAL1": {
    "type": "Property",
    "value": 2165
  },
  "VarL1": {
    "type": "Property",
    "value": 295
  },
  "PFL1": {
    "type": "Property",
    "value": 0.991
  },
  "AL1": {
    "type": "Property",
    "value": 9.4
  },
  "VL1L2": {
    "type": "Property",
    "value": 400.5
  },
  "VL1": {
    "type": "Property",
    "value": 231.4
  },
  "WL2": {
    "type": "Property",
    "value": 2140
  },
  "VAL2": {
    "type": "Property",
    "value": 2160
  },
  "VarL2": {
    "type": "Property",
    "value": 293
  },
  "PFL2": {
    "type": "Property",
    "value": 0.991
  },
  "AL2": {
    "type": "Property",
    "value": 9.4
  },
  "VL2L3": {
    "type": "Property",
    "value": 400.1
  },
  "VL2": {
    "type": "Property",
    "value": 230.9
  },
  "WL3": {
    "type": "Property",
    "value": 2135
  },
  "VAL3": {
    "type": "Property",
    "value": 2155
  },
  "VarL3": {
    "type": "Property",
    "value": 292
  },
  "PFL3": {
    "type": "Property",
    "value": 0.991
  },
  "AL3": {
    "type": "Property",
    "value": 9.3
  },
  "VL3L1": {
    "type": "Property",
    "value": 400.3
  },
  "VL3": {
    "type": "Property",
    "value": 231.0
  },
  "ThrotPct": {
    "type": "Property",
    "value": 100
  },
  "ThrotSrc": {
    "type": "Property",
    "value": []
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/DERMeasureAC/context.jsonld"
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

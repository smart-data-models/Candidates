<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ac_meter_abcn
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **wye-connect three phase (abcn) meter. SunSpec Information Model 203 (ac_meter_abcn), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ac_meter_abcn:&lt;Mn&gt;-&lt;SN&gt; (manufacturer and serial number of the device).
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ac_meter_abcn'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `refCommon[uri]`: The `common` entity (SunSpec model 1: manufacturer, model, serial number) of the device that exposes this SunSpec model. Not a SunSpec point (Smart Data Models addition): in SunSpec all models of a device are read from the same Modbus map, whose first model is always model 1. Model: [https://schema.org/URL](https://schema.org/URL)
- `dateObserved[date-time]`: Date and time when the values of this SunSpec model were read from the device. Not a SunSpec point (Smart Data Models addition): SunSpec models carry no timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `A[number]`: Amps. Total AC Current. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#A](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#A)
- `AphA[number]`: Amps PhaseA. Phase A Current. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#AphA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#AphA)
- `AphB[number]`: Amps PhaseB. Phase B Current. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#AphB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#AphB)
- `AphC[number]`: Amps PhaseC. Phase C Current. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#AphC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#AphC)
- `PhV[number]`: Voltage LN. Line to Neutral AC Voltage (average of active phases). SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhV](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhV)
- `PhVphA[number]`: Phase Voltage AN. SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphA)
- `PhVphB[number]`: Phase Voltage BN. SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphB)
- `PhVphC[number]`: Phase Voltage CN. SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphC)
- `PPV[number]`: Voltage LL. Line to Line AC Voltage (average of active phases). SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PPV](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PPV)
- `PhVphAB[number]`: Phase Voltage AB. SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphAB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphAB)
- `PhVphBC[number]`: Phase Voltage BC. SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphBC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphBC)
- `PhVphCA[number]`: Phase Voltage CA. SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphCA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphCA)
- `Hz[number]`: Hz. Frequency. SunSpec type int16 with scale factor Hz_SF; the value is given already scaled (register value x 10^Hz_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#Hz](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#Hz)
- `W[number]`: Watts. Total Real Power. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#W](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#W)
- `WphA[number]`: Watts phase A. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#WphA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#WphA)
- `WphB[number]`: Watts phase B. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#WphB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#WphB)
- `WphC[number]`: Watts phase C. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#WphC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#WphC)
- `VA[number]`: VA. AC Apparent Power. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VA)
- `VAphA[number]`: VA phase A. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VAphA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VAphA)
- `VAphB[number]`: VA phase B. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VAphB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VAphB)
- `VAphC[number]`: VA phase C. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VAphC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VAphC)
- `VAR[number]`: VAR. Reactive Power. SunSpec type int16 with scale factor VAR_SF; the value is given already scaled (register value x 10^VAR_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VAR](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VAR)
- `VARphA[number]`: VAR phase A. SunSpec type int16 with scale factor VAR_SF; the value is given already scaled (register value x 10^VAR_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VARphA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VARphA)
- `VARphB[number]`: VAR phase B. SunSpec type int16 with scale factor VAR_SF; the value is given already scaled (register value x 10^VAR_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VARphB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VARphB)
- `VARphC[number]`: VAR phase C. SunSpec type int16 with scale factor VAR_SF; the value is given already scaled (register value x 10^VAR_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VARphC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VARphC)
- `PF[number]`: PF. Power Factor. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PF](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PF)
- `PFphA[number]`: PF phase A. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PFphA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PFphA)
- `PFphB[number]`: PF phase B. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PFphB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PFphB)
- `PFphC[number]`: PF phase C. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PFphC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PFphC)
- `TotWhExp[number]`: Total Watt-hours Exported. Total Real Energy Exported. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhExp](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhExp)
- `TotWhExpPhA[number]`: Total Watt-hours Exported phase A. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhExpPhA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhExpPhA)
- `TotWhExpPhB[number]`: Total Watt-hours Exported phase B. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhExpPhB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhExpPhB)
- `TotWhExpPhC[number]`: Total Watt-hours Exported phase C. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhExpPhC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhExpPhC)
- `TotWhImp[number]`: Total Watt-hours Imported. Total Real Energy Imported. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhImp](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhImp)
- `TotWhImpPhA[number]`: Total Watt-hours Imported phase A. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhImpPhA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhImpPhA)
- `TotWhImpPhB[number]`: Total Watt-hours Imported phase B. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhImpPhB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhImpPhB)
- `TotWhImpPhC[number]`: Total Watt-hours Imported phase C. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhImpPhC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhImpPhC)
- `TotVAhExp[number]`: Total VA-hours Exported. Total Apparent Energy Exported. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhExp](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhExp)
- `TotVAhExpPhA[number]`: Total VA-hours Exported phase A. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhExpPhA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhExpPhA)
- `TotVAhExpPhB[number]`: Total VA-hours Exported phase B. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhExpPhB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhExpPhB)
- `TotVAhExpPhC[number]`: Total VA-hours Exported phase C. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhExpPhC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhExpPhC)
- `TotVAhImp[number]`: Total VA-hours Imported. Total Apparent Energy Imported. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhImp](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhImp)
- `TotVAhImpPhA[number]`: Total VA-hours Imported phase A. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhImpPhA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhImpPhA)
- `TotVAhImpPhB[number]`: Total VA-hours Imported phase B. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhImpPhB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhImpPhB)
- `TotVAhImpPhC[number]`: Total VA-hours Imported phase C. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhImpPhC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhImpPhC)
- `TotVArhImpQ1[number]`: Total VAR-hours Imported Q1. Total Reactive Energy Imported Quadrant 1. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ1](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ1)
- `TotVArhImpQ1PhA[number]`: Total VAr-hours Imported Q1 phase A. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ1PhA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ1PhA)
- `TotVArhImpQ1PhB[number]`: Total VAr-hours Imported Q1 phase B. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ1PhB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ1PhB)
- `TotVArhImpQ1PhC[number]`: Total VAr-hours Imported Q1 phase C. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ1PhC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ1PhC)
- `TotVArhImpQ2[number]`: Total VAr-hours Imported Q2. Total Reactive Power Imported Quadrant 2. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ2](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ2)
- `TotVArhImpQ2PhA[number]`: Total VAr-hours Imported Q2 phase A. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ2PhA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ2PhA)
- `TotVArhImpQ2PhB[number]`: Total VAr-hours Imported Q2 phase B. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ2PhB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ2PhB)
- `TotVArhImpQ2PhC[number]`: Total VAr-hours Imported Q2 phase C. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ2PhC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ2PhC)
- `TotVArhExpQ3[number]`: Total VAr-hours Exported Q3. Total Reactive Power Exported Quadrant 3. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ3](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ3)
- `TotVArhExpQ3PhA[number]`: Total VAr-hours Exported Q3 phase A. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ3PhA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ3PhA)
- `TotVArhExpQ3PhB[number]`: Total VAr-hours Exported Q3 phase B. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ3PhB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ3PhB)
- `TotVArhExpQ3PhC[number]`: Total VAr-hours Exported Q3 phase C. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ3PhC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ3PhC)
- `TotVArhExpQ4[number]`: Total VAr-hours Exported Q4. Total Reactive Power Exported Quadrant 4. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ4](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ4)
- `TotVArhExpQ4PhA[number]`: Total VAr-hours Exported Q4 Imported phase A. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ4PhA](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ4PhA)
- `TotVArhExpQ4PhB[number]`: Total VAr-hours Exported Q4 Imported phase B. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ4PhB](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ4PhB)
- `TotVArhExpQ4PhC[number]`: Total VAr-hours Exported Q4 Imported phase C. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ4PhC](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ4PhC)
- `Evt[array]`: Events. Meter Event Flags. Bitfield: the array lists the names of the bits that are set (M_EVENT_Power_Failure=bit 2, M_EVENT_Under_Voltage=bit 3, M_EVENT_Low_PF=bit 4, M_EVENT_Over_Current=bit 5, M_EVENT_Over_Voltage=bit 6, M_EVENT_Missing_Sensor=bit 7, M_EVENT_Reserved1=bit 8, M_EVENT_Reserved2=bit 9, M_EVENT_Reserved3=bit 10, M_EVENT_Reserved4=bit 11, M_EVENT_Reserved5=bit 12, M_EVENT_Reserved6=bit 13, M_EVENT_Reserved7=bit 14, M_EVENT_Reserved8=bit 15, M_EVENT_OEM01=bit 16, M_EVENT_OEM02=bit 17, M_EVENT_OEM03=bit 18, M_EVENT_OEM04=bit 19, M_EVENT_OEM05=bit 20, M_EVENT_OEM06=bit 21, M_EVENT_OEM07=bit 22, M_EVENT_OEM08=bit 23, M_EVENT_OEM09=bit 24, M_EVENT_OEM10=bit 25, M_EVENT_OEM11=bit 26, M_EVENT_OEM12=bit 27, M_EVENT_OEM13=bit 28, M_EVENT_OEM14=bit 29, M_EVENT_OEM15=bit 30); an empty array means no bit set. SunSpec type bitfield32. Mandatory in SunSpec. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#Evt](https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#Evt)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `A`
- `AphA`
- `AphB`
- `AphC`
- `Evt`
- `Hz`
- `PPV`
- `PhV`
- `PhVphA`
- `PhVphAB`
- `PhVphB`
- `PhVphBC`
- `PhVphC`
- `PhVphCA`
- `TotWhExp`
- `TotWhImp`
- `W`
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
ac_meter_abcn:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ac_meter_abcn:<Mn>-<SN> (manufacturer and serial number of the device).'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ac_meter_abcn
      description: NGSI-LD Entity type. It must be equal to 'ac_meter_abcn'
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
      description: Amps. Total AC Current. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#A
        units: A
    AphA:
      type: number
      description: Amps PhaseA. Phase A Current. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#AphA
        units: A
    AphB:
      type: number
      description: Amps PhaseB. Phase B Current. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#AphB
        units: A
    AphC:
      type: number
      description: Amps PhaseC. Phase C Current. SunSpec type int16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#AphC
        units: A
    PhV:
      type: number
      description: Voltage LN. Line to Neutral AC Voltage (average of active phases). SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhV
        units: V
    PhVphA:
      type: number
      description: Phase Voltage AN. SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphA
        units: V
    PhVphB:
      type: number
      description: Phase Voltage BN. SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphB
        units: V
    PhVphC:
      type: number
      description: Phase Voltage CN. SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphC
        units: V
    PPV:
      type: number
      description: Voltage LL. Line to Line AC Voltage (average of active phases). SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PPV
        units: V
    PhVphAB:
      type: number
      description: Phase Voltage AB. SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphAB
        units: V
    PhVphBC:
      type: number
      description: Phase Voltage BC. SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphBC
        units: V
    PhVphCA:
      type: number
      description: Phase Voltage CA. SunSpec type int16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PhVphCA
        units: V
    Hz:
      type: number
      description: Hz. Frequency. SunSpec type int16 with scale factor Hz_SF; the value is given already scaled (register value x 10^Hz_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#Hz
        units: Hz
    W:
      type: number
      description: Watts. Total Real Power. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#W
        units: W
    WphA:
      type: number
      description: Watts phase A. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#WphA
        units: W
    WphB:
      type: number
      description: Watts phase B. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#WphB
        units: W
    WphC:
      type: number
      description: Watts phase C. SunSpec type int16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#WphC
        units: W
    VA:
      type: number
      description: VA. AC Apparent Power. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VA
        units: VA
    VAphA:
      type: number
      description: VA phase A. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VAphA
        units: VA
    VAphB:
      type: number
      description: VA phase B. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VAphB
        units: VA
    VAphC:
      type: number
      description: VA phase C. SunSpec type int16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VAphC
        units: VA
    VAR:
      type: number
      description: VAR. Reactive Power. SunSpec type int16 with scale factor VAR_SF; the value is given already scaled (register value x 10^VAR_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VAR
        units: var
    VARphA:
      type: number
      description: VAR phase A. SunSpec type int16 with scale factor VAR_SF; the value is given already scaled (register value x 10^VAR_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VARphA
        units: var
    VARphB:
      type: number
      description: VAR phase B. SunSpec type int16 with scale factor VAR_SF; the value is given already scaled (register value x 10^VAR_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VARphB
        units: var
    VARphC:
      type: number
      description: VAR phase C. SunSpec type int16 with scale factor VAR_SF; the value is given already scaled (register value x 10^VAR_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#VARphC
        units: var
    PF:
      type: number
      description: PF. Power Factor. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PF
        units: Pct
    PFphA:
      type: number
      description: PF phase A. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PFphA
        units: Pct
    PFphB:
      type: number
      description: PF phase B. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PFphB
        units: Pct
    PFphC:
      type: number
      description: PF phase C. SunSpec type int16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#PFphC
        units: Pct
    TotWhExp:
      type: number
      description: Total Watt-hours Exported. Total Real Energy Exported. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhExp
        units: Wh
    TotWhExpPhA:
      type: number
      description: Total Watt-hours Exported phase A. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhExpPhA
        units: Wh
    TotWhExpPhB:
      type: number
      description: Total Watt-hours Exported phase B. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhExpPhB
        units: Wh
    TotWhExpPhC:
      type: number
      description: Total Watt-hours Exported phase C. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhExpPhC
        units: Wh
    TotWhImp:
      type: number
      description: Total Watt-hours Imported. Total Real Energy Imported. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF). Mandatory in SunSpec.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhImp
        units: Wh
    TotWhImpPhA:
      type: number
      description: Total Watt-hours Imported phase A. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhImpPhA
        units: Wh
    TotWhImpPhB:
      type: number
      description: Total Watt-hours Imported phase B. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhImpPhB
        units: Wh
    TotWhImpPhC:
      type: number
      description: Total Watt-hours Imported phase C. SunSpec type acc32 with scale factor TotWh_SF; the value is given already scaled (register value x 10^TotWh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotWhImpPhC
        units: Wh
    TotVAhExp:
      type: number
      description: Total VA-hours Exported. Total Apparent Energy Exported. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhExp
        units: VAh
    TotVAhExpPhA:
      type: number
      description: Total VA-hours Exported phase A. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhExpPhA
        units: VAh
    TotVAhExpPhB:
      type: number
      description: Total VA-hours Exported phase B. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhExpPhB
        units: VAh
    TotVAhExpPhC:
      type: number
      description: Total VA-hours Exported phase C. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhExpPhC
        units: VAh
    TotVAhImp:
      type: number
      description: Total VA-hours Imported. Total Apparent Energy Imported. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhImp
        units: VAh
    TotVAhImpPhA:
      type: number
      description: Total VA-hours Imported phase A. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhImpPhA
        units: VAh
    TotVAhImpPhB:
      type: number
      description: Total VA-hours Imported phase B. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhImpPhB
        units: VAh
    TotVAhImpPhC:
      type: number
      description: Total VA-hours Imported phase C. SunSpec type acc32 with scale factor TotVAh_SF; the value is given already scaled (register value x 10^TotVAh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVAhImpPhC
        units: VAh
    TotVArhImpQ1:
      type: number
      description: Total VAR-hours Imported Q1. Total Reactive Energy Imported Quadrant 1. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ1
        units: varh
    TotVArhImpQ1PhA:
      type: number
      description: Total VAr-hours Imported Q1 phase A. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ1PhA
        units: varh
    TotVArhImpQ1PhB:
      type: number
      description: Total VAr-hours Imported Q1 phase B. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ1PhB
        units: varh
    TotVArhImpQ1PhC:
      type: number
      description: Total VAr-hours Imported Q1 phase C. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ1PhC
        units: varh
    TotVArhImpQ2:
      type: number
      description: Total VAr-hours Imported Q2. Total Reactive Power Imported Quadrant 2. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ2
        units: varh
    TotVArhImpQ2PhA:
      type: number
      description: Total VAr-hours Imported Q2 phase A. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ2PhA
        units: varh
    TotVArhImpQ2PhB:
      type: number
      description: Total VAr-hours Imported Q2 phase B. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ2PhB
        units: varh
    TotVArhImpQ2PhC:
      type: number
      description: Total VAr-hours Imported Q2 phase C. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhImpQ2PhC
        units: varh
    TotVArhExpQ3:
      type: number
      description: Total VAr-hours Exported Q3. Total Reactive Power Exported Quadrant 3. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ3
        units: varh
    TotVArhExpQ3PhA:
      type: number
      description: Total VAr-hours Exported Q3 phase A. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ3PhA
        units: varh
    TotVArhExpQ3PhB:
      type: number
      description: Total VAr-hours Exported Q3 phase B. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ3PhB
        units: varh
    TotVArhExpQ3PhC:
      type: number
      description: Total VAr-hours Exported Q3 phase C. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ3PhC
        units: varh
    TotVArhExpQ4:
      type: number
      description: Total VAr-hours Exported Q4. Total Reactive Power Exported Quadrant 4. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ4
        units: varh
    TotVArhExpQ4PhA:
      type: number
      description: Total VAr-hours Exported Q4 Imported phase A. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ4PhA
        units: varh
    TotVArhExpQ4PhB:
      type: number
      description: Total VAr-hours Exported Q4 Imported phase B. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ4PhB
        units: varh
    TotVArhExpQ4PhC:
      type: number
      description: Total VAr-hours Exported Q4 Imported phase C. SunSpec type acc32 with scale factor TotVArh_SF; the value is given already scaled (register value x 10^TotVArh_SF).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#TotVArhExpQ4PhC
        units: varh
    Evt:
      type: array
      uniqueItems: true
      items:
        type: string
        enum:
        - M_EVENT_Power_Failure
        - M_EVENT_Under_Voltage
        - M_EVENT_Low_PF
        - M_EVENT_Over_Current
        - M_EVENT_Over_Voltage
        - M_EVENT_Missing_Sensor
        - M_EVENT_Reserved1
        - M_EVENT_Reserved2
        - M_EVENT_Reserved3
        - M_EVENT_Reserved4
        - M_EVENT_Reserved5
        - M_EVENT_Reserved6
        - M_EVENT_Reserved7
        - M_EVENT_Reserved8
        - M_EVENT_OEM01
        - M_EVENT_OEM02
        - M_EVENT_OEM03
        - M_EVENT_OEM04
        - M_EVENT_OEM05
        - M_EVENT_OEM06
        - M_EVENT_OEM07
        - M_EVENT_OEM08
        - M_EVENT_OEM09
        - M_EVENT_OEM10
        - M_EVENT_OEM11
        - M_EVENT_OEM12
        - M_EVENT_OEM13
        - M_EVENT_OEM14
        - M_EVENT_OEM15
      description: 'Events. Meter Event Flags. Bitfield: the array lists the names of the bits that are set (M_EVENT_Power_Failure=bit 2, M_EVENT_Under_Voltage=bit 3, M_EVENT_Low_PF=bit 4, M_EVENT_Over_Current=bit 5, M_EVENT_Over_Voltage=bit 6, M_EVENT_Missing_Sensor=bit 7, M_EVENT_Reserved1=bit 8, M_EVENT_Reserved2=bit 9, M_EVENT_Reserved3=bit 10, M_EVENT_Reserved4=bit 11, M_EVENT_Reserved5=bit 12, M_EVENT_Reserved6=bit 13, M_EVENT_Reserved7=bit 14, M_EVENT_Reserved8=bit 15, M_EVENT_OEM01=bit 16, M_EVENT_OEM02=bit 17, M_EVENT_OEM03=bit 18, M_EVENT_OEM04=bit 19, M_EVENT_OEM05=bit 20, M_EVENT_OEM06=bit 21, M_EVENT_OEM07=bit 22, M_EVENT_OEM08=bit 23, M_EVENT_OEM09=bit 24, M_EVENT_OEM10=bit 25, M_EVENT_OEM11=bit 26, M_EVENT_OEM12=bit 27, M_EVENT_OEM13=bit 28, M_EVENT_OEM14=bit 29, M_EVENT_OEM15=bit 30); an empty array means no bit set. SunSpec type bitfield32. Mandatory in SunSpec.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_203.json#Evt
  type: object
  description: wye-connect three phase (abcn) meter. SunSpec Information Model 203 (ac_meter_abcn), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.
  required:
  - id
  - type
  - A
  - AphA
  - AphB
  - AphC
  - PhV
  - PhVphA
  - PhVphB
  - PhVphC
  - PPV
  - PhVphAB
  - PhVphBC
  - PhVphCA
  - Hz
  - W
  - TotWhExp
  - TotWhImp
  - Evt
  x-version: 0.0.1
  x-model-tags: SunSpec,DER,Solar,PV,Inverter,Modbus,IEEE1547
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/ac_meter_abcn/schema.json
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

#### ac_meter_abcn NGSI-v2 key-values Example

Here is an example of a ac_meter_abcn in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ac_meter_abcn:ExampleSolar-EXM3P000045",
  "type": "ac_meter_abcn",
  "refCommon": "urn:ngsi-ld:common:ExampleSolar-EXM3P000045",
  "dateObserved": "2026-11-12T12:15:00Z",
  "A": 17.2,
  "AphA": 5.8,
  "AphB": 5.7,
  "AphC": 5.7,
  "PhV": 231.1,
  "PhVphA": 231.4,
  "PhVphB": 230.9,
  "PhVphC": 231.0,
  "PPV": 400.3,
  "PhVphAB": 400.5,
  "PhVphBC": 400.1,
  "PhVphCA": 400.3,
  "Hz": 50.01,
  "W": 1250,
  "WphA": 420,
  "WphB": 415,
  "WphC": 415,
  "VA": 1330,
  "VAR": -455,
  "PF": 94.0,
  "TotWhExp": 9652100,
  "TotWhImp": 4123500,
  "Evt": [],
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
}
```

</details>

#### ac_meter_abcn NGSI-v2 normalized Example

Here is an example of a ac_meter_abcn in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ac_meter_abcn:ExampleSolar-EXM3P000045",
  "type": "ac_meter_abcn",
  "refCommon": {
    "type": "URL",
    "value": "urn:ngsi-ld:common:ExampleSolar-EXM3P000045"
  },
  "dateObserved": {
    "type": "DateTime",
    "value": "2026-11-12T12:15:00Z"
  },
  "A": {
    "type": "Number",
    "value": 17.2
  },
  "AphA": {
    "type": "Number",
    "value": 5.8
  },
  "AphB": {
    "type": "Number",
    "value": 5.7
  },
  "AphC": {
    "type": "Number",
    "value": 5.7
  },
  "PhV": {
    "type": "Number",
    "value": 231.1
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
  "PPV": {
    "type": "Number",
    "value": 400.3
  },
  "PhVphAB": {
    "type": "Number",
    "value": 400.5
  },
  "PhVphBC": {
    "type": "Number",
    "value": 400.1
  },
  "PhVphCA": {
    "type": "Number",
    "value": 400.3
  },
  "Hz": {
    "type": "Number",
    "value": 50.01
  },
  "W": {
    "type": "Number",
    "value": 1250
  },
  "WphA": {
    "type": "Number",
    "value": 420
  },
  "WphB": {
    "type": "Number",
    "value": 415
  },
  "WphC": {
    "type": "Number",
    "value": 415
  },
  "VA": {
    "type": "Number",
    "value": 1330
  },
  "VAR": {
    "type": "Number",
    "value": -455
  },
  "PF": {
    "type": "Number",
    "value": 94.0
  },
  "TotWhExp": {
    "type": "Number",
    "value": 9652100
  },
  "TotWhImp": {
    "type": "Number",
    "value": 4123500
  },
  "Evt": {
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

#### ac_meter_abcn NGSI-LD key-values Example

Here is an example of a ac_meter_abcn in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ac_meter_abcn:ExampleSolar-EXM3P000045",
  "type": "ac_meter_abcn",
  "refCommon": "urn:ngsi-ld:common:ExampleSolar-EXM3P000045",
  "dateObserved": "2026-11-12T12:15:00Z",
  "A": 17.2,
  "AphA": 5.8,
  "AphB": 5.7,
  "AphC": 5.7,
  "PhV": 231.1,
  "PhVphA": 231.4,
  "PhVphB": 230.9,
  "PhVphC": 231.0,
  "PPV": 400.3,
  "PhVphAB": 400.5,
  "PhVphBC": 400.1,
  "PhVphCA": 400.3,
  "Hz": 50.01,
  "W": 1250,
  "WphA": 420,
  "WphB": 415,
  "WphC": 415,
  "VA": 1330,
  "VAR": -455,
  "PF": 94.0,
  "TotWhExp": 9652100,
  "TotWhImp": 4123500,
  "Evt": [],
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/ac_meter_abcn/context.jsonld"
  ]
}
```

</details>

#### ac_meter_abcn NGSI-LD normalized Example

Here is an example of a ac_meter_abcn in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ac_meter_abcn:ExampleSolar-EXM3P000045",
  "type": "ac_meter_abcn",
  "refCommon": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:common:ExampleSolar-EXM3P000045"
  },
  "dateObserved": {
    "type": "Property",
    "value": "2026-11-12T12:15:00Z"
  },
  "A": {
    "type": "Property",
    "value": 17.2
  },
  "AphA": {
    "type": "Property",
    "value": 5.8
  },
  "AphB": {
    "type": "Property",
    "value": 5.7
  },
  "AphC": {
    "type": "Property",
    "value": 5.7
  },
  "PhV": {
    "type": "Property",
    "value": 231.1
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
  "PPV": {
    "type": "Property",
    "value": 400.3
  },
  "PhVphAB": {
    "type": "Property",
    "value": 400.5
  },
  "PhVphBC": {
    "type": "Property",
    "value": 400.1
  },
  "PhVphCA": {
    "type": "Property",
    "value": 400.3
  },
  "Hz": {
    "type": "Property",
    "value": 50.01
  },
  "W": {
    "type": "Property",
    "value": 1250
  },
  "WphA": {
    "type": "Property",
    "value": 420
  },
  "WphB": {
    "type": "Property",
    "value": 415
  },
  "WphC": {
    "type": "Property",
    "value": 415
  },
  "VA": {
    "type": "Property",
    "value": 1330
  },
  "VAR": {
    "type": "Property",
    "value": -455
  },
  "PF": {
    "type": "Property",
    "value": 94.0
  },
  "TotWhExp": {
    "type": "Property",
    "value": 9652100
  },
  "TotWhImp": {
    "type": "Property",
    "value": 4123500
  },
  "Evt": {
    "type": "Property",
    "value": []
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/ac_meter_abcn/context.jsonld"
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

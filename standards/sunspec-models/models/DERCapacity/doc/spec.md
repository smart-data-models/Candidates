<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DERCapacity
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **DER Capacity. DER capacity model. SunSpec Information Model 702 (DERCapacity), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:DERCapacity:&lt;Mn&gt;-&lt;SN&gt; (manufacturer and serial number of the device).
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DERCapacity'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `refCommon[uri]`: The `common` entity (SunSpec model 1: manufacturer, model, serial number) of the device that exposes this SunSpec model. Not a SunSpec point (Smart Data Models addition): in SunSpec all models of a device are read from the same Modbus map, whose first model is always model 1. Model: [https://schema.org/URL](https://schema.org/URL)
- `WMaxRtg[number]`: Active Power Max Rating. Maximum active power rating at unity power factor in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WMaxRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WMaxRtg)
- `WOvrExtRtg[number]`: Active Power (Over-Excited) Rating. Active power rating at specified over-excited power factor in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WOvrExtRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WOvrExtRtg)
- `WOvrExtRtgPF[number]`: Specified Over-Excited PF. Specified over-excited power factor. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WOvrExtRtgPF](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WOvrExtRtgPF)
- `WUndExtRtg[number]`: Active Power (Under-Excited) Rating. Active power rating at specified under-excited power factor in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WUndExtRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WUndExtRtg)
- `WUndExtRtgPF[number]`: Specified Under-Excited PF. Specified under-excited power factor. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WUndExtRtgPF](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WUndExtRtgPF)
- `VAMaxRtg[number]`: Apparent Power Max Rating. Maximum apparent power rating in voltamperes. SunSpec type uint16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VAMaxRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VAMaxRtg)
- `VarMaxInjRtg[number]`: Reactive Power Injected Rating. Maximum injected reactive power rating in vars. SunSpec type uint16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VarMaxInjRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VarMaxInjRtg)
- `VarMaxAbsRtg[number]`: Reactive Power Absorbed Rating. Maximum absorbed reactive power rating in vars. SunSpec type uint16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VarMaxAbsRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VarMaxAbsRtg)
- `WChaRteMaxRtg[number]`: Charge Rate Max Rating. Maximum active power charge rate in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WChaRteMaxRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WChaRteMaxRtg)
- `WDisChaRteMaxRtg[number]`: Discharge Rate Max Rating. Maximum active power discharge rate in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Static value (does not change during operation). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WDisChaRteMaxRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WDisChaRteMaxRtg)
- `VAChaRteMaxRtg[number]`: Charge Rate Max VA Rating. Maximum apparent power charge rate in voltamperes. SunSpec type uint16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VAChaRteMaxRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VAChaRteMaxRtg)
- `VADisChaRteMaxRtg[number]`: Discharge Rate Max VA Rating. Maximum apparent power discharge rate in voltamperes. SunSpec type uint16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Static value (does not change during operation). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VADisChaRteMaxRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VADisChaRteMaxRtg)
- `VNomRtg[number]`: AC Voltage Nominal Rating. Voltages are LN for single phase DER (e.g. 120 V nominal), LL for split phase DER (e.g. 240 V nominal), and LL for three phase DER (e.g., 480 V nominal). SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VNomRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VNomRtg)
- `VMaxRtg[number]`: AC Voltage Max Rating. AC voltage maximum rating. Voltages are LN for single phase DER (e.g. 120 V nominal), LL for split phase DER (e.g. 240 V nominal), and LL for three phase DER (e.g., 480 V nominal). SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VMaxRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VMaxRtg)
- `VMinRtg[number]`: AC Voltage Min Rating. AC voltage minimum rating. Voltages are LN for single phase DER (e.g. 120 V nominal), LL for split phase DER (e.g. 240 V nominal), and LL for three phase DER (e.g., 480 V nominal). SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VMinRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VMinRtg)
- `AMaxRtg[number]`: AC Current Max Rating. AC current maximum rating in amps. SunSpec type uint16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Static value (does not change during operation). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#AMaxRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#AMaxRtg)
- `PFOvrExtRtg[number]`: PF Over-Excited Rating (Unused). Unused. Please use WOvrExtRtgPF. This point is duplicative of WOvrExtRtgPF. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Static value (does not change during operation). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#PFOvrExtRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#PFOvrExtRtg)
- `PFUndExtRtg[number]`: PF Under-Excited Rating (Unused). Unused. Please use WUndExtRtgPF. This point is duplicative of WUndExtRtgPF. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Static value (does not change during operation). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#PFUndExtRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#PFUndExtRtg)
- `ReactSusceptRtg[number]`: Reactive Susceptance. Reactive susceptance that remains connected to the Area EPS in the cease to energize and trip state. SunSpec type uint16 with scale factor S_SF; the value is given already scaled (register value x 10^S_SF). Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#ReactSusceptRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#ReactSusceptRtg)
- `NorOpCatRtg[string]`: Normal Operating Category. Normal operating performance category as specified in IEEE 1547-2018. Values are the SunSpec symbol names (CAT_A=0, CAT_B=1). SunSpec type enum16. Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#NorOpCatRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#NorOpCatRtg)
- `AbnOpCatRtg[string]`: Abnormal Operating Category. Abnormal operating performance category as specified in IEEE 1547-2018. Values are the SunSpec symbol names (CAT_1=0, CAT_2=1, CAT_3=2). SunSpec type enum16. Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#AbnOpCatRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#AbnOpCatRtg)
- `CtrlModes[array]`: Supported Control Modes. Supported control mode functions. Bitfield: the array lists the names of the bits that are set (MAX_W=bit 0, FIXED_W=bit 1, FIXED_VAR=bit 2, FIXED_PF=bit 3, VOLT_VAR=bit 4, FREQ_WATT=bit 5, DYN_REACT_CURR=bit 6, LV_TRIP=bit 7, HV_TRIP=bit 8, WATT_VAR=bit 9, VOLT_WATT=bit 10, SCHEDULED=bit 11, LF_TRIP=bit 12, HF_TRIP=bit 13); an empty array means no bit set. SunSpec type bitfield32. Static value (does not change during operation). Standards: IEEE 1547-2018. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#CtrlModes](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#CtrlModes)
- `IntIslandCatRtg[array]`: Intentional Island Categories. Bitfield: the array lists the names of the bits that are set (UNCATEGORIZED=bit 0, INT_ISL_CAPABLE=bit 1, BLACK_START_CAPABLE=bit 2, ISOCH_CAPABLE=bit 3); an empty array means no bit set. SunSpec type bitfield16. Static value (does not change during operation). Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#IntIslandCatRtg](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#IntIslandCatRtg)
- `WMax[number]`: Active Power Max Setting. Maximum active power setting used to adjust maximum active power setting. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WMax](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WMax)
- `WMaxOvrExt[number]`: Active Power (Over-Excited) Setting. Active power setting at specified over-excited power factor in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WMaxOvrExt](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WMaxOvrExt)
- `WOvrExtPF[number]`: Specified Over-Excited PF. Specified over-excited power factor. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WOvrExtPF](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WOvrExtPF)
- `WMaxUndExt[number]`: Active Power (Under-Excited) Setting. Active power setting at specified under-excited power factor in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WMaxUndExt](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WMaxUndExt)
- `WUndExtPF[number]`: Specified Under-Excited PF. Specified under-excited power factor. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WUndExtPF](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WUndExtPF)
- `VAMax[number]`: Apparent Power Max Setting. Maximum apparent power setting used to adjust maximum apparent power rating. SunSpec type uint16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VAMax](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VAMax)
- `VarMaxInj[number]`: Reactive Power Injected Setting. Maximum injected reactive power setting used to adjust maximum injected reactive power rating. SunSpec type uint16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VarMaxInj](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VarMaxInj)
- `VarMaxAbs[number]`: Reactive Power Absorbed Setting. Maximum absorbed reactive power setting used to adjust maximum absorbed reactive power rating. SunSpec type uint16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VarMaxAbs](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VarMaxAbs)
- `WChaRteMax[number]`: Charge Rate Max Setting. Maximum active power charge rate setting used to adjust maximum active power charge rate rating. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WChaRteMax](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WChaRteMax)
- `WDisChaRteMax[number]`: Discharge Rate Max Setting. Maximum active power discharge rate setting used to adjust maximum active power discharge rate rating. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WDisChaRteMax](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WDisChaRteMax)
- `VAChaRteMax[number]`: Charge Rate Max VA Setting. Maximum apparent power charge rate setting used to adjust maximum apparent power charge rate rating. SunSpec type uint16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VAChaRteMax](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VAChaRteMax)
- `VADisChaRteMax[number]`: Discharge Rate Max VA Setting. Maximum apparent power discharge rate setting used to adjust maximum apparent power discharge rate rating. SunSpec type uint16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VADisChaRteMax](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VADisChaRteMax)
- `VNom[number]`: Nominal AC Voltage Setting. Voltages are LN for single phase DER (e.g. 120 V nominal), LL for split phase DER (e.g. 240 V nominal), and LL for three phase DER (e.g., 480 V nominal). SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VNom](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VNom)
- `VMax[number]`: AC Voltage Max Setting. AC voltage maximum setting used to adjust AC voltage maximum rating. Voltages are LN for single phase DER (e.g. 120 V nominal), LL for split phase DER (e.g. 240 V nominal), and LL for three phase DER (e.g., 480 V nominal). SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VMax](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VMax)
- `VMin[number]`: AC Voltage Min Setting. AC voltage minimum setting used to adjust AC voltage minimum rating. Voltages are LN for single phase DER (e.g. 120 V nominal), LL for split phase DER (e.g. 240 V nominal), and LL for three phase DER (e.g., 480 V nominal). SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VMin](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VMin)
- `AMax[number]`: AC Current Max Setting. Maximum AC current setting used to adjust maximum AC current rating. SunSpec type uint16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#AMax](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#AMax)
- `PFOvrExt[number]`: PF Over-Excited Setting (Unused). Unused. Please use WOvrExtPF. This point is duplicative of WOvrExtPF. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#PFOvrExt](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#PFOvrExt)
- `PFUndExt[number]`: PF Under-Excited Setting (Unused). Unused. Please use WUndExtPF. This point is duplicative of WUndExtPF. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#PFUndExt](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#PFUndExt)
- `IntIslandCat[array]`: Intentional Island Categories. Bitfield: the array lists the names of the bits that are set (UNCATEGORIZED=bit 0, INT_ISL_CAPABLE=bit 1, BLACK_START_CAPABLE=bit 2, ISOCH_CAPABLE=bit 3); an empty array means no bit set. SunSpec type bitfield16. Read-write setting. Model: [https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#IntIslandCat](https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#IntIslandCat)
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
DERCapacity:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:DERCapacity:<Mn>-<SN> (manufacturer and serial number of the device).'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - DERCapacity
      description: NGSI-LD Entity type. It must be equal to 'DERCapacity'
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
    WMaxRtg:
      type: number
      description: 'Active Power Max Rating. Maximum active power rating at unity power factor in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WMaxRtg
        units: W
    WOvrExtRtg:
      type: number
      description: 'Active Power (Over-Excited) Rating. Active power rating at specified over-excited power factor in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WOvrExtRtg
        units: W
    WOvrExtRtgPF:
      type: number
      description: 'Specified Over-Excited PF. Specified over-excited power factor. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WOvrExtRtgPF
    WUndExtRtg:
      type: number
      description: 'Active Power (Under-Excited) Rating. Active power rating at specified under-excited power factor in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WUndExtRtg
        units: W
    WUndExtRtgPF:
      type: number
      description: 'Specified Under-Excited PF. Specified under-excited power factor. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WUndExtRtgPF
    VAMaxRtg:
      type: number
      description: 'Apparent Power Max Rating. Maximum apparent power rating in voltamperes. SunSpec type uint16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VAMaxRtg
        units: VA
    VarMaxInjRtg:
      type: number
      description: 'Reactive Power Injected Rating. Maximum injected reactive power rating in vars. SunSpec type uint16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VarMaxInjRtg
        units: Var
    VarMaxAbsRtg:
      type: number
      description: 'Reactive Power Absorbed Rating. Maximum absorbed reactive power rating in vars. SunSpec type uint16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VarMaxAbsRtg
        units: Var
    WChaRteMaxRtg:
      type: number
      description: 'Charge Rate Max Rating. Maximum active power charge rate in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WChaRteMaxRtg
        units: W
    WDisChaRteMaxRtg:
      type: number
      description: Discharge Rate Max Rating. Maximum active power discharge rate in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Static value (does not change during operation).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WDisChaRteMaxRtg
        units: W
    VAChaRteMaxRtg:
      type: number
      description: 'Charge Rate Max VA Rating. Maximum apparent power charge rate in voltamperes. SunSpec type uint16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VAChaRteMaxRtg
        units: VA
    VADisChaRteMaxRtg:
      type: number
      description: Discharge Rate Max VA Rating. Maximum apparent power discharge rate in voltamperes. SunSpec type uint16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Static value (does not change during operation).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VADisChaRteMaxRtg
        units: VA
    VNomRtg:
      type: number
      description: 'AC Voltage Nominal Rating. Voltages are LN for single phase DER (e.g. 120 V nominal), LL for split phase DER (e.g. 240 V nominal), and LL for three phase DER (e.g., 480 V nominal). SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VNomRtg
        units: V
    VMaxRtg:
      type: number
      description: 'AC Voltage Max Rating. AC voltage maximum rating. Voltages are LN for single phase DER (e.g. 120 V nominal), LL for split phase DER (e.g. 240 V nominal), and LL for three phase DER (e.g., 480 V nominal). SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VMaxRtg
        units: V
    VMinRtg:
      type: number
      description: 'AC Voltage Min Rating. AC voltage minimum rating. Voltages are LN for single phase DER (e.g. 120 V nominal), LL for split phase DER (e.g. 240 V nominal), and LL for three phase DER (e.g., 480 V nominal). SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VMinRtg
        units: V
    AMaxRtg:
      type: number
      description: AC Current Max Rating. AC current maximum rating in amps. SunSpec type uint16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Static value (does not change during operation).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#AMaxRtg
        units: A
    PFOvrExtRtg:
      type: number
      description: PF Over-Excited Rating (Unused). Unused. Please use WOvrExtRtgPF. This point is duplicative of WOvrExtRtgPF. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Static value (does not change during operation).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#PFOvrExtRtg
    PFUndExtRtg:
      type: number
      description: PF Under-Excited Rating (Unused). Unused. Please use WUndExtRtgPF. This point is duplicative of WUndExtRtgPF. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Static value (does not change during operation).
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#PFUndExtRtg
    ReactSusceptRtg:
      type: number
      description: 'Reactive Susceptance. Reactive susceptance that remains connected to the Area EPS in the cease to energize and trip state. SunSpec type uint16 with scale factor S_SF; the value is given already scaled (register value x 10^S_SF). Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#ReactSusceptRtg
        units: S
    NorOpCatRtg:
      type: string
      enum:
      - CAT_A
      - CAT_B
      description: 'Normal Operating Category. Normal operating performance category as specified in IEEE 1547-2018. Values are the SunSpec symbol names (CAT_A=0, CAT_B=1). SunSpec type enum16. Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#NorOpCatRtg
    AbnOpCatRtg:
      type: string
      enum:
      - CAT_1
      - CAT_2
      - CAT_3
      description: 'Abnormal Operating Category. Abnormal operating performance category as specified in IEEE 1547-2018. Values are the SunSpec symbol names (CAT_1=0, CAT_2=1, CAT_3=2). SunSpec type enum16. Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#AbnOpCatRtg
    CtrlModes:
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
        - LV_TRIP
        - HV_TRIP
        - WATT_VAR
        - VOLT_WATT
        - SCHEDULED
        - LF_TRIP
        - HF_TRIP
      description: 'Supported Control Modes. Supported control mode functions. Bitfield: the array lists the names of the bits that are set (MAX_W=bit 0, FIXED_W=bit 1, FIXED_VAR=bit 2, FIXED_PF=bit 3, VOLT_VAR=bit 4, FREQ_WATT=bit 5, DYN_REACT_CURR=bit 6, LV_TRIP=bit 7, HV_TRIP=bit 8, WATT_VAR=bit 9, VOLT_WATT=bit 10, SCHEDULED=bit 11, LF_TRIP=bit 12, HF_TRIP=bit 13); an empty array means no bit set. SunSpec type bitfield32. Static value (does not change during operation). Standards: IEEE 1547-2018.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#CtrlModes
    IntIslandCatRtg:
      type: array
      uniqueItems: true
      items:
        type: string
        enum:
        - UNCATEGORIZED
        - INT_ISL_CAPABLE
        - BLACK_START_CAPABLE
        - ISOCH_CAPABLE
      description: 'Intentional Island Categories. Bitfield: the array lists the names of the bits that are set (UNCATEGORIZED=bit 0, INT_ISL_CAPABLE=bit 1, BLACK_START_CAPABLE=bit 2, ISOCH_CAPABLE=bit 3); an empty array means no bit set. SunSpec type bitfield16. Static value (does not change during operation).'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#IntIslandCatRtg
    WMax:
      type: number
      description: Active Power Max Setting. Maximum active power setting used to adjust maximum active power setting. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WMax
        units: W
    WMaxOvrExt:
      type: number
      description: Active Power (Over-Excited) Setting. Active power setting at specified over-excited power factor in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WMaxOvrExt
        units: W
    WOvrExtPF:
      type: number
      description: Specified Over-Excited PF. Specified over-excited power factor. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WOvrExtPF
    WMaxUndExt:
      type: number
      description: Active Power (Under-Excited) Setting. Active power setting at specified under-excited power factor in watts. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WMaxUndExt
        units: W
    WUndExtPF:
      type: number
      description: Specified Under-Excited PF. Specified under-excited power factor. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WUndExtPF
    VAMax:
      type: number
      description: Apparent Power Max Setting. Maximum apparent power setting used to adjust maximum apparent power rating. SunSpec type uint16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VAMax
        units: VA
    VarMaxInj:
      type: number
      description: Reactive Power Injected Setting. Maximum injected reactive power setting used to adjust maximum injected reactive power rating. SunSpec type uint16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VarMaxInj
        units: Var
    VarMaxAbs:
      type: number
      description: Reactive Power Absorbed Setting. Maximum absorbed reactive power setting used to adjust maximum absorbed reactive power rating. SunSpec type uint16 with scale factor Var_SF; the value is given already scaled (register value x 10^Var_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VarMaxAbs
        units: Var
    WChaRteMax:
      type: number
      description: Charge Rate Max Setting. Maximum active power charge rate setting used to adjust maximum active power charge rate rating. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WChaRteMax
        units: W
    WDisChaRteMax:
      type: number
      description: Discharge Rate Max Setting. Maximum active power discharge rate setting used to adjust maximum active power discharge rate rating. SunSpec type uint16 with scale factor W_SF; the value is given already scaled (register value x 10^W_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#WDisChaRteMax
        units: W
    VAChaRteMax:
      type: number
      description: Charge Rate Max VA Setting. Maximum apparent power charge rate setting used to adjust maximum apparent power charge rate rating. SunSpec type uint16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VAChaRteMax
        units: VA
    VADisChaRteMax:
      type: number
      description: Discharge Rate Max VA Setting. Maximum apparent power discharge rate setting used to adjust maximum apparent power discharge rate rating. SunSpec type uint16 with scale factor VA_SF; the value is given already scaled (register value x 10^VA_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VADisChaRteMax
        units: VA
    VNom:
      type: number
      description: Nominal AC Voltage Setting. Voltages are LN for single phase DER (e.g. 120 V nominal), LL for split phase DER (e.g. 240 V nominal), and LL for three phase DER (e.g., 480 V nominal). SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VNom
        units: V
    VMax:
      type: number
      description: AC Voltage Max Setting. AC voltage maximum setting used to adjust AC voltage maximum rating. Voltages are LN for single phase DER (e.g. 120 V nominal), LL for split phase DER (e.g. 240 V nominal), and LL for three phase DER (e.g., 480 V nominal). SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VMax
        units: V
    VMin:
      type: number
      description: AC Voltage Min Setting. AC voltage minimum setting used to adjust AC voltage minimum rating. Voltages are LN for single phase DER (e.g. 120 V nominal), LL for split phase DER (e.g. 240 V nominal), and LL for three phase DER (e.g., 480 V nominal). SunSpec type uint16 with scale factor V_SF; the value is given already scaled (register value x 10^V_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#VMin
        units: V
    AMax:
      type: number
      description: AC Current Max Setting. Maximum AC current setting used to adjust maximum AC current rating. SunSpec type uint16 with scale factor A_SF; the value is given already scaled (register value x 10^A_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#AMax
        units: A
    PFOvrExt:
      type: number
      description: PF Over-Excited Setting (Unused). Unused. Please use WOvrExtPF. This point is duplicative of WOvrExtPF. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#PFOvrExt
    PFUndExt:
      type: number
      description: PF Under-Excited Setting (Unused). Unused. Please use WUndExtPF. This point is duplicative of WUndExtPF. SunSpec type uint16 with scale factor PF_SF; the value is given already scaled (register value x 10^PF_SF). Read-write setting.
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#PFUndExt
    IntIslandCat:
      type: array
      uniqueItems: true
      items:
        type: string
        enum:
        - UNCATEGORIZED
        - INT_ISL_CAPABLE
        - BLACK_START_CAPABLE
        - ISOCH_CAPABLE
      description: 'Intentional Island Categories. Bitfield: the array lists the names of the bits that are set (UNCATEGORIZED=bit 0, INT_ISL_CAPABLE=bit 1, BLACK_START_CAPABLE=bit 2, ISOCH_CAPABLE=bit 3); an empty array means no bit set. SunSpec type bitfield16. Read-write setting.'
      x-ngsi:
        type: Property
        model: https://github.com/sunspec/models/blob/v2026-04-20/json/model_702.json#IntIslandCat
  type: object
  description: DER Capacity. DER capacity model. SunSpec Information Model 702 (DERCapacity), sunspec/models v2026-04-20. Point names kept verbatim; values are given already scaled, so the scale-factor (*_SF), padding and model framing (ID, L) points are left out.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SunSpec,DER,Solar,PV,Inverter,Modbus,IEEE1547
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/DERCapacity/schema.json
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

#### DERCapacity NGSI-v2 key-values Example

Here is an example of a DERCapacity in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERCapacity:ExampleSolar-EXS10K3P000123",
  "type": "DERCapacity",
  "refCommon": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "WMaxRtg": 10000,
  "WOvrExtRtg": 9000,
  "WOvrExtRtgPF": 0.9,
  "WUndExtRtg": 9000,
  "WUndExtRtgPF": 0.9,
  "VAMaxRtg": 10000,
  "VarMaxInjRtg": 4400,
  "VarMaxAbsRtg": 4400,
  "WChaRteMaxRtg": 5000,
  "WDisChaRteMaxRtg": 5000,
  "VAChaRteMaxRtg": 5000,
  "VADisChaRteMaxRtg": 5000,
  "VNomRtg": 230,
  "VMaxRtg": 264.5,
  "VMinRtg": 184,
  "AMaxRtg": 16,
  "NorOpCatRtg": "CAT_B",
  "AbnOpCatRtg": "CAT_2",
  "CtrlModes": [
    "MAX_W",
    "FIXED_W",
    "FIXED_VAR",
    "FIXED_PF",
    "VOLT_VAR",
    "FREQ_WATT",
    "LV_TRIP",
    "HV_TRIP",
    "WATT_VAR",
    "VOLT_WATT",
    "LF_TRIP",
    "HF_TRIP"
  ],
  "IntIslandCatRtg": [
    "UNCATEGORIZED"
  ],
  "WMax": 10000,
  "VAMax": 10000,
  "VarMaxInj": 4400,
  "VarMaxAbs": 4400,
  "WChaRteMax": 5000,
  "WDisChaRteMax": 5000,
  "VNom": 230,
  "VMax": 253,
  "VMin": 195.5,
  "AMax": 16,
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
}
```

</details>

#### DERCapacity NGSI-v2 normalized Example

Here is an example of a DERCapacity in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERCapacity:ExampleSolar-EXS10K3P000123",
  "type": "DERCapacity",
  "refCommon": {
    "type": "URL",
    "value": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123"
  },
  "WMaxRtg": {
    "type": "Number",
    "value": 10000
  },
  "WOvrExtRtg": {
    "type": "Number",
    "value": 9000
  },
  "WOvrExtRtgPF": {
    "type": "Number",
    "value": 0.9
  },
  "WUndExtRtg": {
    "type": "Number",
    "value": 9000
  },
  "WUndExtRtgPF": {
    "type": "Number",
    "value": 0.9
  },
  "VAMaxRtg": {
    "type": "Number",
    "value": 10000
  },
  "VarMaxInjRtg": {
    "type": "Number",
    "value": 4400
  },
  "VarMaxAbsRtg": {
    "type": "Number",
    "value": 4400
  },
  "WChaRteMaxRtg": {
    "type": "Number",
    "value": 5000
  },
  "WDisChaRteMaxRtg": {
    "type": "Number",
    "value": 5000
  },
  "VAChaRteMaxRtg": {
    "type": "Number",
    "value": 5000
  },
  "VADisChaRteMaxRtg": {
    "type": "Number",
    "value": 5000
  },
  "VNomRtg": {
    "type": "Number",
    "value": 230
  },
  "VMaxRtg": {
    "type": "Number",
    "value": 264.5
  },
  "VMinRtg": {
    "type": "Number",
    "value": 184
  },
  "AMaxRtg": {
    "type": "Number",
    "value": 16
  },
  "NorOpCatRtg": {
    "type": "Text",
    "value": "CAT_B"
  },
  "AbnOpCatRtg": {
    "type": "Text",
    "value": "CAT_2"
  },
  "CtrlModes": {
    "type": "StructuredValue",
    "value": [
      "MAX_W",
      "FIXED_W",
      "FIXED_VAR",
      "FIXED_PF",
      "VOLT_VAR",
      "FREQ_WATT",
      "LV_TRIP",
      "HV_TRIP",
      "WATT_VAR",
      "VOLT_WATT",
      "LF_TRIP",
      "HF_TRIP"
    ]
  },
  "IntIslandCatRtg": {
    "type": "StructuredValue",
    "value": [
      "UNCATEGORIZED"
    ]
  },
  "WMax": {
    "type": "Number",
    "value": 10000
  },
  "VAMax": {
    "type": "Number",
    "value": 10000
  },
  "VarMaxInj": {
    "type": "Number",
    "value": 4400
  },
  "VarMaxAbs": {
    "type": "Number",
    "value": 4400
  },
  "WChaRteMax": {
    "type": "Number",
    "value": 5000
  },
  "WDisChaRteMax": {
    "type": "Number",
    "value": 5000
  },
  "VNom": {
    "type": "Number",
    "value": 230
  },
  "VMax": {
    "type": "Number",
    "value": 253
  },
  "VMin": {
    "type": "Number",
    "value": 195.5
  },
  "AMax": {
    "type": "Number",
    "value": 16
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
  }
}
```

</details>

#### DERCapacity NGSI-LD key-values Example

Here is an example of a DERCapacity in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERCapacity:ExampleSolar-EXS10K3P000123",
  "type": "DERCapacity",
  "refCommon": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123",
  "WMaxRtg": 10000,
  "WOvrExtRtg": 9000,
  "WOvrExtRtgPF": 0.9,
  "WUndExtRtg": 9000,
  "WUndExtRtgPF": 0.9,
  "VAMaxRtg": 10000,
  "VarMaxInjRtg": 4400,
  "VarMaxAbsRtg": 4400,
  "WChaRteMaxRtg": 5000,
  "WDisChaRteMaxRtg": 5000,
  "VAChaRteMaxRtg": 5000,
  "VADisChaRteMaxRtg": 5000,
  "VNomRtg": 230,
  "VMaxRtg": 264.5,
  "VMinRtg": 184,
  "AMaxRtg": 16,
  "NorOpCatRtg": "CAT_B",
  "AbnOpCatRtg": "CAT_2",
  "CtrlModes": [
    "MAX_W",
    "FIXED_W",
    "FIXED_VAR",
    "FIXED_PF",
    "VOLT_VAR",
    "FREQ_WATT",
    "LV_TRIP",
    "HV_TRIP",
    "WATT_VAR",
    "VOLT_WATT",
    "LF_TRIP",
    "HF_TRIP"
  ],
  "IntIslandCatRtg": [
    "UNCATEGORIZED"
  ],
  "WMax": 10000,
  "VAMax": 10000,
  "VarMaxInj": 4400,
  "VarMaxAbs": 4400,
  "WChaRteMax": 5000,
  "WDisChaRteMax": 5000,
  "VNom": 230,
  "VMax": 253,
  "VMin": 195.5,
  "AMax": 16,
  "source": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/DERCapacity/context.jsonld"
  ]
}
```

</details>

#### DERCapacity NGSI-LD normalized Example

Here is an example of a DERCapacity in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DERCapacity:ExampleSolar-EXS10K3P000123",
  "type": "DERCapacity",
  "refCommon": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:common:ExampleSolar-EXS10K3P000123"
  },
  "WMaxRtg": {
    "type": "Property",
    "value": 10000
  },
  "WOvrExtRtg": {
    "type": "Property",
    "value": 9000
  },
  "WOvrExtRtgPF": {
    "type": "Property",
    "value": 0.9
  },
  "WUndExtRtg": {
    "type": "Property",
    "value": 9000
  },
  "WUndExtRtgPF": {
    "type": "Property",
    "value": 0.9
  },
  "VAMaxRtg": {
    "type": "Property",
    "value": 10000
  },
  "VarMaxInjRtg": {
    "type": "Property",
    "value": 4400
  },
  "VarMaxAbsRtg": {
    "type": "Property",
    "value": 4400
  },
  "WChaRteMaxRtg": {
    "type": "Property",
    "value": 5000
  },
  "WDisChaRteMaxRtg": {
    "type": "Property",
    "value": 5000
  },
  "VAChaRteMaxRtg": {
    "type": "Property",
    "value": 5000
  },
  "VADisChaRteMaxRtg": {
    "type": "Property",
    "value": 5000
  },
  "VNomRtg": {
    "type": "Property",
    "value": 230
  },
  "VMaxRtg": {
    "type": "Property",
    "value": 264.5
  },
  "VMinRtg": {
    "type": "Property",
    "value": 184
  },
  "AMaxRtg": {
    "type": "Property",
    "value": 16
  },
  "NorOpCatRtg": {
    "type": "Property",
    "value": "CAT_B"
  },
  "AbnOpCatRtg": {
    "type": "Property",
    "value": "CAT_2"
  },
  "CtrlModes": {
    "type": "Property",
    "value": [
      "MAX_W",
      "FIXED_W",
      "FIXED_VAR",
      "FIXED_PF",
      "VOLT_VAR",
      "FREQ_WATT",
      "LV_TRIP",
      "HV_TRIP",
      "WATT_VAR",
      "VOLT_WATT",
      "LF_TRIP",
      "HF_TRIP"
    ]
  },
  "IntIslandCatRtg": {
    "type": "Property",
    "value": [
      "UNCATEGORIZED"
    ]
  },
  "WMax": {
    "type": "Property",
    "value": 10000
  },
  "VAMax": {
    "type": "Property",
    "value": 10000
  },
  "VarMaxInj": {
    "type": "Property",
    "value": 4400
  },
  "VarMaxAbs": {
    "type": "Property",
    "value": 4400
  },
  "WChaRteMax": {
    "type": "Property",
    "value": 5000
  },
  "WDisChaRteMax": {
    "type": "Property",
    "value": 5000
  },
  "VNom": {
    "type": "Property",
    "value": 230
  },
  "VMax": {
    "type": "Property",
    "value": 253
  },
  "VMin": {
    "type": "Property",
    "value": 195.5
  },
  "AMax": {
    "type": "Property",
    "value": 16
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no open SunSpec device data). A fictitious 10 kW three-phase hybrid PV + battery inverter (manufacturer 'ExampleSolar', serial EXS10K3P000123) and its grid meter at 12:15 UTC on a sunny day; values are consistent across the models. Structure: SunSpec Information Models (sunspec/models v2026-04-20), Apache-2.0, SunSpec Alliance."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/sunspec-models/models/DERCapacity/context.jsonld"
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

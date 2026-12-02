<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Runway
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **&lt;font color=#333333&gt;A defined rectangular area on a land or a water aerodrome/heliport prepared for the landing and take-off of aircraft. Note: this includes the concept of Final Approach and Take-Off Area (FATO) for helicopters.&lt;/font&gt; (AIXM 5.2 feature Runway. One NGSI-LD entity per AIXM feature; its attributes are the properties of one TimeSlice, normally the current BASELINE, flattened at entity level, with validTime and the other TimeSlice properties kept as attributes. Property names kept verbatim; nested AIXM &lt;&lt;object&gt;&gt; types keep their structure.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Runway:&lt;gml:identifier UUID&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Runway'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `identifier[uuid]`: gml:identifier of the AIXM feature (codeSpace urn:uuid:): a UUID that stays the same in every TimeSlice of the feature. The NGSI-LD id is urn:ngsi-ld:&lt;feature&gt;:&lt;identifier&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeature.html#identifier](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeature.html#identifier)
- `validTime[object]`: gml:validTime of the TimeSlice whose properties are carried by this entity: the period during which these values are effective. The efffectivity of the TimeSlice. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#validTime](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#validTime)
  - `beginPosition[date-time]`: gml:beginPosition of the gml:TimePeriod.
  - `endPosition[date-time]`: gml:endPosition of the gml:TimePeriod. Absent when the end is indeterminate (indeterminatePosition='unknown'), i.e. until further notice.
- `interpretation[string]`: Property indicating how the timeslice is to be interpreted. See the AIXM Temporality model for details. Normally BASELINE (or SNAPSHOT) for an NGSI-LD entity, which carries the full state of the feature. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#interpretation](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#interpretation)
- `sequenceNumber[integer]`: Used for the identification of the Time Slice concerned. See the AIXM Temporality model for details. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#sequenceNumber](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#sequenceNumber)
- `correctionNumber[integer]`: Used for indicating the order of the corrections of a Time Slice. See the AIXM Temporality model for details. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#correctionNumber](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#correctionNumber)
- `featureLifetime[object]`: The start and end of life of the feature. See the AIXM Temporality model for details. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#featureLifetime](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#featureLifetime)
  - `beginPosition[date-time]`: gml:beginPosition of the gml:TimePeriod.
  - `endPosition[date-time]`: gml:endPosition of the gml:TimePeriod. Absent when the end is indeterminate (indeterminatePosition='unknown'), i.e. until further notice.
- `designator[string]`: The designator of a runway, used to uniquely identify it at an airport/heliport. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#designator](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#designator)
- `aixmType[string]`: AIXM property 'type', renamed to aixmType (NGSI-LD reserved term). The type can be either runway for airplanes or Final Approach and Take-off Area (FATO) for helicopters. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#type](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#type)
- `nominalLength[object]`: The declared longitudinal extent of the runway for operational (performance) calculations. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#nominalLength](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#nominalLength)
  - `value[number]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `nominalWidth[object]`: The declared transversal extent of the runway for operational (performance) calculations. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#nominalWidth](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#nominalWidth)
  - `value[number]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `widthShoulder[object]`: The runway shoulder width. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#widthShoulder](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#widthShoulder)
  - `value[number]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `lengthStrip[object]`: The physical length of the strip. Where a strip is a defined area including the runway and, if applicable, the stopway. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#lengthStrip](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#lengthStrip)
  - `value[number]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `widthStrip[object]`: The physical width of the strip. Where a strip is a defined area including the runway and, if applicable, the stopway. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#widthStrip](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#widthStrip)
  - `value[number]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `lengthOffset[object]`: A value specifying the longitudinal offset of the strip, when it is not symmetrically extended beyond the two runway ends. Where a strip is a defined area including the runway and, if applicable, the stopway. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#lengthOffset](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#lengthOffset)
  - `value[number]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `widthOffset[object]`: A value specifying the lateral offset of the strip, when it is not symmetrically extended beyond the two runway edges. Where a strip is a defined area including the runway and, if applicable, the stopway. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#widthOffset](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#widthOffset)
  - `value[number]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `abandoned[string]`: An indicator that the surface is no longer in operational use, but is still physically present and visible, although usually in a degraded state. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#abandoned](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#abandoned)
- `surfaceProperties[object]`: Identifies the surface characteristics of the runway. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#surfaceProperties](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#surfaceProperties)
  - `composition[string]`: The type of the predominant material of which a surface of the movement area is composed. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
  - `preparation[string]`: The preparation technique(s) applied to a surface composition. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
  - `surfaceCondition[string]`: The quality of the surface of an airport surface. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
  - `classPCN[number]`: The bearing strength of a pavement for unrestricted operations.
  - `pavementTypePCN[string]`: The pavement behaviour (rigid or flexible) used for determining the Pavement Classification Number (PCN). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
  - `pavementSubgradePCN[string]`: An indication of the pavement subgrade strength related to the Pavement Classification Number (PCN). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
  - `maxTyrePressurePCN[string]`: The maximum allowable tire pressure category related to the Pavement Classification Number (PCN), as a category. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
  - `evaluationMethodPCN[string]`: The method used to rate a runway pavement. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
  - `classLCN[number]`: A value which denotes the peak bearing moment the surface can handle repeatedly without shortening its service life.
  - `weightSIWL[object]`: One of the characteristics of a surface that represents the maximum calculated load on each tire of a landing gear assembly that a movement area surface can support
  - `tyrePressureSIWL[object]`: One of the characteristics of a surface that represents the maximum aircraft tire pressure that a movement area surface can support
  - `weightAUW[object]`: One of the characteristics of a surface that represents the maximum total value of the weight of an aircraft that a movement area surface may support, regardless of the landing gear configuration of the aircraft
  - `annotation[array]`: annotation
  - `classPCR[number]`: The bearing strength of a pavement for unrestricted operations, according to the Pavement Classification Rating (PCR).
  - `pavementTypePCR[string]`: The pavement behaviour (rigid or flexible) used for determining the pavement strength according to the Pavement Classification Rating (PCR). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
  - `pavementSubgradePCR[string]`: An indication of the pavement subgrade strength according to the Pavement Classification Rating (PCR). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
  - `maxTyrePressurePCR[string]`: The maximum allowable tire pressure category related to the Pavement Classification Rating (PCR). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
  - `evaluationMethodPCR[string]`: The method used to rate a runway pavement related to the Pavement Classification Rating (PCR). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
- `associatedAirportHeliport[uri]`: Identifies the Airport where the Runway is situated. Reference to the AIXM feature AirportHeliport: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#associatedAirportHeliport](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#associatedAirportHeliport)
- `overallContaminant[array]`: Identifies the contaminant of the runway. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#overallContaminant](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#overallContaminant)
- `annotation[array]`: . Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#annotation.](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#annotation.)
- `areaContaminant[array]`: Area contamination of a runway. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#areaContaminant](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#areaContaminant)
- `referenceCodeFieldLength[string]`: The highest value of the aeroplane reference field lengths of the aeroplanes for which the runway is intended. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#referenceCodeFieldLength](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#referenceCodeFieldLength)
- `referenceCodeWingspan[string]`: The greatest wingspan of the aeroplanes for which the facility is intended. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#referenceCodeWingspan](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#referenceCodeWingspan)
- `depth[object]`: The depth of the water measured at low water level in the water runway should not be less than 1.8 m (6 ft.) or less than 0.3 m below the hull or floats when the seaplane is stationary and loaded to maximum takeoff weight. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#depth](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#depth)
  - `value[number]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `identifier`
- `interpretation`
- `type`
- `validTime`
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
Runway:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Runway:<gml:identifier UUID>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Runway
      description: NGSI-LD Entity type. It must be equal to 'Runway'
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
    identifier:
      type: string
      format: uuid
      description: 'gml:identifier of the AIXM feature (codeSpace urn:uuid:): a UUID that stays the same in every TimeSlice of the feature. The NGSI-LD id is urn:ngsi-ld:<feature>:<identifier>.'
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeature.html#identifier
    validTime:
      type: object
      properties:
        beginPosition:
          type: string
          format: date-time
          description: gml:beginPosition of the gml:TimePeriod.
        endPosition:
          type: string
          format: date-time
          description: gml:endPosition of the gml:TimePeriod. Absent when the end is indeterminate (indeterminatePosition='unknown'), i.e. until further notice.
      required:
      - beginPosition
      additionalProperties: false
      description: 'gml:validTime of the TimeSlice whose properties are carried by this entity: the period during which these values are effective. The efffectivity of the TimeSlice.'
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#validTime
    interpretation:
      type: string
      enum:
      - BASELINE
      - SNAPSHOT
      - TEMPDELTA
      - PERMDELTA
      description: Property indicating how the timeslice is to be interpreted. See the AIXM Temporality model for details. Normally BASELINE (or SNAPSHOT) for an NGSI-LD entity, which carries the full state of the feature.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#interpretation
    sequenceNumber:
      type: integer
      minimum: 0
      description: Used for the identification of the Time Slice concerned. See the AIXM Temporality model for details.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#sequenceNumber
    correctionNumber:
      type: integer
      minimum: 0
      description: Used for indicating the order of the corrections of a Time Slice. See the AIXM Temporality model for details.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#correctionNumber
    featureLifetime:
      type: object
      properties:
        beginPosition:
          type: string
          format: date-time
          description: gml:beginPosition of the gml:TimePeriod.
        endPosition:
          type: string
          format: date-time
          description: gml:endPosition of the gml:TimePeriod. Absent when the end is indeterminate (indeterminatePosition='unknown'), i.e. until further notice.
      required:
      - beginPosition
      additionalProperties: false
      description: The start and end of life of the feature. See the AIXM Temporality model for details.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#featureLifetime
    designator:
      type: string
      pattern: ^(?:([A-Z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
      minLength: 1
      maxLength: 16
      description: The designator of a runway, used to uniquely identify it at an airport/heliport.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#designator
    aixmType:
      type: string
      anyOf:
      - enum:
        - RWY
        - FATO
        - WATER_RWY
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: AIXM property 'type', renamed to aixmType (NGSI-LD reserved term). The type can be either runway for airplanes or Final Approach and Take-off Area (FATO) for helicopters. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#type
    nominalLength:
      type: object
      properties:
        value:
          type: number
          minimum: 0
        uom:
          type: string
          anyOf:
          - enum:
            - NM
            - KM
            - M
            - FT
            - MI
            - CM
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: The declared longitudinal extent of the runway for operational (performance) calculations
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#nominalLength
        units: given by uom.
    nominalWidth:
      type: object
      properties:
        value:
          type: number
          minimum: 0
        uom:
          type: string
          anyOf:
          - enum:
            - NM
            - KM
            - M
            - FT
            - MI
            - CM
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: The declared transversal extent of the runway for operational (performance) calculations
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#nominalWidth
        units: given by uom.
    widthShoulder:
      type: object
      properties:
        value:
          type: number
          minimum: 0
        uom:
          type: string
          anyOf:
          - enum:
            - NM
            - KM
            - M
            - FT
            - MI
            - CM
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: The runway shoulder width
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#widthShoulder
        units: given by uom.
    lengthStrip:
      type: object
      properties:
        value:
          type: number
          minimum: 0
        uom:
          type: string
          anyOf:
          - enum:
            - NM
            - KM
            - M
            - FT
            - MI
            - CM
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: The physical length of the strip. Where a strip is a defined area including the runway and, if applicable, the stopway
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#lengthStrip
        units: given by uom.
    widthStrip:
      type: object
      properties:
        value:
          type: number
          minimum: 0
        uom:
          type: string
          anyOf:
          - enum:
            - NM
            - KM
            - M
            - FT
            - MI
            - CM
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: The physical width of the strip. Where a strip is a defined area including the runway and, if applicable, the stopway
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#widthStrip
        units: given by uom.
    lengthOffset:
      type: object
      properties:
        value:
          type: number
        uom:
          type: string
          anyOf:
          - enum:
            - NM
            - KM
            - M
            - FT
            - MI
            - CM
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: A value specifying the longitudinal offset of the strip, when it is not symmetrically extended beyond the two runway ends. Where a strip is a defined area including the runway and, if applicable, the stopway
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#lengthOffset
        units: given by uom.
    widthOffset:
      type: object
      properties:
        value:
          type: number
        uom:
          type: string
          anyOf:
          - enum:
            - NM
            - KM
            - M
            - FT
            - MI
            - CM
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: A value specifying the lateral offset of the strip, when it is not symmetrically extended beyond the two runway edges. Where a strip is a defined area including the runway and, if applicable, the stopway
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#widthOffset
        units: given by uom.
    abandoned:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: An indicator that the surface is no longer in operational use, but is still physically present and visible, although usually in a degraded state. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#abandoned
    surfaceProperties:
      type: object
      description: Identifies the surface characteristics of the runway.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#surfaceProperties
      properties:
        composition:
          type: string
          anyOf:
          - enum:
            - ASPH
            - ASPH_GRASS
            - CONC
            - CONC_ASPH
            - CONC_GRS
            - GRASS
            - SAND
            - WATER
            - BITUM
            - BRICK
            - MACADAM
            - STONE
            - CORAL
            - CLAY
            - LATERITE
            - GRAVEL
            - EARTH
            - ICE
            - SNOW
            - MEMBRANE
            - METAL
            - MATS
            - PIERCED_STEEL
            - WOOD
            - NON_BITUM_MIX
            - ASPH_EARTH
            - ASPH_GRAVEL
            - CONC_EARTH
            - CONC_GRAVEL
            - GRASS_EARTH
            - GRASS_GRAVEL
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: The type of the predominant material of which a surface of the movement area is composed. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        preparation:
          type: string
          anyOf:
          - enum:
            - NATURAL
            - ROLLED
            - COMPACTED
            - GRADED
            - GROOVED
            - OILED
            - PAVED
            - PFC
            - AFSC
            - RFSC
            - NON_GROOVED
            - WIRE_COMB
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: The preparation technique(s) applied to a surface composition. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        surfaceCondition:
          type: string
          anyOf:
          - enum:
            - GOOD
            - FAIR
            - POOR
            - UNSAFE
            - DEFORMED
            - EXCELLENT
            - FAILED
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: The quality of the surface of an airport surface. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        classPCN:
          type: number
          description: The bearing strength of a pavement for unrestricted operations.
        pavementTypePCN:
          type: string
          anyOf:
          - enum:
            - RIGID
            - FLEXIBLE
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: The pavement behaviour (rigid or flexible) used for determining the Pavement Classification Number (PCN). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        pavementSubgradePCN:
          type: string
          anyOf:
          - enum:
            - A
            - B
            - C
            - D
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: An indication of the pavement subgrade strength related to the Pavement Classification Number (PCN). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        maxTyrePressurePCN:
          type: string
          anyOf:
          - enum:
            - W
            - X
            - Y
            - Z
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: The maximum allowable tire pressure category related to the Pavement Classification Number (PCN), as a category. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        evaluationMethodPCN:
          type: string
          anyOf:
          - enum:
            - TECH
            - ACFT
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: The method used to rate a runway pavement. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        classLCN:
          type: number
          description: A value which denotes the peak bearing moment the surface can handle repeatedly without shortening its service life.
        weightSIWL:
          type: object
          properties:
            value:
              type: number
              minimum: 0
            uom:
              type: string
              anyOf:
              - enum:
                - KG
                - T
                - LB
                - TON
              - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
              description: 'XML attribute uom: Unit of measurement A unit of measurement for weight values.'
          required:
          - value
          additionalProperties: false
          description: One of the characteristics of a surface that represents the maximum calculated load on each tire of a landing gear assembly that a movement area surface can support
          x-ngsi:
            units: given by uom.
        tyrePressureSIWL:
          type: object
          properties:
            value:
              type: number
            uom:
              type: string
              anyOf:
              - enum:
                - PA
                - MPA
                - PSI
                - BAR
                - TORR
                - ATM
                - HPA
              - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
              description: 'XML attribute uom: Unit of measurement A unit of measurement for pressure values.'
          required:
          - value
          additionalProperties: false
          description: One of the characteristics of a surface that represents the maximum aircraft tire pressure that a movement area surface can support
          x-ngsi:
            units: given by uom.
        weightAUW:
          type: object
          properties:
            value:
              type: number
              minimum: 0
            uom:
              type: string
              anyOf:
              - enum:
                - KG
                - T
                - LB
                - TON
              - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
              description: 'XML attribute uom: Unit of measurement A unit of measurement for weight values.'
          required:
          - value
          additionalProperties: false
          description: One of the characteristics of a surface that represents the maximum total value of the weight of an aircraft that a movement area surface may support, regardless of the landing gear configuration of the aircraft
          x-ngsi:
            units: given by uom.
        annotation:
          type: array
          items:
            type: object
            description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
            x-ngsi:
              model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
            properties:
              propertyName:
                type: string
                pattern: ^(?:[A-Za-z\-_]*)$
                minLength: 1
                maxLength: 60
                description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
              purpose:
                type: string
                anyOf:
                - enum:
                  - DESCRIPTION
                  - REMARK
                  - WARNING
                  - DISCLAIMER
                - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
              translatedNote:
                type: array
                items:
                  type: object
                  description: AIXM <<object>> LinguisticNote. The note content expressed in a specific language. As a minimum, all Notes shall be expressed in English.
                  x-ngsi:
                    model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_LinguisticNote.html
                  properties:
                    note:
                      type: object
                      properties:
                        value:
                          type: string
                          minLength: 1
                          maxLength: 10000
                        lang:
                          type: string
                          description: XML attribute lang
                      required:
                      - value
                      additionalProperties: false
                      description: The text of the Note, in a specific language.
                  additionalProperties: false
                description: The Note written linguistically.
            additionalProperties: false
          description: annotation
        classPCR:
          type: number
          description: The bearing strength of a pavement for unrestricted operations, according to the Pavement Classification Rating (PCR).
        pavementTypePCR:
          type: string
          anyOf:
          - enum:
            - RIGID
            - FLEXIBLE
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: The pavement behaviour (rigid or flexible) used for determining the pavement strength according to the Pavement Classification Rating (PCR). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        pavementSubgradePCR:
          type: string
          anyOf:
          - enum:
            - A
            - B
            - C
            - D
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: An indication of the pavement subgrade strength according to the Pavement Classification Rating (PCR). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        maxTyrePressurePCR:
          type: string
          anyOf:
          - enum:
            - W
            - X
            - Y
            - Z
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: The maximum allowable tire pressure category related to the Pavement Classification Rating (PCR). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        evaluationMethodPCR:
          type: string
          anyOf:
          - enum:
            - TECH
            - ACFT
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: The method used to rate a runway pavement related to the Pavement Classification Rating (PCR). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      additionalProperties: false
    associatedAirportHeliport:
      type: string
      format: uri
      description: 'Identifies the Airport where the Runway is situated. Reference to the AIXM feature AirportHeliport: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#associatedAirportHeliport
    overallContaminant:
      type: array
      items:
        type: object
        description: AIXM <<object>> RunwayContamination. The presence or removal of hazardous conditions due to snow, ice, slush, water, etc. on the runway surface.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_RunwayContamination.html
        properties:
          observationTime:
            type: string
            format: date-time
            description: The date and time of surface contamination measurement completion.
          depth:
            type: object
            properties:
              value:
                type: number
              uom:
                type: string
                anyOf:
                - enum:
                  - MM
                  - CM
                  - IN
                  - FT
                - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                description: 'XML attribute uom: Unit of measurement Unit of measurement for depth.'
              accuracy:
                type: number
                minimum: 0
                description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
            required:
            - value
            additionalProperties: false
            description: The depth of the contamination on the surface
            x-ngsi:
              units: given by uom.
          frictionCoefficient:
            type: number
            description: The average ratio of the weight of an object being moved along an airport/heliport surface with contamination and the force that maintains contact between the object and that surface.
          frictionEstimation:
            type: string
            anyOf:
            - enum:
              - GOOD
              - MEDIUM_GOOD
              - MEDIUM
              - MEDIUM_POOR
              - POOR
              - UNRELIABLE
              - RWYCC_0
              - RWYCC_1
              - RWYCC_2
              - RWYCC_3
              - RWYCC_4
              - RWYCC_5
              - RWYCC_6
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: A qualitative estimate of the friction on an airport/heliport surface with contamination. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          frictionDevice:
            type: string
            anyOf:
            - enum:
              - BRD
              - GRT
              - MUM
              - RFT
              - SFH
              - SFL
              - SKH
              - SKL
              - TAP
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: The type of equipment used to determine the friction coefficient of an airport/heliport surface with contamination. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          obscuredLights:
            type: string
            anyOf:
            - enum:
              - 'YES'
              - 'NO'
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: Indicates that the surface lights are obscured by surface contamination. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          furtherClearanceTime:
            type: string
            pattern: ^(?:(([0-1][0-9]|2[0-3]):[0-5][0-9])|(24:00))$
            description: The time when it is expected to complete further clearance of an airport/heliport surface with contamination.
          furtherTotalClearance:
            type: string
            anyOf:
            - enum:
              - 'YES'
              - 'NO'
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: Indicates that further total clearance of an airport/heliport surface with contamination is expected. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          nextObservationTime:
            type: string
            format: date-time
            description: The date and time of surface contamination measurement completion.
          proportion:
            type: number
            minimum: 0
            maximum: 100
            description: The percentage of the contaminated area of the overall extent of the surface.
          criticalRidge:
            type: array
            items:
              type: object
              description: AIXM <<object>> Ridge. Describes ridges of deposited material (such as a snow-bank) to the left or right of the runway (relative to the runway direction with the lowest designation number).
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Ridge.html
              properties:
                side:
                  type: string
                  anyOf:
                  - enum:
                    - LEFT
                    - RIGHT
                    - BOTH
                    - CENTRE
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: The side of the runway where the ridge of deposited material is located. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                distance:
                  type: object
                  properties:
                    value:
                      type: number
                      minimum: 0
                    uom:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
                    accuracy:
                      type: number
                      minimum: 0
                      description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                  required:
                  - value
                  additionalProperties: false
                  description: Distance of the ridge of deposited material from the edge of the movement area
                  x-ngsi:
                    units: given by uom.
                depth:
                  type: object
                  properties:
                    value:
                      type: number
                    uom:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: 'XML attribute uom: Unit of measurement Unit of measurement for depth.'
                    accuracy:
                      type: number
                      minimum: 0
                      description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                  required:
                  - value
                  additionalProperties: false
                  description: Height of the ridges of deposited material
                  x-ngsi:
                    units: given by uom.
                annotation:
                  type: array
                  items:
                    type: object
                    description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
                    properties:
                      propertyName:
                        type: string
                        pattern: ^(?:[A-Za-z\-_]*)$
                        minLength: 1
                        maxLength: 60
                        description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                      purpose:
                        type: string
                        anyOf:
                        - enum:
                          - DESCRIPTION
                          - REMARK
                          - WARNING
                          - DISCLAIMER
                        - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                        description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                      translatedNote:
                        type: array
                        items:
                          $ref: '#/$defs/LinguisticNote'
                        description: The Note written linguistically.
                    additionalProperties: false
                  description: annotation
              additionalProperties: false
            description: Identifies the critical bank associated to the contaminant.
          layer:
            type: array
            items:
              type: object
              description: AIXM <<object>> SurfaceContaminationLayer. An operationally significant contaminant of homogeneous type such as snow, ice, slush, water, sand, etc., which is present on a large surface of the airport/heliport area.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_SurfaceContaminationLayer.html
              properties:
                layerOrder:
                  type: integer
                  minimum: 0
                  description: The order of the layer (starting from the uppermost, towards the movement area surface), in case overlapping contaminants are present.
                type:
                  type: string
                  anyOf:
                  - enum:
                    - NONE
                    - WATER
                    - FROST
                    - DRY_SNOW
                    - WET_SNOW
                    - SLUSH
                    - ICE
                    - COMPACT_SNOW
                    - RUT
                    - ASH
                    - SAND
                    - OIL
                    - RUBBER
                    - GRAS
                    - DRY
                    - STANDING_WATER
                    - SLIPPERY_WET
                    - PREPARED_WINTER_RWY
                    - WET
                    - WET_ICE
                    - DRIFTING_SNOW
                    - LOOSE_SAND
                    - CHEMICAL_TREATMENT
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: The type of contaminating substance on the movement area surface. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                extent:
                  type: array
                  items:
                    type: object
                    description: AIXM geometry ElevatedSurface. A 2-dimensional primitive and is composed of one or more surface patches as specified in ISO 19107:2003, 6.3.17.1, which is extended with properties that represent the vertical position (elevation, datum, accuracy).
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_ElevatedSurface.html
                    properties:
                      geometry:
                        oneOf:
                        - type: object
                          properties:
                            type:
                              enum:
                              - Polygon
                            coordinates:
                              type: array
                              items: {}
                          required:
                          - type
                          - coordinates
                        - type: object
                          properties:
                            type:
                              enum:
                              - MultiPolygon
                            coordinates:
                              type: array
                              items: {}
                          required:
                          - type
                          - coordinates
                        description: The GML geometry of the AIXM ElevatedSurface (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
                      elevation:
                        type: object
                        properties:
                          value: {}
                          uom: {}
                          accuracy: {}
                        required:
                        - value
                        additionalProperties: false
                        description: The vertical distance of the surface level measured from Mean Sea Level (MSL)
                        x-ngsi:
                          units: given by uom.
                      geoidUndulation:
                        type: object
                        properties:
                          value: {}
                          uom: {}
                          accuracy: {}
                        required:
                        - value
                        additionalProperties: false
                        description: The distance of the geoid above (positive) or below (negative) the mathematical reference ellipsoid at the location of the surface
                        x-ngsi:
                          units: given by uom.
                      verticalDatum:
                        type: string
                        pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
                        minLength: 1
                        maxLength: 60
                        description: The set of reference points or a mathematical model of the Earth's surface (a datum) against which vertical position measurements of a surface, are made as basis for measuring elevations.
                      horizontalAccuracy:
                        type: object
                        properties:
                          value: {}
                          uom: {}
                          accuracy: {}
                        required:
                        - value
                        additionalProperties: false
                        description: The difference between the recorded horizontal coordinates of a surface and its true position referenced to the same geodetic datum expressed as a circular error corresponding to the confidence level specified in the ICAO PANS-AIM (DOC 10066) for the specific subject/property
                        x-ngsi:
                          units: given by uom.
                      annotation:
                        type: array
                        items:
                          $ref: '#/$defs/Note'
                        description: annotation
                    required:
                    - geometry
                    additionalProperties: false
                  description: The surface covered by the contamination. For runways this can be a runway third, such as in the current SNOWTAM reporting style..
                annotation:
                  type: array
                  items:
                    type: object
                    description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
                    properties:
                      propertyName:
                        type: string
                        pattern: ^(?:[A-Za-z\-_]*)$
                        minLength: 1
                        maxLength: 60
                        description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                      purpose:
                        type: string
                        anyOf:
                        - enum:
                          - DESCRIPTION
                          - REMARK
                          - WARNING
                          - DISCLAIMER
                        - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                        description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                      translatedNote:
                        type: array
                        items:
                          $ref: '#/$defs/LinguisticNote'
                        description: The Note written linguistically.
                    additionalProperties: false
                  description: annotation
              additionalProperties: false
            description: A layer of contaminant.
          annotation:
            type: array
            items:
              type: object
              description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
              properties:
                propertyName:
                  type: string
                  pattern: ^(?:[A-Za-z\-_]*)$
                  minLength: 1
                  maxLength: 60
                  description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                purpose:
                  type: string
                  anyOf:
                  - enum:
                    - DESCRIPTION
                    - REMARK
                    - WARNING
                    - DISCLAIMER
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                translatedNote:
                  type: array
                  items:
                    type: object
                    description: AIXM <<object>> LinguisticNote. The note content expressed in a specific language. As a minimum, all Notes shall be expressed in English.
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_LinguisticNote.html
                    properties:
                      note:
                        type: object
                        properties:
                          value: {}
                          lang: {}
                        required:
                        - value
                        additionalProperties: false
                        description: The text of the Note, in a specific language.
                    additionalProperties: false
                  description: The Note written linguistically.
              additionalProperties: false
            description: annotation
          clearedLength:
            type: object
            properties:
              value:
                type: number
                minimum: 0
              uom:
                type: string
                anyOf:
                - enum:
                  - NM
                  - KM
                  - M
                  - FT
                  - MI
                  - CM
                - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
              accuracy:
                type: number
                minimum: 0
                description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
            required:
            - value
            additionalProperties: false
            description: Length of runway cleared of contamination, if less than the total length of the runway
            x-ngsi:
              units: given by uom.
          clearedWidth:
            type: object
            properties:
              value:
                type: number
                minimum: 0
              uom:
                type: string
                anyOf:
                - enum:
                  - NM
                  - KM
                  - M
                  - FT
                  - MI
                  - CM
                - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
              accuracy:
                type: number
                minimum: 0
                description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
            required:
            - value
            additionalProperties: false
            description: Width of runway cleared of contamination, if less than the total width
            x-ngsi:
              units: given by uom.
          clearedSide:
            type: string
            anyOf:
            - enum:
              - LEFT
              - RIGHT
              - BOTH
              - CENTRE
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: Indicates that the cleared width is offset left or right of a runway centre line. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          furtherClearanceLength:
            type: object
            properties:
              value:
                type: number
                minimum: 0
              uom:
                type: string
                anyOf:
                - enum:
                  - NM
                  - KM
                  - M
                  - FT
                  - MI
                  - CM
                - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
              accuracy:
                type: number
                minimum: 0
                description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
            required:
            - value
            additionalProperties: false
            description: Length of runway that is expected to be cleared of contamination, if less than the total length
            x-ngsi:
              units: given by uom.
          furtherClearanceWidth:
            type: object
            properties:
              value:
                type: number
                minimum: 0
              uom:
                type: string
                anyOf:
                - enum:
                  - NM
                  - KM
                  - M
                  - FT
                  - MI
                  - CM
                - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
              accuracy:
                type: number
                minimum: 0
                description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
            required:
            - value
            additionalProperties: false
            description: Width of runway that is expected to be cleared of contamination, if less than the total width
            x-ngsi:
              units: given by uom.
          obscuredLightsSide:
            type: string
            anyOf:
            - enum:
              - LEFT
              - RIGHT
              - BOTH
              - CENTRE
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: Indicates the side of the runway on which the lights are obscured by contamination. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          clearedLengthBegin:
            type: object
            properties:
              value:
                type: number
                minimum: 0
              uom:
                type: string
                anyOf:
                - enum:
                  - NM
                  - KM
                  - M
                  - FT
                  - MI
                  - CM
                - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
              accuracy:
                type: number
                minimum: 0
                description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
            required:
            - value
            additionalProperties: false
            description: The distance from the threshold of the runway direction having the lowest designator number to the point where the cleared portion starts, in case of partial clearance
            x-ngsi:
              units: given by uom.
          taxiwayAvailable:
            type: string
            anyOf:
            - enum:
              - 'YES'
              - 'NO'
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: An indication that there are cleared taxiways available serving that runway. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          apronAvailable:
            type: string
            anyOf:
            - enum:
              - 'YES'
              - 'NO'
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: An indication that there are cleared aprons available serving a runway. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        additionalProperties: false
      description: Identifies the contaminant of the runway.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#overallContaminant
    annotation:
      type: array
      items:
        type: object
        description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
        properties:
          propertyName:
            type: string
            pattern: ^(?:[A-Za-z\-_]*)$
            minLength: 1
            maxLength: 60
            description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
          purpose:
            type: string
            anyOf:
            - enum:
              - DESCRIPTION
              - REMARK
              - WARNING
              - DISCLAIMER
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          translatedNote:
            type: array
            items:
              type: object
              description: AIXM <<object>> LinguisticNote. The note content expressed in a specific language. As a minimum, all Notes shall be expressed in English.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_LinguisticNote.html
              properties:
                note:
                  type: object
                  properties:
                    value:
                      type: string
                      minLength: 1
                      maxLength: 10000
                    lang:
                      type: string
                      description: XML attribute lang
                  required:
                  - value
                  additionalProperties: false
                  description: The text of the Note, in a specific language.
              additionalProperties: false
            description: The Note written linguistically.
        additionalProperties: false
      description: ''
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#annotation.
    areaContaminant:
      type: array
      items:
        type: object
        description: AIXM <<object>> RunwaySectionContamination. The presence or removal of hazardous conditions due to snow, ice, slush, water, etc. on a section of the runway surface.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_RunwaySectionContamination.html
        properties:
          observationTime:
            type: string
            format: date-time
            description: The date and time of surface contamination measurement completion.
          depth:
            type: object
            properties:
              value:
                type: number
              uom:
                type: string
                anyOf:
                - enum:
                  - MM
                  - CM
                  - IN
                  - FT
                - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                description: 'XML attribute uom: Unit of measurement Unit of measurement for depth.'
              accuracy:
                type: number
                minimum: 0
                description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
            required:
            - value
            additionalProperties: false
            description: The depth of the contamination on the surface
            x-ngsi:
              units: given by uom.
          frictionCoefficient:
            type: number
            description: The average ratio of the weight of an object being moved along an airport/heliport surface with contamination and the force that maintains contact between the object and that surface.
          frictionEstimation:
            type: string
            anyOf:
            - enum:
              - GOOD
              - MEDIUM_GOOD
              - MEDIUM
              - MEDIUM_POOR
              - POOR
              - UNRELIABLE
              - RWYCC_0
              - RWYCC_1
              - RWYCC_2
              - RWYCC_3
              - RWYCC_4
              - RWYCC_5
              - RWYCC_6
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: A qualitative estimate of the friction on an airport/heliport surface with contamination. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          frictionDevice:
            type: string
            anyOf:
            - enum:
              - BRD
              - GRT
              - MUM
              - RFT
              - SFH
              - SFL
              - SKH
              - SKL
              - TAP
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: The type of equipment used to determine the friction coefficient of an airport/heliport surface with contamination. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          obscuredLights:
            type: string
            anyOf:
            - enum:
              - 'YES'
              - 'NO'
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: Indicates that the surface lights are obscured by surface contamination. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          furtherClearanceTime:
            type: string
            pattern: ^(?:(([0-1][0-9]|2[0-3]):[0-5][0-9])|(24:00))$
            description: The time when it is expected to complete further clearance of an airport/heliport surface with contamination.
          furtherTotalClearance:
            type: string
            anyOf:
            - enum:
              - 'YES'
              - 'NO'
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: Indicates that further total clearance of an airport/heliport surface with contamination is expected. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          nextObservationTime:
            type: string
            format: date-time
            description: The date and time of surface contamination measurement completion.
          proportion:
            type: number
            minimum: 0
            maximum: 100
            description: The percentage of the contaminated area of the overall extent of the surface.
          criticalRidge:
            type: array
            items:
              type: object
              description: AIXM <<object>> Ridge. Describes ridges of deposited material (such as a snow-bank) to the left or right of the runway (relative to the runway direction with the lowest designation number).
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Ridge.html
              properties:
                side:
                  type: string
                  anyOf:
                  - enum:
                    - LEFT
                    - RIGHT
                    - BOTH
                    - CENTRE
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: The side of the runway where the ridge of deposited material is located. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                distance:
                  type: object
                  properties:
                    value:
                      type: number
                      minimum: 0
                    uom:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
                    accuracy:
                      type: number
                      minimum: 0
                      description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                  required:
                  - value
                  additionalProperties: false
                  description: Distance of the ridge of deposited material from the edge of the movement area
                  x-ngsi:
                    units: given by uom.
                depth:
                  type: object
                  properties:
                    value:
                      type: number
                    uom:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: 'XML attribute uom: Unit of measurement Unit of measurement for depth.'
                    accuracy:
                      type: number
                      minimum: 0
                      description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                  required:
                  - value
                  additionalProperties: false
                  description: Height of the ridges of deposited material
                  x-ngsi:
                    units: given by uom.
                annotation:
                  type: array
                  items:
                    type: object
                    description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
                    properties:
                      propertyName:
                        type: string
                        pattern: ^(?:[A-Za-z\-_]*)$
                        minLength: 1
                        maxLength: 60
                        description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                      purpose:
                        type: string
                        anyOf:
                        - enum:
                          - DESCRIPTION
                          - REMARK
                          - WARNING
                          - DISCLAIMER
                        - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                        description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                      translatedNote:
                        type: array
                        items:
                          $ref: '#/$defs/LinguisticNote'
                        description: The Note written linguistically.
                    additionalProperties: false
                  description: annotation
              additionalProperties: false
            description: Identifies the critical bank associated to the contaminant.
          layer:
            type: array
            items:
              type: object
              description: AIXM <<object>> SurfaceContaminationLayer. An operationally significant contaminant of homogeneous type such as snow, ice, slush, water, sand, etc., which is present on a large surface of the airport/heliport area.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_SurfaceContaminationLayer.html
              properties:
                layerOrder:
                  type: integer
                  minimum: 0
                  description: The order of the layer (starting from the uppermost, towards the movement area surface), in case overlapping contaminants are present.
                type:
                  type: string
                  anyOf:
                  - enum:
                    - NONE
                    - WATER
                    - FROST
                    - DRY_SNOW
                    - WET_SNOW
                    - SLUSH
                    - ICE
                    - COMPACT_SNOW
                    - RUT
                    - ASH
                    - SAND
                    - OIL
                    - RUBBER
                    - GRAS
                    - DRY
                    - STANDING_WATER
                    - SLIPPERY_WET
                    - PREPARED_WINTER_RWY
                    - WET
                    - WET_ICE
                    - DRIFTING_SNOW
                    - LOOSE_SAND
                    - CHEMICAL_TREATMENT
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: The type of contaminating substance on the movement area surface. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                extent:
                  type: array
                  items:
                    type: object
                    description: AIXM geometry ElevatedSurface. A 2-dimensional primitive and is composed of one or more surface patches as specified in ISO 19107:2003, 6.3.17.1, which is extended with properties that represent the vertical position (elevation, datum, accuracy).
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_ElevatedSurface.html
                    properties:
                      geometry:
                        oneOf:
                        - type: object
                          properties:
                            type:
                              enum:
                              - Polygon
                            coordinates:
                              type: array
                              items: {}
                          required:
                          - type
                          - coordinates
                        - type: object
                          properties:
                            type:
                              enum:
                              - MultiPolygon
                            coordinates:
                              type: array
                              items: {}
                          required:
                          - type
                          - coordinates
                        description: The GML geometry of the AIXM ElevatedSurface (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
                      elevation:
                        type: object
                        properties:
                          value: {}
                          uom: {}
                          accuracy: {}
                        required:
                        - value
                        additionalProperties: false
                        description: The vertical distance of the surface level measured from Mean Sea Level (MSL)
                        x-ngsi:
                          units: given by uom.
                      geoidUndulation:
                        type: object
                        properties:
                          value: {}
                          uom: {}
                          accuracy: {}
                        required:
                        - value
                        additionalProperties: false
                        description: The distance of the geoid above (positive) or below (negative) the mathematical reference ellipsoid at the location of the surface
                        x-ngsi:
                          units: given by uom.
                      verticalDatum:
                        type: string
                        pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
                        minLength: 1
                        maxLength: 60
                        description: The set of reference points or a mathematical model of the Earth's surface (a datum) against which vertical position measurements of a surface, are made as basis for measuring elevations.
                      horizontalAccuracy:
                        type: object
                        properties:
                          value: {}
                          uom: {}
                          accuracy: {}
                        required:
                        - value
                        additionalProperties: false
                        description: The difference between the recorded horizontal coordinates of a surface and its true position referenced to the same geodetic datum expressed as a circular error corresponding to the confidence level specified in the ICAO PANS-AIM (DOC 10066) for the specific subject/property
                        x-ngsi:
                          units: given by uom.
                      annotation:
                        type: array
                        items:
                          $ref: '#/$defs/Note'
                        description: annotation
                    required:
                    - geometry
                    additionalProperties: false
                  description: The surface covered by the contamination. For runways this can be a runway third, such as in the current SNOWTAM reporting style..
                annotation:
                  type: array
                  items:
                    type: object
                    description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
                    properties:
                      propertyName:
                        type: string
                        pattern: ^(?:[A-Za-z\-_]*)$
                        minLength: 1
                        maxLength: 60
                        description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                      purpose:
                        type: string
                        anyOf:
                        - enum:
                          - DESCRIPTION
                          - REMARK
                          - WARNING
                          - DISCLAIMER
                        - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                        description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                      translatedNote:
                        type: array
                        items:
                          $ref: '#/$defs/LinguisticNote'
                        description: The Note written linguistically.
                    additionalProperties: false
                  description: annotation
              additionalProperties: false
            description: A layer of contaminant.
          annotation:
            type: array
            items:
              type: object
              description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
              properties:
                propertyName:
                  type: string
                  pattern: ^(?:[A-Za-z\-_]*)$
                  minLength: 1
                  maxLength: 60
                  description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                purpose:
                  type: string
                  anyOf:
                  - enum:
                    - DESCRIPTION
                    - REMARK
                    - WARNING
                    - DISCLAIMER
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                translatedNote:
                  type: array
                  items:
                    type: object
                    description: AIXM <<object>> LinguisticNote. The note content expressed in a specific language. As a minimum, all Notes shall be expressed in English.
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_LinguisticNote.html
                    properties:
                      note:
                        type: object
                        properties:
                          value: {}
                          lang: {}
                        required:
                        - value
                        additionalProperties: false
                        description: The text of the Note, in a specific language.
                    additionalProperties: false
                  description: The Note written linguistically.
              additionalProperties: false
            description: annotation
          section:
            type: string
            anyOf:
            - enum:
              - TDZ
              - AIM
              - CL
              - EDGE
              - THR
              - DESIG
              - AFT_THR
              - DTHR
              - END
              - TWY_INT
              - RPD_TWY_INT
              - 1_THIRD
              - 2_THIRD
              - 3_THIRD
              - LAHSO
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: Indicates the part of the runway that is affected. This supports indicating the contamination information on each third of the runway length, starting from the threshold of the runway direction having the lower designation number. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        additionalProperties: false
      description: Area contamination of a runway.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#areaContaminant
    referenceCodeFieldLength:
      type: string
      anyOf:
      - enum:
        - '1'
        - '2'
        - '3'
        - '4'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: The highest value of the aeroplane reference field lengths of the aeroplanes for which the runway is intended. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#referenceCodeFieldLength
    referenceCodeWingspan:
      type: string
      anyOf:
      - enum:
        - A
        - B
        - C
        - D
        - E
        - F
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: The greatest wingspan of the aeroplanes for which the facility is intended. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#referenceCodeWingspan
    depth:
      type: object
      properties:
        value:
          type: number
          minimum: 0
        uom:
          type: string
          anyOf:
          - enum:
            - NM
            - KM
            - M
            - FT
            - MI
            - CM
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: The depth of the water measured at low water level in the water runway should not be less than 1.8 m (6 ft.) or less than 0.3 m below the hull or floats when the seaplane is stationary and loaded to maximum takeoff weight
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Runway.html#depth
        units: given by uom.
  type: object
  description: '<font color=#333333>A defined rectangular area on a land or a water aerodrome/heliport prepared for the landing and take-off of aircraft. Note: this includes the concept of Final Approach and Take-Off Area (FATO) for helicopters.</font> (AIXM 5.2 feature Runway. One NGSI-LD entity per AIXM feature; its attributes are the properties of one TimeSlice, normally the current BASELINE, flattened at entity level, with validTime and the other TimeSlice properties kept as attributes. Property names kept verbatim; nested AIXM <<object>> types keep their structure.)'
  required:
  - id
  - type
  - identifier
  - validTime
  - interpretation
  x-version: 0.0.1
  x-model-tags: AIXM,Aviation,AeronauticalInformation,Aerodrome
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/Runway/schema.json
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

#### Runway NGSI-v2 key-values Example

Here is an example of a Runway in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Runway:9e51668f-bf8a-4f5b-ba6e-27087972b9b8",
  "type": "Runway",
  "identifier": "9e51668f-bf8a-4f5b-ba6e-27087972b9b8",
  "validTime": {
    "beginPosition": "2025-11-01T00:00:00Z"
  },
  "interpretation": "BASELINE",
  "sequenceNumber": 1,
  "correctionNumber": 0,
  "featureLifetime": {
    "beginPosition": "2009-01-01T00:00:00Z"
  },
  "designator": "09L/27R",
  "aixmType": "RWY",
  "nominalLength": {
    "value": 3200,
    "uom": "M",
    "accuracy": 1
  },
  "nominalWidth": {
    "value": 45,
    "uom": "M",
    "accuracy": 1
  },
  "widthShoulder": {
    "value": 7.5,
    "uom": "M"
  },
  "lengthStrip": {
    "value": 3320,
    "uom": "M"
  },
  "widthStrip": {
    "value": 300,
    "uom": "M"
  },
  "lengthOffset": {
    "value": 0,
    "uom": "M"
  },
  "widthOffset": {
    "value": 0,
    "uom": "M"
  },
  "abandoned": "NO",
  "surfaceProperties": {
    "composition": "CONC",
    "surfaceCondition": "GOOD",
    "classPCN": 80,
    "pavementTypePCN": "RIGID",
    "pavementSubgradePCN": "B",
    "maxTyrePressurePCN": "W",
    "evaluationMethodPCN": "TECH"
  },
  "associatedAirportHeliport": "urn:ngsi-ld:AirportHeliport:1b54b2d6-a5ff-4e57-94c2-f4047a381c64",
  "annotation": [
    {
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "Longitudinal slope RWY09L: -0.5%. Longitudinal slope RWY27R: +0.5%.",
            "lang": "ENG"
          }
        }
      ]
    }
  ],
  "source": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', Runway 9e51668f-bf8a-4f5b-ba6e-27087972b9b8, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
}
```

</details>

#### Runway NGSI-v2 normalized Example

Here is an example of a Runway in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Runway:9e51668f-bf8a-4f5b-ba6e-27087972b9b8",
  "type": "Runway",
  "identifier": {
    "type": "Text",
    "value": "9e51668f-bf8a-4f5b-ba6e-27087972b9b8"
  },
  "validTime": {
    "type": "StructuredValue",
    "value": {
      "beginPosition": "2025-11-01T00:00:00Z"
    }
  },
  "interpretation": {
    "type": "Text",
    "value": "BASELINE"
  },
  "sequenceNumber": {
    "type": "Number",
    "value": 1
  },
  "correctionNumber": {
    "type": "Number",
    "value": 0
  },
  "featureLifetime": {
    "type": "StructuredValue",
    "value": {
      "beginPosition": "2009-01-01T00:00:00Z"
    }
  },
  "designator": {
    "type": "Text",
    "value": "09L/27R"
  },
  "aixmType": {
    "type": "Text",
    "value": "RWY"
  },
  "nominalLength": {
    "type": "StructuredValue",
    "value": {
      "value": 3200,
      "uom": "M",
      "accuracy": 1
    }
  },
  "nominalWidth": {
    "type": "StructuredValue",
    "value": {
      "value": 45,
      "uom": "M",
      "accuracy": 1
    }
  },
  "widthShoulder": {
    "type": "StructuredValue",
    "value": {
      "value": 7.5,
      "uom": "M"
    }
  },
  "lengthStrip": {
    "type": "StructuredValue",
    "value": {
      "value": 3320,
      "uom": "M"
    }
  },
  "widthStrip": {
    "type": "StructuredValue",
    "value": {
      "value": 300,
      "uom": "M"
    }
  },
  "lengthOffset": {
    "type": "StructuredValue",
    "value": {
      "value": 0,
      "uom": "M"
    }
  },
  "widthOffset": {
    "type": "StructuredValue",
    "value": {
      "value": 0,
      "uom": "M"
    }
  },
  "abandoned": {
    "type": "Text",
    "value": "NO"
  },
  "surfaceProperties": {
    "type": "StructuredValue",
    "value": {
      "composition": "CONC",
      "surfaceCondition": "GOOD",
      "classPCN": 80,
      "pavementTypePCN": "RIGID",
      "pavementSubgradePCN": "B",
      "maxTyrePressurePCN": "W",
      "evaluationMethodPCN": "TECH"
    }
  },
  "associatedAirportHeliport": {
    "type": "URL",
    "value": "urn:ngsi-ld:AirportHeliport:1b54b2d6-a5ff-4e57-94c2-f4047a381c64"
  },
  "annotation": {
    "type": "StructuredValue",
    "value": [
      {
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "Longitudinal slope RWY09L: -0.5%. Longitudinal slope RWY27R: +0.5%.",
              "lang": "ENG"
            }
          }
        ]
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', Runway 9e51668f-bf8a-4f5b-ba6e-27087972b9b8, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
  }
}
```

</details>

#### Runway NGSI-LD key-values Example

Here is an example of a Runway in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Runway:9e51668f-bf8a-4f5b-ba6e-27087972b9b8",
  "type": "Runway",
  "identifier": "9e51668f-bf8a-4f5b-ba6e-27087972b9b8",
  "validTime": {
    "beginPosition": "2025-11-01T00:00:00Z"
  },
  "interpretation": "BASELINE",
  "sequenceNumber": 1,
  "correctionNumber": 0,
  "featureLifetime": {
    "beginPosition": "2009-01-01T00:00:00Z"
  },
  "designator": "09L/27R",
  "aixmType": "RWY",
  "nominalLength": {
    "value": 3200,
    "uom": "M",
    "accuracy": 1
  },
  "nominalWidth": {
    "value": 45,
    "uom": "M",
    "accuracy": 1
  },
  "widthShoulder": {
    "value": 7.5,
    "uom": "M"
  },
  "lengthStrip": {
    "value": 3320,
    "uom": "M"
  },
  "widthStrip": {
    "value": 300,
    "uom": "M"
  },
  "lengthOffset": {
    "value": 0,
    "uom": "M"
  },
  "widthOffset": {
    "value": 0,
    "uom": "M"
  },
  "abandoned": "NO",
  "surfaceProperties": {
    "composition": "CONC",
    "surfaceCondition": "GOOD",
    "classPCN": 80,
    "pavementTypePCN": "RIGID",
    "pavementSubgradePCN": "B",
    "maxTyrePressurePCN": "W",
    "evaluationMethodPCN": "TECH"
  },
  "associatedAirportHeliport": "urn:ngsi-ld:AirportHeliport:1b54b2d6-a5ff-4e57-94c2-f4047a381c64",
  "annotation": [
    {
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "Longitudinal slope RWY09L: -0.5%. Longitudinal slope RWY27R: +0.5%.",
            "lang": "ENG"
          }
        }
      ]
    }
  ],
  "source": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', Runway 9e51668f-bf8a-4f5b-ba6e-27087972b9b8, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/Runway/context.jsonld"
  ]
}
```

</details>

#### Runway NGSI-LD normalized Example

Here is an example of a Runway in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Runway:9e51668f-bf8a-4f5b-ba6e-27087972b9b8",
  "type": "Runway",
  "identifier": {
    "type": "Property",
    "value": "9e51668f-bf8a-4f5b-ba6e-27087972b9b8"
  },
  "validTime": {
    "type": "Property",
    "value": {
      "beginPosition": "2025-11-01T00:00:00Z"
    }
  },
  "interpretation": {
    "type": "Property",
    "value": "BASELINE"
  },
  "sequenceNumber": {
    "type": "Property",
    "value": 1
  },
  "correctionNumber": {
    "type": "Property",
    "value": 0
  },
  "featureLifetime": {
    "type": "Property",
    "value": {
      "beginPosition": "2009-01-01T00:00:00Z"
    }
  },
  "designator": {
    "type": "Property",
    "value": "09L/27R"
  },
  "aixmType": {
    "type": "Property",
    "value": "RWY"
  },
  "nominalLength": {
    "type": "Property",
    "value": {
      "value": 3200,
      "uom": "M",
      "accuracy": 1
    }
  },
  "nominalWidth": {
    "type": "Property",
    "value": {
      "value": 45,
      "uom": "M",
      "accuracy": 1
    }
  },
  "widthShoulder": {
    "type": "Property",
    "value": {
      "value": 7.5,
      "uom": "M"
    }
  },
  "lengthStrip": {
    "type": "Property",
    "value": {
      "value": 3320,
      "uom": "M"
    }
  },
  "widthStrip": {
    "type": "Property",
    "value": {
      "value": 300,
      "uom": "M"
    }
  },
  "lengthOffset": {
    "type": "Property",
    "value": {
      "value": 0,
      "uom": "M"
    }
  },
  "widthOffset": {
    "type": "Property",
    "value": {
      "value": 0,
      "uom": "M"
    }
  },
  "abandoned": {
    "type": "Property",
    "value": "NO"
  },
  "surfaceProperties": {
    "type": "Property",
    "value": {
      "composition": "CONC",
      "surfaceCondition": "GOOD",
      "classPCN": 80,
      "pavementTypePCN": "RIGID",
      "pavementSubgradePCN": "B",
      "maxTyrePressurePCN": "W",
      "evaluationMethodPCN": "TECH"
    }
  },
  "associatedAirportHeliport": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:AirportHeliport:1b54b2d6-a5ff-4e57-94c2-f4047a381c64"
  },
  "annotation": {
    "type": "Property",
    "value": [
      {
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "Longitudinal slope RWY09L: -0.5%. Longitudinal slope RWY27R: +0.5%.",
              "lang": "ENG"
            }
          }
        ]
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', Runway 9e51668f-bf8a-4f5b-ba6e-27087972b9b8, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/Runway/context.jsonld"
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

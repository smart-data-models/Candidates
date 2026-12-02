<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Navaid
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A service providing guidance information or position data for the efficient and safe operation of aircraft supported by one or more radio navigation aids. (AIXM 5.2 feature Navaid. One NGSI-LD entity per AIXM feature; its attributes are the properties of one TimeSlice, normally the current BASELINE, flattened at entity level, with validTime and the other TimeSlice properties kept as attributes. Property names kept verbatim; nested AIXM &lt;&lt;object&gt;&gt; types keep their structure.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Navaid:&lt;gml:identifier UUID&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Navaid'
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
- `aixmType[string]`: AIXM property 'type', renamed to aixmType (NGSI-LD reserved term). Type of the navaid service such as ILS, MLS, VORTAC, VOR/DME, etc. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#type](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#type)
- `designator[string]`: The coded identifier given to the navaid system. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#designator](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#designator)
- `name[string]`: The long name given to the composite navaid. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#name](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#name)
- `flightChecked[string]`: Indicates if the navaid has been flight checked. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#flightChecked](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#flightChecked)
- `purpose[string]`: Indication of the intended usage of the navaid (enroute or terminal) Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#purpose](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#purpose)
- `signalPerformance[string]`: The signal performance level indicating the precision of an ILS or MLS system. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#signalPerformance](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#signalPerformance)
- `courseQuality[string]`: An indication of the signal quality of the ILS course structure based on the location the precision signal is usable to. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#courseQuality](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#courseQuality)
- `integrityLevel[string]`: That quality which relates to the trust which can be placed in the correctness of the information supplied by the ILS facility. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#integrityLevel](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#integrityLevel)
- `touchDownLiftOff[array]`: Indicates that the navaid is installed at a particular landing area. Reference to the AIXM feature TouchDownLiftOff: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#touchDownLiftOff](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#touchDownLiftOff)
- `navaidEquipment[array]`: the component of the navaid system. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#navaidEquipment](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#navaidEquipment)
- `aixmLocation[object]`: AIXM property 'location', renamed to aixmLocation (NGSI-LD reserved term). This is the location used when the navaid acts as a significant point. This location is usually the location of one of the navaid equipments. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#location](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#location)
  - `geometry[object]`: The GML geometry of the AIXM ElevatedPoint (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
  - `elevation[object]`: The vertical distance of the point measured from Mean Sea Level (MSL)
  - `geoidUndulation[object]`: The distance of the geoid above (positive) or below (negative) the mathematical reference ellipsoid at the location of the point
  - `verticalDatum[string]`: The set of reference points or a mathematical model of the Earth's surface (a datum) against which vertical position measurements of a point, are made as basis for measuring elevations.
  - `horizontalAccuracy[object]`: The difference between the recorded horizontal coordinates of a point and its true position referenced to the same geodetic datum expressed as a circular error corresponding to the confidence level specified in the ICAO PANS-AIM (DOC 10066) for the specific subject/property
  - `annotation[array]`: annotation
- `runwayDirection[array]`: Indicates that the navaid is installed at a particular landing area. Typically used for ILS and MLS systems. Reference to the AIXM feature RunwayDirection: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#runwayDirection](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#runwayDirection)
- `servedAirport[array]`: Indicates that the Navaid is used for homing at a particular AirportHeliport. Reference to the AIXM feature AirportHeliport: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#servedAirport](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#servedAirport)
- `availability[array]`: The operational status of the navaid. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#availability](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#availability)
- `annotation[array]`: . Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#annotation.](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#annotation.)
- `codeICAOCountry[string]`: A code derived from the International Civil Aviation Organization (ICAO) list of nationality letters in Document 7910, which represents a State or a sub-region of that State where the point is located. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#codeICAOCountry](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#codeICAOCountry)
- `location[*]`: Geojson reference to the item. Not an AIXM property (Smart Data Models addition): GeoJSON copy of the AIXM location (renamed aixmLocation), in longitude/latitude order, so that NGSI-LD geo-queries work. The AIXM property is kept unchanged.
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
Navaid:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Navaid:<gml:identifier UUID>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Navaid
      description: NGSI-LD Entity type. It must be equal to 'Navaid'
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
    aixmType:
      type: string
      anyOf:
      - enum:
        - VOR
        - DME
        - NDB
        - TACAN
        - MKR
        - ILS
        - ILS_DME
        - MLS
        - MLS_DME
        - VORTAC
        - VOR_DME
        - NDB_DME
        - TLS
        - LOC
        - LOC_DME
        - NDB_MKR
        - DF
        - SDF
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: AIXM property 'type', renamed to aixmType (NGSI-LD reserved term). Type of the navaid service such as ILS, MLS, VORTAC, VOR/DME, etc. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#type
    designator:
      type: string
      pattern: ^(?:([A-Z]|\d)*)$
      minLength: 1
      maxLength: 4
      description: The coded identifier given to the navaid system.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#designator
    name:
      type: string
      pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
      minLength: 1
      maxLength: 60
      description: The long name given to the composite navaid.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#name
    flightChecked:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: Indicates if the navaid has been flight checked. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#flightChecked
    purpose:
      type: string
      anyOf:
      - enum:
        - TERMINAL
        - ENROUTE
        - ALL
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: Indication of the intended usage of the navaid (enroute or terminal) Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#purpose
    signalPerformance:
      type: string
      anyOf:
      - enum:
        - I
        - II
        - III
        - IIIA
        - IIIB
        - IIIC
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: The signal performance level indicating the precision of an ILS or MLS system. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#signalPerformance
    courseQuality:
      type: string
      anyOf:
      - enum:
        - A
        - B
        - C
        - D
        - E
        - T
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: An indication of the signal quality of the ILS course structure based on the location the precision signal is usable to. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#courseQuality
    integrityLevel:
      type: string
      anyOf:
      - enum:
        - '1'
        - '2'
        - '3'
        - '4'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: That quality which relates to the trust which can be placed in the correctness of the information supplied by the ILS facility. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#integrityLevel
    touchDownLiftOff:
      type: array
      items:
        type: string
        format: uri
      description: 'Indicates that the navaid is installed at a particular landing area. Reference to the AIXM feature TouchDownLiftOff: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#touchDownLiftOff
    navaidEquipment:
      type: array
      items:
        type: object
        description: AIXM <<object>> NavaidComponent. Indicates navigation use of a NavaidEquipment as a component of the navigation service provided by a Navaid. For example the DME NavaidEquipment is a NavaidComponent of an ILS system. The DME may be collocated with the Localizer and the DME may provide the navigable location for the Navaid service.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_NavaidComponent.html
        properties:
          collocationGroup:
            type: integer
            minimum: 0
            description: An indication that the NavaidEquipment is collocated with one or more other NavaidEquipments (that have the same collocation number).
          markerPosition:
            type: string
            anyOf:
            - enum:
              - OUTER
              - MIDDLE
              - INNER
              - BACKCOURSE
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: 'A code indicating the position, in a navaid landing system, of the markers situated on the centreline of a runway. For example: outer, middle, etc.. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).'
          providesNavigableLocation:
            type: string
            anyOf:
            - enum:
              - 'YES'
              - 'NO'
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: Indicates the navaid equipment used to specify the navigable location of the Navaid when the navaid is used as significant point Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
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
          theNavaidEquipment:
            type: string
            format: uri
            description: 'Reference to the AIXM feature NavaidEquipment: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
        additionalProperties: false
      description: the component of the navaid system
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#navaidEquipment
    aixmLocation:
      type: object
      description: AIXM property 'location', renamed to aixmLocation (NGSI-LD reserved term). This is the location used when the navaid acts as a significant point. This location is usually the location of one of the navaid equipments.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#location
      properties:
        geometry:
          type: object
          properties:
            type:
              enum:
              - Point
            coordinates:
              type: array
              minItems: 2
              maxItems: 3
              items:
                type: number
          required:
          - type
          - coordinates
          description: The GML geometry of the AIXM ElevatedPoint (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
        elevation:
          type: object
          properties:
            value:
              anyOf:
              - type: number
              - type: string
                enum:
                - UNL
                - GND
                - FLOOR
                - CEILING
            uom:
              type: string
              anyOf:
              - enum:
                - FT
                - M
                - FL
                - SM
              - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
              description: 'XML attribute uom: Unit of measurement A unit of measurement for a vertical distance. For example, Flight Level, metres, feet.'
            accuracy:
              type: number
              minimum: 0
              description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
          required:
          - value
          additionalProperties: false
          description: The vertical distance of the point measured from Mean Sea Level (MSL)
          x-ngsi:
            units: given by uom.
        geoidUndulation:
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
          description: The distance of the geoid above (positive) or below (negative) the mathematical reference ellipsoid at the location of the point
          x-ngsi:
            units: given by uom.
        verticalDatum:
          type: string
          pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
          minLength: 1
          maxLength: 60
          description: The set of reference points or a mathematical model of the Earth's surface (a datum) against which vertical position measurements of a point, are made as basis for measuring elevations.
        horizontalAccuracy:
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
          description: The difference between the recorded horizontal coordinates of a point and its true position referenced to the same geodetic datum expressed as a circular error corresponding to the confidence level specified in the ICAO PANS-AIM (DOC 10066) for the specific subject/property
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
      required:
      - geometry
      additionalProperties: false
    runwayDirection:
      type: array
      items:
        type: string
        format: uri
      description: 'Indicates that the navaid is installed at a particular landing area. Typically used for ILS and MLS systems. Reference to the AIXM feature RunwayDirection: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#runwayDirection
    servedAirport:
      type: array
      items:
        type: string
        format: uri
      description: 'Indicates that the Navaid is used for homing at a particular AirportHeliport. Reference to the AIXM feature AirportHeliport: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#servedAirport
    availability:
      type: array
      items:
        type: object
        description: AIXM <<object>> NavaidOperationalStatus. Navaid operational status information.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_NavaidOperationalStatus.html
        properties:
          timeInterval:
            type: array
            items:
              type: object
              description: AIXM <<object>> Timesheet. The definition of a single time interval, that occurs repeatedly as part of a schedule.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Timesheet.html
              properties:
                timeReference:
                  type: string
                  anyOf:
                  - enum:
                    - UTC
                    - UTC-12
                    - UTC-11
                    - UTC-10
                    - UTC-9
                    - UTC-8
                    - UTC-7
                    - UTC-6
                    - UTC-5
                    - UTC-4
                    - UTC-3
                    - UTC-2
                    - UTC-1
                    - UTC+1
                    - UTC+2
                    - UTC+3
                    - UTC+4
                    - UTC+5
                    - UTC+6
                    - UTC+7
                    - UTC+8
                    - UTC+9
                    - UTC+10
                    - UTC+11
                    - UTC+12
                    - UTC+13
                    - UTC+14
                    - UTC-9:30
                    - UTC-3:30
                    - UTC-2:30
                    - UTC+4:30
                    - UTC+5:30
                    - UTC+5:45
                    - UTC+6:30
                    - UTC+8:45
                    - UTC:+9:30
                    - UTC+10:30
                    - UTC+12:45
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indicator of the time reference system or reference system offset (for example, Coordinated Universal Time (UTC), or UTC minus 7 hours), applied to the time, day and date values specified in the timesheet. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                startDate:
                  type: string
                  pattern: ^(?:(((0[1-9])|(1[0-9])|(2[0-9]))\-((0[1-9])|10|11|12))|(30\-(01|03|04|05|06|07|08|09|10|11|12))|(31\-(01|03|05|07|08|10|12))|SDLST|EDLST)$
                  description: The start date of the validity of a timesheet. Used together with a timesheet's 'EndDate' to express repetitive time periods like 15 May to 15 November.
                endDate:
                  type: string
                  pattern: ^(?:(((0[1-9])|(1[0-9])|(2[0-9]))\-((0[1-9])|10|11|12))|(30\-(01|03|04|05|06|07|08|09|10|11|12))|(31\-(01|03|05|07|08|10|12))|SDLST|EDLST)$
                  description: The end date of the validity of a timesheet. Used together with a timesheet's 'StartDate' to express repetitive time periods like 15 May to 15 November.
                day:
                  type: string
                  anyOf:
                  - enum:
                    - MON
                    - TUE
                    - WED
                    - THU
                    - FRI
                    - SAT
                    - SUN
                    - WORK_DAY
                    - BEF_WORK_DAY
                    - AFT_WORK_DAY
                    - HOL
                    - BEF_HOL
                    - AFT_HOL
                    - ANY
                    - BUSY_FRI
                    - MON_FRI
                    - SUN_THU
                    - SAT_WED
                    - SAT_THU
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indicator of the day the timesheet is referring to. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                dayTil:
                  type: string
                  anyOf:
                  - enum:
                    - MON
                    - TUE
                    - WED
                    - THU
                    - FRI
                    - SAT
                    - SUN
                    - WORK_DAY
                    - BEF_WORK_DAY
                    - AFT_WORK_DAY
                    - HOL
                    - BEF_HOL
                    - AFT_HOL
                    - ANY
                    - BUSY_FRI
                    - MON_FRI
                    - SUN_THU
                    - SAT_WED
                    - SAT_THU
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: 'An indicator of the days affected by a timesheet, as follows: if the value of this attribute is left blank, the ''EndTime'', ''EndEvent'', ''EndTimeRelativeEvent'' and ''endEventInterpretation'' values of a timesheet must be considered as occurring on the day specified. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).'
                startTime:
                  type: string
                  pattern: ^(?:(([0-1][0-9]|2[0-3]):[0-5][0-9])|(24:00))$
                  description: The time of the day (specified in the timesheet's 'day' attribute) when the period described in the timesheet starts.
                startEvent:
                  type: string
                  anyOf:
                  - enum:
                    - SR
                    - SS
                    - BMCT
                    - EECT
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: A reference to an event (like sunset or sunrise), the occurrence of which indicates when the period described in a timesheet starts. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                startTimeRelativeEvent:
                  type: object
                  properties:
                    value:
                      type: number
                    uom:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: 'XML attribute uom: Unit of measurement A unit of measurement for time. For example, seconds, minutes, hours'
                  required:
                  - value
                  additionalProperties: false
                  description: The number of minutes before or after the event referred to by the timesheet's 'StartEvent' when the period described in the timesheet starts
                  x-ngsi:
                    units: given by uom.
                startEventInterpretation:
                  type: string
                  anyOf:
                  - enum:
                    - EARLIEST
                    - LATEST
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: When both the 'StartTime' and 'StartEvent' values of a timesheet are not blank, this explains how the combination of the two values should be interpreted, i.e. which of the two moments in time is the beginning of the period described by the timesheet. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                endTime:
                  type: string
                  pattern: ^(?:(([0-1][0-9]|2[0-3]):[0-5][0-9])|(24:00))$
                  description: The time of the day when the period described in the timesheet ends.
                endEvent:
                  type: string
                  anyOf:
                  - enum:
                    - SR
                    - SS
                    - BMCT
                    - EECT
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: A reference to an event (like sunset or sunrise), the occurrence of which indicates when the period described in a timesheet ends. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                endTimeRelativeEvent:
                  type: object
                  properties:
                    value:
                      type: number
                    uom:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: 'XML attribute uom: Unit of measurement A unit of measurement for time. For example, seconds, minutes, hours'
                  required:
                  - value
                  additionalProperties: false
                  description: The number of minutes before or after an event, referred to by the timesheet's 'EndEvent', when the period described in the timesheet ends
                  x-ngsi:
                    units: given by uom.
                endEventInterpretation:
                  type: string
                  anyOf:
                  - enum:
                    - EARLIEST
                    - LATEST
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: When both the 'EndTime' and 'EndEvent' values of a timesheet are not blank, this attribute explains how the combination of the two attributes should be interpreted, i.e. which of the two moments in time is the end of the period described by the timesheet. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                daylightSavingAdjust:
                  type: string
                  anyOf:
                  - enum:
                    - 'YES'
                    - 'NO'
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: Indicates that the 'StartTime' and 'EndTime' values of a timesheet have to be decreased by one hour when Daylight Saving is in force (summer time). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                excluded:
                  type: string
                  anyOf:
                  - enum:
                    - 'YES'
                    - 'NO'
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indicator that the time block indicated by a timesheet is excluded (subtracted) from the total time interval(s) defined by one or more additional timesheet(s). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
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
            description: A component of the schedule.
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
          specialDateAuthority:
            type: array
            items:
              type: string
              format: uri
            description: 'Indicates that the SpecialDates associated with the related OrganisationAuthority are applicable to the schedule definition. Reference to the AIXM feature OrganisationAuthority: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
          operationalStatus:
            type: string
            anyOf:
            - enum:
              - OPERATIONAL
              - UNSERVICEABLE
              - ONTEST
              - INTERRUPT
              - PARTIAL
              - CONDITIONAL
              - FALSE_INDICATION
              - FALSE_POSSIBLE
              - DISPLACED
              - IN_CONSTRUCTION
              - UNRELIABLE
              - RAIM_NOT_AVBL
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: Indicates the state of the navaid. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          signalType:
            type: string
            anyOf:
            - enum:
              - AZIMUTH
              - DISTANCE
              - BEAM
              - VOICE
              - DATALINK
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: The type of signal that is affected by the operational status. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        additionalProperties: false
      description: The operational status of the navaid.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#availability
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
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#annotation.
    codeICAOCountry:
      type: string
      pattern: ^(?:([A-Z]|\d)*)$
      maxLength: 2
      description: A code derived from the International Civil Aviation Organization (ICAO) list of nationality letters in Document 7910, which represents a State or a sub-region of that State where the point is located.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Navaid.html#codeICAOCountry
    location:
      oneOf:
      - type:
          enum:
          - Point
        coordinates:
          type: array
          minItems: 2
          maxItems: 3
          items:
            type: number
      - type:
          enum:
          - LineString
        coordinates:
          type: array
          minItems: 2
          items:
            type: array
            minItems: 2
            maxItems: 3
            items:
              type: number
      - type:
          enum:
          - Polygon
        coordinates:
          type: array
          items:
            type: array
            minItems: 4
            items:
              type: array
              minItems: 2
              maxItems: 3
              items:
                type: number
      - type:
          enum:
          - MultiPolygon
        coordinates:
          type: array
          items:
            type: array
            items:
              type: array
              minItems: 4
              items:
                type: array
                minItems: 2
                maxItems: 3
                items: {}
      - type:
          enum:
          - MultiLineString
        coordinates:
          type: array
          items:
            type: array
            minItems: 2
            items:
              type: array
              minItems: 2
              maxItems: 3
              items:
                type: number
      description: 'Geojson reference to the item. Not an AIXM property (Smart Data Models addition): GeoJSON copy of the AIXM location (renamed aixmLocation), in longitude/latitude order, so that NGSI-LD geo-queries work. The AIXM property is kept unchanged.'
      x-ngsi:
        type: GeoProperty
  type: object
  description: A service providing guidance information or position data for the efficient and safe operation of aircraft supported by one or more radio navigation aids. (AIXM 5.2 feature Navaid. One NGSI-LD entity per AIXM feature; its attributes are the properties of one TimeSlice, normally the current BASELINE, flattened at entity level, with validTime and the other TimeSlice properties kept as attributes. Property names kept verbatim; nested AIXM <<object>> types keep their structure.)
  required:
  - id
  - type
  - identifier
  - validTime
  - interpretation
  x-version: 0.0.1
  x-model-tags: AIXM,Aviation,AeronauticalInformation,Navigation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/Navaid/schema.json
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

#### Navaid NGSI-v2 key-values Example

Here is an example of a Navaid in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Navaid:843cce95-5f76-486d-ba61-ae10220f75fe",
  "type": "Navaid",
  "identifier": "843cce95-5f76-486d-ba61-ae10220f75fe",
  "validTime": {
    "beginPosition": "2025-11-01T00:00:00Z"
  },
  "interpretation": "BASELINE",
  "sequenceNumber": 1,
  "correctionNumber": 0,
  "featureLifetime": {
    "beginPosition": "2017-07-01T00:00:00Z"
  },
  "aixmType": "ILS_DME",
  "designator": "OSL",
  "flightChecked": "YES",
  "purpose": "TERMINAL",
  "signalPerformance": "II",
  "courseQuality": "A",
  "integrityLevel": "1",
  "navaidEquipment": [
    {
      "providesNavigableLocation": "NO",
      "theNavaidEquipment": "urn:ngsi-ld:Localizer:d8b663c1-6a58-4496-8e81-ad9ff1049cad"
    },
    {
      "collocationGroup": 1,
      "providesNavigableLocation": "NO",
      "theNavaidEquipment": "urn:ngsi-ld:Glidepath:5cf6c6ef-f7db-4c63-9f7b-c442529bed0d"
    },
    {
      "collocationGroup": 1,
      "providesNavigableLocation": "NO",
      "theNavaidEquipment": "urn:ngsi-ld:DME:066b0dfc-2c93-4098-a93a-0275965e8b73"
    }
  ],
  "aixmLocation": {
    "geometry": {
      "type": "Point",
      "coordinates": [
        -31.9165099,
        52.37851373
      ]
    },
    "horizontalAccuracy": {
      "value": 0.5,
      "uom": "M"
    },
    "elevation": {
      "value": 16,
      "uom": "M",
      "accuracy": 0.1
    },
    "geoidUndulation": {
      "value": 11.5,
      "uom": "M"
    },
    "verticalDatum": "EGM_96"
  },
  "runwayDirection": [
    "urn:ngsi-ld:RunwayDirection:c8455a6b-9319-4bb7-b797-08e644342d64"
  ],
  "servedAirport": [
    "urn:ngsi-ld:AirportHeliport:1b54b2d6-a5ff-4e57-94c2-f4047a381c64"
  ],
  "availability": [
    {
      "operationalStatus": "OPERATIONAL"
    }
  ],
  "location": {
    "type": "Point",
    "coordinates": [
      -31.9165099,
      52.37851373
    ]
  },
  "source": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', Navaid 843cce95-5f76-486d-ba61-ae10220f75fe, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
}
```

</details>

#### Navaid NGSI-v2 normalized Example

Here is an example of a Navaid in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Navaid:843cce95-5f76-486d-ba61-ae10220f75fe",
  "type": "Navaid",
  "identifier": {
    "type": "Text",
    "value": "843cce95-5f76-486d-ba61-ae10220f75fe"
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
      "beginPosition": "2017-07-01T00:00:00Z"
    }
  },
  "aixmType": {
    "type": "Text",
    "value": "ILS_DME"
  },
  "designator": {
    "type": "Text",
    "value": "OSL"
  },
  "flightChecked": {
    "type": "Text",
    "value": "YES"
  },
  "purpose": {
    "type": "Text",
    "value": "TERMINAL"
  },
  "signalPerformance": {
    "type": "Text",
    "value": "II"
  },
  "courseQuality": {
    "type": "Text",
    "value": "A"
  },
  "integrityLevel": {
    "type": "Text",
    "value": "1"
  },
  "navaidEquipment": {
    "type": "StructuredValue",
    "value": [
      {
        "providesNavigableLocation": "NO",
        "theNavaidEquipment": "urn:ngsi-ld:Localizer:d8b663c1-6a58-4496-8e81-ad9ff1049cad"
      },
      {
        "collocationGroup": 1,
        "providesNavigableLocation": "NO",
        "theNavaidEquipment": "urn:ngsi-ld:Glidepath:5cf6c6ef-f7db-4c63-9f7b-c442529bed0d"
      },
      {
        "collocationGroup": 1,
        "providesNavigableLocation": "NO",
        "theNavaidEquipment": "urn:ngsi-ld:DME:066b0dfc-2c93-4098-a93a-0275965e8b73"
      }
    ]
  },
  "aixmLocation": {
    "type": "StructuredValue",
    "value": {
      "geometry": {
        "type": "Point",
        "coordinates": [
          -31.9165099,
          52.37851373
        ]
      },
      "horizontalAccuracy": {
        "value": 0.5,
        "uom": "M"
      },
      "elevation": {
        "value": 16,
        "uom": "M",
        "accuracy": 0.1
      },
      "geoidUndulation": {
        "value": 11.5,
        "uom": "M"
      },
      "verticalDatum": "EGM_96"
    }
  },
  "runwayDirection": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:RunwayDirection:c8455a6b-9319-4bb7-b797-08e644342d64"
    ]
  },
  "servedAirport": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:AirportHeliport:1b54b2d6-a5ff-4e57-94c2-f4047a381c64"
    ]
  },
  "availability": {
    "type": "StructuredValue",
    "value": [
      {
        "operationalStatus": "OPERATIONAL"
      }
    ]
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -31.9165099,
        52.37851373
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', Navaid 843cce95-5f76-486d-ba61-ae10220f75fe, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
  }
}
```

</details>

#### Navaid NGSI-LD key-values Example

Here is an example of a Navaid in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Navaid:843cce95-5f76-486d-ba61-ae10220f75fe",
  "type": "Navaid",
  "identifier": "843cce95-5f76-486d-ba61-ae10220f75fe",
  "validTime": {
    "beginPosition": "2025-11-01T00:00:00Z"
  },
  "interpretation": "BASELINE",
  "sequenceNumber": 1,
  "correctionNumber": 0,
  "featureLifetime": {
    "beginPosition": "2017-07-01T00:00:00Z"
  },
  "aixmType": "ILS_DME",
  "designator": "OSL",
  "flightChecked": "YES",
  "purpose": "TERMINAL",
  "signalPerformance": "II",
  "courseQuality": "A",
  "integrityLevel": "1",
  "navaidEquipment": [
    {
      "providesNavigableLocation": "NO",
      "theNavaidEquipment": "urn:ngsi-ld:Localizer:d8b663c1-6a58-4496-8e81-ad9ff1049cad"
    },
    {
      "collocationGroup": 1,
      "providesNavigableLocation": "NO",
      "theNavaidEquipment": "urn:ngsi-ld:Glidepath:5cf6c6ef-f7db-4c63-9f7b-c442529bed0d"
    },
    {
      "collocationGroup": 1,
      "providesNavigableLocation": "NO",
      "theNavaidEquipment": "urn:ngsi-ld:DME:066b0dfc-2c93-4098-a93a-0275965e8b73"
    }
  ],
  "aixmLocation": {
    "geometry": {
      "type": "Point",
      "coordinates": [
        -31.9165099,
        52.37851373
      ]
    },
    "horizontalAccuracy": {
      "value": 0.5,
      "uom": "M"
    },
    "elevation": {
      "value": 16,
      "uom": "M",
      "accuracy": 0.1
    },
    "geoidUndulation": {
      "value": 11.5,
      "uom": "M"
    },
    "verticalDatum": "EGM_96"
  },
  "runwayDirection": [
    "urn:ngsi-ld:RunwayDirection:c8455a6b-9319-4bb7-b797-08e644342d64"
  ],
  "servedAirport": [
    "urn:ngsi-ld:AirportHeliport:1b54b2d6-a5ff-4e57-94c2-f4047a381c64"
  ],
  "availability": [
    {
      "operationalStatus": "OPERATIONAL"
    }
  ],
  "location": {
    "type": "Point",
    "coordinates": [
      -31.9165099,
      52.37851373
    ]
  },
  "source": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', Navaid 843cce95-5f76-486d-ba61-ae10220f75fe, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/Navaid/context.jsonld"
  ]
}
```

</details>

#### Navaid NGSI-LD normalized Example

Here is an example of a Navaid in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Navaid:843cce95-5f76-486d-ba61-ae10220f75fe",
  "type": "Navaid",
  "identifier": {
    "type": "Property",
    "value": "843cce95-5f76-486d-ba61-ae10220f75fe"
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
      "beginPosition": "2017-07-01T00:00:00Z"
    }
  },
  "aixmType": {
    "type": "Property",
    "value": "ILS_DME"
  },
  "designator": {
    "type": "Property",
    "value": "OSL"
  },
  "flightChecked": {
    "type": "Property",
    "value": "YES"
  },
  "purpose": {
    "type": "Property",
    "value": "TERMINAL"
  },
  "signalPerformance": {
    "type": "Property",
    "value": "II"
  },
  "courseQuality": {
    "type": "Property",
    "value": "A"
  },
  "integrityLevel": {
    "type": "Property",
    "value": "1"
  },
  "navaidEquipment": {
    "type": "Property",
    "value": [
      {
        "providesNavigableLocation": "NO",
        "theNavaidEquipment": "urn:ngsi-ld:Localizer:d8b663c1-6a58-4496-8e81-ad9ff1049cad"
      },
      {
        "collocationGroup": 1,
        "providesNavigableLocation": "NO",
        "theNavaidEquipment": "urn:ngsi-ld:Glidepath:5cf6c6ef-f7db-4c63-9f7b-c442529bed0d"
      },
      {
        "collocationGroup": 1,
        "providesNavigableLocation": "NO",
        "theNavaidEquipment": "urn:ngsi-ld:DME:066b0dfc-2c93-4098-a93a-0275965e8b73"
      }
    ]
  },
  "aixmLocation": {
    "type": "Property",
    "value": {
      "geometry": {
        "type": "Point",
        "coordinates": [
          -31.9165099,
          52.37851373
        ]
      },
      "horizontalAccuracy": {
        "value": 0.5,
        "uom": "M"
      },
      "elevation": {
        "value": 16,
        "uom": "M",
        "accuracy": 0.1
      },
      "geoidUndulation": {
        "value": 11.5,
        "uom": "M"
      },
      "verticalDatum": "EGM_96"
    }
  },
  "runwayDirection": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:RunwayDirection:c8455a6b-9319-4bb7-b797-08e644342d64"
    ]
  },
  "servedAirport": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:AirportHeliport:1b54b2d6-a5ff-4e57-94c2-f4047a381c64"
    ]
  },
  "availability": {
    "type": "Property",
    "value": [
      {
        "operationalStatus": "OPERATIONAL"
      }
    ]
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -31.9165099,
        52.37851373
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', Navaid 843cce95-5f76-486d-ba61-ae10220f75fe, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/Navaid/context.jsonld"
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
